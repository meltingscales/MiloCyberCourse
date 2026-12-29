"""Check curriculum.toml against the grader and the course folders.

    py scripts/check_curriculum.py            # from the repo root
    python3 scripts/check_curriculum.py PATH  # PATH = the course repo root (the solutions CI uses .course)

Fails (exit 1) when:
  * a course or item id is duplicated, or a `requires` / `checkpoint_after` names something that doesn't exist;
  * `requires` has a cycle;
  * a "ready" course has no folder under courses/;
  * the grader has an item marker that curriculum.toml doesn't list, or the other way round
    (each item must be listed under the course whose folder the grader's marker names);
  * spaced recall: an item with `minutes` (written to the lesson template) has no `recalls`, unless nothing comes before it;
    a `recalls` id doesn't come earlier (it must be reachable through `requires`); or the lesson's README has no "## Remember?".
  * exam markers: an item has no `certs` field (except in cert_report.py's PENDING courses), or it names an exam or objective that
    certifications.toml doesn't have, or an unknown kind of evidence. An objective that we chose but no lesson teaches is only a warning.
  * achievements.toml: a badge names an unknown lesson or course, has no condition or several, or the levels don't start at 0 and go up.
Stdlib only (tomllib, Python 3.11+).
"""
import re
import sys
import tomllib
from pathlib import Path

import cert_report

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def grader_items() -> dict[str, set[str]]:
    """{course folder: {item ids}} from the @pytest.mark.item(C, "id", ...) markers in grader/test_*.py."""
    found: dict[str, set[str]] = {}
    for test in sorted((ROOT / "grader").glob("test_*.py")):
        text = test.read_text(encoding="utf-8")
        course = re.search(r'^C = "([^"]+)"', text, re.M)
        if not course:
            err(f"{test.name}: no `C = \"<course folder>\"` constant")
            continue
        found.setdefault(course.group(1), set()).update(re.findall(r'mark\.item\(C, "([^"]+)"', text))
    return found


def main() -> int:
    data = tomllib.loads((ROOT / "curriculum.toml").read_text(encoding="utf-8"))
    checkpoints = {c["id"] for c in data.get("checkpoint", [])}
    courses = data.get("course", [])

    ids: dict[str, str] = {}          # id -> "course" | "item"
    requires: dict[str, list[str]] = {}
    before: dict[str, list[str]] = {}  # what must come earlier: an item needs its requires + its course's requires;
                                       # a course counts as done when its requires and all its items are
    items_of: dict[str, tuple[dict, str]] = {}  # item id -> (item, course folder)
    listed: dict[str, set[str]] = {}  # folder -> item ids
    for course in courses:
        cid, folder = course["id"], course["folder"]
        for key in ("group", "status", "title"):
            if key not in course:
                err(f"course {cid}: missing `{key}`")
        if course.get("group") not in ("core", "parked", "track"):
            err(f"course {cid}: group must be core, parked or track")
        if course.get("status") not in ("planned", "ready"):
            err(f"course {cid}: status must be planned or ready")
        if cid in ids:
            err(f"duplicate id {cid}")
        ids[cid] = "course"
        requires[cid] = course.get("requires", [])
        if course.get("checkpoint_after") and course["checkpoint_after"] not in checkpoints:
            err(f"course {cid}: checkpoint_after names unknown checkpoint {course['checkpoint_after']!r}")
        if course.get("status") == "ready" and not (ROOT / "courses" / folder).is_dir():
            err(f"course {cid}: status is ready but courses/{folder}/ doesn't exist")
        listed[folder] = set()
        before[cid] = list(course.get("requires", [])) + [i["id"] for i in course.get("item", [])]
        for item in course.get("item", []):
            iid = item["id"]
            before[iid] = list(item.get("requires", [])) + list(course.get("requires", []))
            items_of[iid] = (item, folder)
            if iid in ids:
                err(f"duplicate id {iid}")
            ids[iid] = "item"
            requires[iid] = item.get("requires", [])
            if "added_after" in item and item["added_after"] not in [i["id"] for i in course["item"]]:
                err(f"item {iid}: added_after must be an item of the same course (its assessment)")
            listed[folder].add(iid)
            m = item.get("minutes")
            if m is not None and not (isinstance(m, list) and len(m) == 2 and 0 < m[0] <= m[1]):
                err(f"item {iid}: minutes must be [min, max]")

    for name, reqs in requires.items():
        for r in reqs:
            if r not in ids:
                err(f"{name}: requires unknown id {r!r}")

    # cycles (depth-first search)
    state: dict[str, int] = {}

    def visit(node: str, path: list[str]) -> None:
        if state.get(node) == 1:
            err("requires cycle: " + " -> ".join(path + [node]))
            return
        if state.get(node) == 2:
            return
        state[node] = 1
        for nxt in requires.get(node, []):
            if nxt in ids:
                visit(nxt, path + [node])
        state[node] = 2

    for node in requires:
        visit(node, [])

    # spaced recall
    def earlier(node: str) -> set[str]:
        seen: set[str] = set()
        stack = list(before.get(node, []))
        while stack:
            n = stack.pop()
            if n not in seen:
                seen.add(n)
                stack.extend(before.get(n, []))
        return seen

    for iid, (item, folder) in items_of.items():
        prior = earlier(iid)
        recalls = item.get("recalls", [])
        if "minutes" in item and not recalls and any(ids.get(n) == "item" for n in prior):
            err(f"item {iid}: has `minutes` but no `recalls` (which earlier lessons does its \"Remember?\" bring back?)")
        for r in recalls:
            if r not in ids:
                err(f"item {iid}: recalls unknown id {r!r}")
            elif r not in prior:
                err(f"item {iid}: recalls {r}, which doesn't come before it (not reachable through `requires`)")
        if recalls:
            # A2a -> 2a_*/: tracks A to C kept their old folder names
            readmes = [p for prefix in (iid, iid[1:]) for p in (ROOT / "courses" / folder).glob(f"{prefix}_*/README.md")]
            if readmes and "## Remember?" not in readmes[0].read_text(encoding="utf-8"):
                err(f"item {iid}: {readmes[0].relative_to(ROOT).as_posix()} has no \"## Remember?\" section")

    rules = tomllib.loads((ROOT / "achievements.toml").read_text(encoding="utf-8"))
    levels = [lv["xp"] for lv in rules["level"]]
    if levels[0] != 0 or levels != sorted(set(levels)):
        err("achievements.toml: levels must start at 0 xp and go up")
    seen_badges = set()
    for badge in rules["achievement"]:
        if badge["id"] in seen_badges:
            err(f"achievements.toml: duplicate id {badge['id']}")
        seen_badges.add(badge["id"])
        if len({"needs", "lessons", "remembered"} & badge.keys()) != 1 or not badge.get("title") or not badge.get("text"):
            err(f"achievements.toml: {badge['id']} needs a title, a text and exactly one of needs / lessons / remembered")
        for r in badge.get("needs", []):
            if r not in ids:
                err(f"achievements.toml: {badge['id']} needs unknown id {r!r}")

    cert_errors, cert_warnings = cert_report.problems(cert_report.read_toml(ROOT / "certifications.toml"), courses)
    errors.extend(cert_errors)

    graded = grader_items()
    for folder, items in graded.items():
        if folder not in listed:
            err(f"grader course {folder!r} is not in curriculum.toml")
            continue
        for iid in sorted(items - listed[folder]):
            err(f"grader item {iid} ({folder}) is not listed in curriculum.toml")
    for folder, items in listed.items():
        for iid in sorted(items - graded.get(folder, set())):
            err(f"curriculum.toml item {iid} ({folder}) has no grader test")

    for w in cert_warnings:
        print("warning:", w)
    if errors:
        print("curriculum.toml problems:")
        for e in errors:
            print("  -", e)
        return 1
    n_items = sum(len(v) for v in listed.values())
    print(f"curriculum.toml OK: {len(courses)} courses, {n_items} items, {len(checkpoints)} checkpoints")
    return 0


if __name__ == "__main__":
    sys.exit(main())
