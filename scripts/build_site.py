"""Build the course website (GitHub Pages) from the same Markdown files the learner has on their PC.

    python3 scripts/build_site.py           # build into build/site/html
    python3 scripts/build_site.py --open    # ... and open it in the browser

Needs mdBook (https://github.com/rust-lang/mdBook/releases) on PATH, or $MDBOOK pointing at it. Learners don't need this.
.github/workflows/pages.yml runs it on every push to main and publishes the result.

What it does: copies the learner-facing pages (README, guide/, courses/) and their pictures into build/site/src, writes the
sidebar (SUMMARY.md) in curriculum.toml's order, and changes the links that would not work on a website:
  * a link to a glossary word gets that word's definition as a tooltip;
  * a link to anything that isn't a page (answers.txt, scripts, docs/) goes to GitHub, and exercise files say where they are on the PC.
The Markdown in the repo is never changed. Stdlib only.
"""
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "build" / "site"
GITHUB = "https://github.com/meltingscales/MiloCyberCourse"
GLOSSARY = "courses/course0-computerFoundations/GLOSSARY.md"
SERVED = {".svg", ".png", ".jpg", ".gif", ".pdf"}
GUIDE = ["START-HERE", "SETUP", "EDITOR", "CHECKING-YOUR-WORK", "WHEN-YOU-ARE-STUCK", "GETTING-UPDATES", "CERTIFICATIONS", "PORTFOLIO"]
GROUPS = {"core": "The beginner path", "track": "Later tracks (optional)", "parked": "Parked: being reorganised"}

# Code comes first, so a link inside a code example is left alone.
CODE_OR_LINK = re.compile(r"^```.*?^```|`[^`\n]+`|\]\(([^)\s]+)\)", re.S | re.M)


def page_title(rel: str) -> str:
    return re.search(r"^# (.+)$", (ROOT / rel).read_text(encoding="utf-8"), re.M).group(1).strip()


def lesson_page(folder: str, item_id: str) -> str | None:
    """The README of an item: 0a -> 0a_*/, and p4a / A2a -> 4a_*/ / 2a_*/ (parked and track folders kept their old names)."""
    for prefix in (item_id, item_id[1:]):
        for readme in (ROOT / "courses" / folder).glob(f"{prefix}_*/README.md"):
            return readme.relative_to(ROOT).as_posix()
    return None


def sidebar() -> tuple[str, list[str]]:
    """SUMMARY.md, and the pages it lists. mdBook only builds pages that are listed there."""
    pages: list[str] = []

    def entry(rel: str, depth: int = 0, title: str | None = None) -> str:
        pages.append(rel)
        return f"{'  ' * depth}- [{title or page_title(rel)}]({rel})"

    lines = ["# Summary", "", "[Welcome](README.md)", "", "# Getting started", ""]
    pages.append("README.md")
    lines += [entry(f"guide/{name}.md") for name in GUIDE]
    lines += [entry(GLOSSARY), entry("courses/README.md", title="All courses")]
    courses = tomllib.loads((ROOT / "curriculum.toml").read_text(encoding="utf-8"))["course"]
    for group, heading in GROUPS.items():
        lines += ["", f"# {heading}", ""]
        for course in (c for c in courses if c["group"] == group):
            title = f"{course['id']}: {course['title']}"
            readme = f"courses/{course['folder']}/README.md"
            if group == "track" and course["status"] == "planned" and not course.get("item"):
                continue  # only an idea so far: it's in "All courses" (the same rule as game.is_idea)
            if not (ROOT / readme).exists():
                lines.append(f"- [{title}]()")  # no page yet: mdBook shows it greyed out
                continue
            lines.append(entry(readme, title=title))
            for item in course.get("item", []):
                if lesson := lesson_page(course["folder"], item["id"]):
                    lines.append(entry(lesson, 1, f"{item['id']}: {item['title']}"))
    return "\n".join(lines) + "\n", pages


def glossary_tips() -> dict[str, str]:
    """{anchor: first paragraph of the definition, as plain text}"""
    tips = {}
    for part in re.split(r"^### ", (ROOT / GLOSSARY).read_text(encoding="utf-8"), flags=re.M)[1:]:
        heading, _, body = part.partition("\n")
        anchor = re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")
        text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", body.strip().split("\n\n")[0])
        tips[anchor] = " ".join(text.replace("**", "").replace("`", "").split())
    return tips


def web_links(rel: str, text: str, pages: set[str], tips: dict[str, str]) -> str:
    def link(target: str, title: str = "") -> str:
        if not title:
            return f"]({target})"
        for char in '\\"<&':  # keep it plain text inside a Markdown title
            title = title.replace(char, "\\" + char)
        return f']({target} "{title}")'

    def fix(match: re.Match) -> str:
        target = match.group(1)
        if target is None or re.match(r"https?:|mailto:", target):
            return match.group(0)
        path, _, anchor = target.partition("#")
        dest = (ROOT / rel).parent.joinpath(path).resolve() if path else ROOT / rel
        name = dest.relative_to(ROOT).as_posix()
        if name == GLOSSARY and rel != GLOSSARY:
            return link(target, tips.get(anchor, ""))
        if name in pages:  # mdBook turns README.md into index.html, but not the links to it
            return link(re.sub(r"README\.md(?=#|$)", "index.md", target))
        if dest.suffix in SERVED:
            return match.group(0)
        url = f"{GITHUB}/{'tree' if dest.is_dir() else 'blob'}/main/{name}" + (f"#{anchor}" if anchor else "")
        on_pc = name.startswith("courses/") and dest.is_file()
        return link(url, f"On your PC, open this file in VS Code: {name}" if on_pc else "")

    return CODE_OR_LINK.sub(fix, text)


def main() -> int:
    mdbook = os.environ.get("MDBOOK") or shutil.which("mdbook")
    if not mdbook:
        print("mdBook not found. Get it from https://github.com/rust-lang/mdBook/releases, or set $MDBOOK to its path.")
        return 1
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(ROOT / "site", OUT)
    src = OUT / "src"
    summary, pages = sidebar()
    tips = glossary_tips()
    for rel in pages:
        (src / rel).parent.mkdir(parents=True, exist_ok=True)
        text = (ROOT / rel).read_text(encoding="utf-8")
        (src / rel).write_text(web_links(rel, text, set(pages), tips), encoding="utf-8")
        for picture in (ROOT / rel).parent.iterdir():
            if picture.suffix in SERVED:
                shutil.copy(picture, (src / rel).parent)
    (src / "SUMMARY.md").write_text(summary, encoding="utf-8")
    result = subprocess.run([mdbook, "build", *(["--open"] if "--open" in sys.argv[1:] else []), str(OUT)])
    if result.returncode == 0:
        print(f"{len(pages)} pages built: {OUT / 'html' / 'index.html'}")
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
