"""Check that relative links and pictures in the course's Markdown files point at files (and headings) that exist.

    py scripts/check_links.py            # from the repo root
    python3 scripts/check_links.py PATH  # PATH = the course repo root (the solutions CI uses .course)

Checks every *.md outside .git/.venv/.solutions/build. Web links (http/https/mailto) are not fetched.
For `file.md#anchor` links, the anchor must match a heading in that file, using GitHub's rule
(lower-case; drop punctuation except - and _; spaces become -). Fenced code blocks are skipped.
Stdlib only.
"""
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "build", ".venv", ".solutions", "node_modules", "__pycache__"}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")


def strip_code(text: str) -> str:
    """Drop fenced code blocks and inline code, which may contain example links."""
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    text = text.replace("\\`", "")  # an escaped backtick (e.g. **Ctrl+\`**) is not inline code
    return re.sub(r"`[^`\n]*`", "", text)


def slug(heading: str) -> str:
    heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)  # [text](link) -> text
    heading = heading.replace("`", "").replace("*", "").strip().lower()
    heading = re.sub(r"[^\w\- ]", "", heading)
    return heading.replace(" ", "-")


def anchors(md: Path) -> set[str]:
    found, counts = set(), {}
    for line in strip_code(md.read_text(encoding="utf-8")).splitlines():
        m = HEADING.match(line)
        if m:
            s = slug(m.group(1))
            n = counts.get(s, 0)
            found.add(s if n == 0 else f"{s}-{n}")
            counts[s] = n + 1
    found.update(re.findall(r'<a (?:id|name)="([^"]+)"', md.read_text(encoding="utf-8")))
    return found


def main() -> int:
    problems = []
    for md in sorted(ROOT.rglob("*.md")):
        if SKIP_DIRS & set(md.relative_to(ROOT).parts):
            continue
        for target in LINK.findall(strip_code(md.read_text(encoding="utf-8"))):
            if re.match(r"^(https?:|mailto:)", target):
                continue
            path_part, _, anchor = target.partition("#")
            dest = md if not path_part else (md.parent / path_part).resolve()
            where = md.relative_to(ROOT)
            if not dest.exists():
                problems.append(f"{where}: link to missing {target}")
            elif anchor and dest.suffix == ".md" and anchor not in anchors(dest):
                problems.append(f"{where}: no heading for #{anchor} in {path_part or md.name}")
    if problems:
        print("broken links:")
        for p in problems:
            print("  -", p)
        return 1
    print("links OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
