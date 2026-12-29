"""The progress map: where the learner is on the beginner path, read from curriculum.toml and this run's results.

conftest.py calls these at the end of a grader run:
  * too_early_tips(entries): adds "do 0c first" to a FAIL whose `requires` aren't done yet;
  * progress_lines(entries): the "YOUR PROGRESS" block. It's only shown when the run graded every lesson in curriculum.toml,
    because after `pytest -k test_0a` everything else would look unfinished.
"""
from __future__ import annotations

import tomllib
from pathlib import Path

from game import Branch, bar, skill_tree

CURRICULUM = Path(__file__).resolve().parent.parent / "curriculum.toml"  # next to the grader, whichever repo is graded


def _load() -> dict:
    path = CURRICULUM
    return tomllib.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def item_status(entries) -> dict[str, str]:
    """{item id: PASS | SKIP | NOT DONE}. An item is PASS when every one of its tests passed."""
    by_item: dict[str, list[str]] = {}
    for e in entries:
        by_item.setdefault(e["id"], []).append(e["status"])
    out = {}
    for iid, statuses in by_item.items():
        if all(s == "PASS" for s in statuses):
            out[iid] = "PASS"
        elif all(s in ("PASS", "SKIP") for s in statuses):
            out[iid] = "SKIP"
        else:
            out[iid] = "NOT DONE"
    return out


def too_early_tips(entries) -> None:
    """Prefix a FAIL's hint with the lessons it builds on that aren't done yet."""
    data = _load()
    requires = {i["id"]: i.get("requires", []) for c in data.get("course", []) for i in c.get("item", [])}
    done = {iid for iid, s in item_status(entries).items() if s == "PASS"}
    for e in entries:
        missing = [r for r in requires.get(e["id"], []) if r in requires and r not in done]
        # (a SETUP or SYNTAX problem isn't solved by doing earlier lessons, so those keep their own message)
        if e["status"] == "FAIL" and missing and not str(e["detail"]).startswith(("SETUP", "SYNTAX")):
            e["detail"] = f"tip: do {', '.join(missing)} first. " + str(e["detail"])


def _tree_lines(branches: list[Branch], prefix: str = "") -> list[str]:
    """The skill tree as text: the beginner path from top to bottom, optional tracks indented under the course that opens them."""
    lines = []
    for b in branches:
        progress = "(being written)" if b.state == "planned" else f"{bar(b.done, b.total)}  {b.done}/{b.total}"
        note = {"done": "  DONE", "locked": f"  (after {', '.join(b.needs)})"}.get(b.state, "")
        lines.append(f"  {prefix + b.id:<12} {progress:<20}  {b.title}{note}")
        lines += _tree_lines(b.children, prefix + "+- ")
    return lines


def progress_lines(entries) -> list[str]:
    data = _load()
    courses = data.get("course", [])
    graded = {e["id"] for e in entries}
    listed = {i["id"] for c in courses for i in c.get("item", [])}
    if not listed or not listed <= graded:  # a partial run (-k ...): no map
        return []
    status = item_status(entries)
    checkpoints = {c["id"]: c["title"] for c in data.get("checkpoint", [])}

    lines = ["Your skill tree (+- is an optional branch):"]
    lines += _tree_lines(skill_tree({iid for iid, s in status.items() if s == "PASS"}))
    next_item = None
    next_course = None
    for c in courses:
        if c.get("group") != "core" or c.get("status") != "ready":
            continue
        items = [i for i in c.get("item", []) if not i.get("optional")]
        if next_item is None:
            for i in items:
                if status.get(i["id"]) != "PASS":
                    next_item, next_course = i, c
                    break

    extra = [c for c in courses if c.get("group") == "parked" and c.get("status") == "ready"]
    if extra:
        all_items = [i for c in extra for i in c.get("item", [])]
        n_done = sum(status.get(i["id"]) == "PASS" for i in all_items)
        lines.append(f"  Parked courses (optional): {n_done}/{len(all_items)} done")
    lines.append("")

    if next_item is None:
        lines.append("You've finished every ready course on the beginner path. The next one is being written: tell your mentor!")
        return lines
    folder = f"courses/{next_course['folder']}/README.md"
    lines.append(f"You are here: {next_item['id']}  {next_item['title']}   ({folder})")
    if next_item.get("minutes"):
        lo, hi = next_item["minutes"]
        lines.append(f"  usually takes {lo}-{hi} min. Check it with:  py check.py {next_item['id']}")
    if next_course["id"] == "course0" and all(status.get(i["id"]) != "PASS" for i in next_course.get("item", [])):
        if "setup" in checkpoints:
            lines.append(f"Mentor checkpoint first: {checkpoints['setup']}")
    else:
        order = [c for c in courses if c.get("group") == "core"]
        for c in order[order.index(next_course):]:
            if c.get("checkpoint_after"):
                lines.append(f"Next mentor checkpoint: at the end of {c['id']} ({checkpoints.get(c['checkpoint_after'], '')})")
                lines.append(f"  To prepare for it:  py review.py --checkpoint {c['checkpoint_after']}")
                break
    return lines


if __name__ == "__main__":
    print("The progress map is printed at the end of a full grader run:  py -m pytest")
