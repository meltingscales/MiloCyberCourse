"""Check the lists that repeat what's in curriculum.toml, so that they can't fall behind.

    py scripts/check_lists.py              # from the repo root
    python3 scripts/check_lists.py PATH    # PATH = the course repo root (the solutions CI uses .course)
    python3 scripts/check_lists.py --write # rewrite concepts.toml from docs/CONCEPT-MAP.md, after a change in the map

1. courses/README.md: every course is there once, with the right mark (ready or planned), and nothing is there that no longer exists.
   Where it lists a course's lessons, it lists all of them. Each ready course's own README names every lesson.
2. concepts.toml: the same rows and lessons as docs/CONCEPT-MAP.md ("The threads"), and an id for every row.
3. achievements.toml: every [[quest]] is complete, and names existing lessons and courses.
Stdlib only (tomllib, Python 3.11+).
"""
import re
import sys
import tomllib
from pathlib import Path

args = [a for a in sys.argv[1:] if a != "--write"]
ROOT = Path(args[0]) if args and __name__ == "__main__" else Path(__file__).resolve().parent.parent
MARKS = {"ready": "\u2705", "planned": "\U0001f6a7"}
QUEST_KINDS = {"labs", "feedback", "without_hints", "optional", "track_lessons"}  # the same as in grader/game.py
ITEM_ID = r"(?:[A-Z]\d+[a-z]?|p?\d+[a-z])"   # E1, A2a, p1a, 0a, 10a


def _toml(root: Path, name: str) -> dict:
    return tomllib.loads((root / name).read_text(encoding="utf-8"))


# ---------------------------------------------------------------- courses/README.md
def course_entries(text: str) -> list[tuple[str, str, str]]:
    """[(mark, folder, the lines below it)] for each `- MARK **[course0-x](...)**` or `### MARK [trackA-x](...)`."""
    start = re.compile(r"^(?:-|#+) +(\S+) +\**\[?((?:course\d+|track[A-Z])-\w+)")
    entries, current = [], None
    for line in text.splitlines():
        if found := start.match(line):
            current = [found[1], found[2], []]
            entries.append(current)
        elif line.startswith("#"):
            current = None
        elif current:
            current[2].append(line)
    return [(mark, folder, "\n".join(lines)) for mark, folder, lines in entries]


def check_course_list(root: Path) -> list[str]:
    courses = {c["folder"]: c for c in _toml(root, "curriculum.toml")["course"]}
    everything = {i["id"]: folder for folder, c in courses.items() for i in c.get("item", [])}
    entries = course_entries((root / "courses/README.md").read_text(encoding="utf-8"))
    names = [folder for _, folder, _ in entries]
    problems = [f"courses/README.md lists {f}, which isn't in curriculum.toml" for f in dict.fromkeys(names) if f not in courses]
    problems += [f"courses/README.md lists {f} {names.count(f)} times" for f in dict.fromkeys(names) if names.count(f) > 1]
    problems += [f"courses/README.md doesn't list {f}" for f in courses if f not in names]
    for mark, folder, below in entries:
        if folder not in courses:
            continue
        course = courses[folder]
        if mark != MARKS[course["status"]]:
            problems.append(f"courses/README.md: {folder} is {course['status']}, so its mark should be {MARKS[course['status']]}")
        # `- **p1a.** ...`, `- **p4a.** MARK ...` or `- MARK E1 [...`
        listed = {m[2]: m[1] or m[3] for m in re.finditer(rf"^- (?:({'|'.join(MARKS.values())}) )?\**({ITEM_ID})\b\.?\** ?(\S)?", below, re.M)}
        ids = [i["id"] for i in course.get("item", [])]
        for iid, item_mark in listed.items():
            if iid not in ids:
                problems.append(f"courses/README.md: {folder} lists {iid}, which " + (f"is in {everything[iid]} now" if iid in everything else "doesn't exist"))
            elif item_mark in MARKS.values() and item_mark != MARKS[course["status"]]:
                problems.append(f"courses/README.md: {iid} should be marked {MARKS[course['status']]}")
        if listed and (missing := [i for i in ids if i not in listed]):
            problems.append(f"courses/README.md: {folder} doesn't list {', '.join(missing)}")
        if course["status"] == "ready":
            own = root / "courses" / folder / "README.md"
            if not own.is_file():
                problems.append(f"courses/{folder} is ready, but has no README.md")
                continue
            text = own.read_text(encoding="utf-8")
            # (p1a's folder is 1a_repl, so an old course's README may say 1a)
            if missing := [i for i in ids if not re.search(rf"\b(?:{i}|{i[1:] if len(i) > 2 else i})(?:\b|_)", text)]:
                problems.append(f"courses/{folder}/README.md doesn't mention {', '.join(missing)}")
    return problems


# ---------------------------------------------------------------- concepts.toml
def lessons_in(cell: str, items: list[str], course_of: dict[str, str], moved: dict[str, str]) -> list[str]:
    """The lesson ids that a cell of the concept map names: 0b, "E4\u2013E6", "6c to 6h", B3 (all of B3a, B3b, ...) or trackF (all its lessons)."""
    plain = re.sub(r"\]\([^)]*\)", "]", re.sub(r"`[^`]*`", "", cell))
    while re.search(r"\([^()]*\)", plain):
        plain = re.sub(r"\([^()]*\)", " ", plain)
    found: list[str] = []

    def named(word: str) -> list[str]:
        word = moved.get(word, word)
        if word in course_of:
            return [word]
        whole = [i for i in items if course_of[i] == word]
        return whole or [i for i in items if re.fullmatch(r"[A-Zp]\d", word) and re.fullmatch(word + "[a-z]", i)]

    for first, last in re.findall(rf"\b({ITEM_ID}|course\d+|track[A-Z])\b(?:\s*(?:\u2013|to)\s*({ITEM_ID})\b)?", plain):
        start, end = named(first), named(last) if last else []
        if start and end and course_of[start[0]] == course_of[end[-1]]:
            found += items[items.index(start[0]):items.index(end[-1]) + 1]
        else:
            found += start + end
    return list(dict.fromkeys(found))


def concepts_in_map(root: Path) -> list[dict]:
    """[{idea, taught, returns}] from the table under "The threads". The column "Planned" isn't used."""
    courses = _toml(root, "curriculum.toml")["course"]
    course_of = {i["id"]: c["id"] for c in courses for i in c.get("item", [])}
    items = list(course_of)
    moved = {old: i["id"] for c in courses for i in c.get("item", []) for old in i.get("was", []) if old not in course_of}
    table = (root / "docs/CONCEPT-MAP.md").read_text(encoding="utf-8").split("## The threads", 1)[1].split("\n## ", 1)[0]
    rows = []
    for line in re.findall(r"^\| \*\*.*\|$", table, re.M):
        idea, taught, returns, *_ = [cell.replace("\\|", "|").strip() for cell in re.split(r"(?<!\\)\|", line)[1:-1]]
        first = lessons_in(taught, items, course_of, moved)
        rows.append({"idea": idea.strip("*"), "taught": first,
                     "returns": [i for i in lessons_in(returns, items, course_of, moved) if i not in first]})
    return rows


def check_concepts(root: Path) -> list[str]:
    concepts, rows = _toml(root, "concepts.toml")["concept"], concepts_in_map(root)
    ids = [c.get("id") for c in concepts]
    problems = [f"concepts.toml: every concept needs an id of its own ({i})" for i in dict.fromkeys(ids) if not i or ids.count(i) > 1]
    problems += [f"docs/CONCEPT-MAP.md: no lesson found under \"First taught\" for \"{r['idea']}\"" for r in rows if not r["taught"]]
    mine, theirs = ({r["idea"]: (r["taught"], r["returns"]) for r in found} for found in (concepts, rows))
    different = [idea for idea in mine | theirs if mine.get(idea) != theirs.get(idea)]
    if different:
        problems.append(f"concepts.toml and docs/CONCEPT-MAP.md differ for: {'; '.join(different)}. Run: python3 scripts/check_lists.py --write")
    return problems


def write_concepts(root: Path) -> None:
    """Rows keep the id that their title has now; a new title gets an id made of its first words. Rename a row in both files to keep its id."""
    path = root / "concepts.toml"
    ids = {c["idea"]: c["id"] for c in (_toml(root, "concepts.toml")["concept"] if path.exists() else [])}
    lines = ["# The big ideas of the course: an id for each row of docs/CONCEPT-MAP.md, with the lessons that teach it first and where it comes back.",
             "# grader/skills.py calculates the learner's level for each one. Made by: python3 scripts/check_lists.py --write   (it keeps the ids)",
             "# The map is the source: change a row there, then run that command. You may change an id here, as long as it's the only one with that name.", ""]
    used = set(ids.values())
    for row in concepts_in_map(root):
        cid = ids.get(row["idea"])
        if not cid:
            words = re.findall(r"[a-z0-9]+", re.sub(r"\(.*?\)|'", "", row["idea"].lower()))
            size = next(n for n in range(min(3, len(words)), len(words) + 9) if "-".join(words[:n]) + ("" if n <= len(words) else f"-{n}") not in used)
            cid = "-".join(words[:size]) + ("" if size <= len(words) else f"-{size}")
            used.add(cid)

        def listed(ids_: list[str]) -> str:
            return "[" + ", ".join(f'"{i}"' for i in ids_) + "]"
        idea = row["idea"].replace("\\", "\\\\").replace('"', '\\"')
        lines += ["[[concept]]", f'id = "{cid}"', f'idea = "{idea}"', f"taught = {listed(row['taught'])}", f"returns = {listed(row['returns'])}", ""]
    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- quests
def check_quests(root: Path) -> list[str]:
    problems, seen = [], set()
    courses = _toml(root, "curriculum.toml")["course"]
    known = {c["id"] for c in courses} | {i["id"] for c in courses for i in c.get("item", [])}
    for quest in _toml(root, "achievements.toml").get("quest", []):
        name = quest.get("id", "a quest without an id")
        if name in seen:
            problems.append(f"achievements.toml: duplicate quest {name}")
        seen.add(name)
        if len(QUEST_KINDS & quest.keys()) != 1 or not all(quest.get(k) for k in ("id", "title", "text")):
            problems.append(f"achievements.toml: quest {name} needs an id, a title, a text and exactly one of {', '.join(sorted(QUEST_KINDS))}")
        problems += [f"achievements.toml: quest {name} comes after unknown {r!r}" for r in quest.get("after", []) if r not in known]
    return problems


def main() -> int:
    if "--write" in sys.argv:
        write_concepts(ROOT)
    problems = check_course_list(ROOT) + check_concepts(ROOT) + check_quests(ROOT)
    if problems:
        print("lists that don't fit curriculum.toml:")
        for p in problems:
            print("  -", p)
        return 1
    print("course list, concepts and quests OK")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # the marks aren't in every Windows code page
    sys.exit(main())
