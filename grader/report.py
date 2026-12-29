"""The "My answers" page: the learner's XP, badges, skill tree and answered questions as one HTML file, made at the end of a grader run.

    py check.py --report=my-answers.html

GitHub makes the same file on every push and attaches it to the "my-answers" release of the learner's fork (.github/workflows/autograder.yml).
It shows the questions, the learner's own answers, what the grader thought and its hints, but never the right answer:
the page is also for lessons that aren't finished yet. Everything from a file is escaped. Stdlib only.
"""
from __future__ import annotations

import html
import os
import re
from datetime import date
from pathlib import Path

import game
import skills
from helpers import GRADED, learner, read_text_any

MARKS = {"right": ("✓", "right"), "wrong": ("✗", "not right yet"), "empty": ("–", "not answered yet")}
STYLE = """
:root { color-scheme: light dark; --line: #8886; --right: #1a7f37; --wrong: #b3400e; }
@media (prefers-color-scheme: dark) { :root { --right: #56d364; --wrong: #ff9a62; } }
body { font: 1rem/1.5 system-ui, sans-serif; max-width: 46rem; margin: 2rem auto; padding: 0 1rem; }
h2 { margin-top: 2.5rem; border-bottom: 1px solid var(--line); }
ol { list-style: none; padding: 0; }
ol li { padding: .75rem 0; border-bottom: 1px solid var(--line); }
li { break-inside: avoid; }
.question { white-space: pre-wrap; overflow-wrap: anywhere; }
.answer { font-family: ui-monospace, Consolas, monospace; font-weight: 600; white-space: pre-wrap; overflow-wrap: anywhere; }
progress { width: 100%; height: 1rem; }
.badges { display: grid; grid-template-columns: repeat(auto-fill, minmax(13rem, 1fr)); gap: .75rem; list-style: none; padding: 0; }
.badges li { border: 1px solid var(--line); border-radius: 6px; padding: .6rem .8rem; }
.tree, .tree ul { list-style: none; padding: 0; margin: 0; }
.tree ul { margin-left: 1.5rem; padding-left: 1rem; border-left: 2px solid var(--line); }
.tree li { border: 0; padding: .3rem 0; }
.course { border: 1px solid var(--line); border-left: 6px solid var(--line); border-radius: 6px; padding: .4rem .8rem; }
.course.done { border-left-color: var(--right); } .course.open { border-left-color: #0969da; }
.course.locked, .course.planned, .to-earn { opacity: .7; border-style: dashed; }
.right { color: var(--right); } .wrong { color: var(--wrong); } .empty, .small { opacity: .75; }
"""


def question_texts(text: str) -> dict[str, str]:
    """{answer name: the comment lines directly above it}, for answers.txt (`q1: ...`) and Python quizzes (`CLONE = ...`)."""
    found, block = {}, []
    for line in text.splitlines():
        if line.startswith("#"):
            block.append(line[1:].removeprefix(" ").rstrip())
            continue
        if name := re.match(r"(\w+)\s*[:=]", line):
            question = re.sub(rf"^{re.escape(name.group(1))}\.\s*", "", "\n".join(block), flags=re.I)
            found[name.group(1).lower()] = question
        block = []
    return found


def _ideas(ideas: list[skills.Skill], course: str) -> str:
    """The ideas that a course teaches first, with how far the learner has come. Only the ones that have started."""
    rows = [f"{html.escape(s.idea)}: <strong>{skills.LEVELS[s.level]}</strong>" for s in ideas if s.course == course and s.level]
    items = "".join(f"<li>{row}</li>" for row in rows)
    return f'<details class="small"><summary>{len(rows)} idea(s) started here</summary><ul>{items}</ul></details>' if rows else ""


def _tree(branches: list[game.Branch], ideas: list[skills.Skill]) -> str:
    words = {"done": "✓ done", "open": "open", "planned": "being written"}
    rows = []
    for b in branches:
        state = words.get(b.state) or f"🔒 opens after {', '.join(b.needs)}"
        count = f" · {b.done}/{b.total} lessons" if b.total else ""
        children = f"<ul>{_tree(b.children, ideas)}</ul>" if b.children else ""
        rows.append(f'<li><div class="course {b.state}"><strong>{html.escape(b.id)}</strong> {html.escape(b.title)}'
                    f'<div class="small">{html.escape(state)}{count}</div>{_ideas(ideas, b.id)}</div>{children}</li>')
    return "\n".join(rows)


def _badges(badges: list[dict], css: str, mark: str) -> str:
    return "".join(f'<li class="{css}"><strong>{mark} {html.escape(a["title"])}</strong><div class="small">{html.escape(a["text"])}</div></li>'
                   for a in badges)


def _game(passed: set[str], now: game.Standing, ideas: list[skills.Skill]) -> str:
    size, done = now.next_xp - now.level_xp, now.xp - now.level_xp
    ahead = (f'<progress max="{size}" value="{done}" aria-label="XP towards {html.escape(now.next_level)}"></progress>'
             f'<p class="small">{now.next_xp - now.xp} XP to {html.escape(now.next_level)}</p>') if now.next_level else ""
    note = ('<p class="small">Made on GitHub, which only sees your lessons. XP and badges from the daily review are on your PC: '
            'run the grader there to see them.</p>') if os.environ.get("GITHUB_ACTIONS") else ""
    levels = ('<p class="small">In each course: how far you\'ve come with the ideas it teaches first, from Recognition (its quiz passed), Recall (remembered on a later '
              'day) and Application (used again, without a hint) to Transfer (your mentor signed it off).</p>') if ideas else ""
    return f"""<h2>{html.escape(now.level)}: {now.xp} XP</h2>
{ahead}{note}
<h2>Badges ({len(now.badges)} of {len(now.badges) + len(now.to_earn)})</h2>
<ul class="badges">{_badges(now.badges, "earned", "🏅")}{_badges(now.to_earn, "to-earn", "To earn:")}</ul>
<h2>Skill tree</h2>
<p class="small">The beginner path runs from top to bottom. Indented courses are optional branches.</p>
{levels}<ul class="tree">{_tree(game.skill_tree(passed), ideas)}</ul>
"""


def render(entries, passed: set[str], standing: game.Standing | None, ideas: list[skills.Skill] = ()) -> str:
    esc = html.escape
    sections, answered, right = [], 0, 0
    for entry in entries:
        for rel in entry["files"]:
            answers = GRADED.get(rel, [])
            if all(a.status == "empty" for a in answers):
                continue  # not started (or not a file with questions)
            questions = question_texts(read_text_any(learner(rel)))
            rows = []
            for a in answers:
                answered += a.status != "empty"
                right += a.status == "right"
                mark, words = MARKS[a.status]
                hint = f'<div class="small">Hint: {esc(a.hint)}</div>' if a.hint and a.status == "wrong" else ""
                value = f'<div class="answer">{esc(a.value)}</div>' if a.status != "empty" else ""
                rows.append(f'<li><div class="question">{esc(questions.get(a.name.lower()) or a.name)}</div>{value}'
                            f'<div class="{a.status}">{mark} {words}</div>{hint}</li>')
            sections.append(f'<h2>{esc(entry["id"])}: {esc(entry["title"])}</h2>\n<p class="small">{esc(rel)}</p>\n<ol>\n'
                            + "\n".join(rows) + "\n</ol>")
    commit = os.environ.get("GITHUB_SHA", "")[:7]
    made = f"Made on {date.today().isoformat()}" + (f" from commit {commit}" if commit else "")
    body = "\n".join(sections) or "<p>No answered questions yet. Finish a lesson's <code>answers.txt</code>, then check again.</p>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>My answers - Milo Cyber Course</title>
<style>{STYLE}</style>
</head>
<body>
<h1>My answers</h1>
<p class="small">{made}. Only lessons with questions are listed; programs you wrote are in the course folder.</p>
{_game(passed, standing, ideas) if standing else ""}
<h1>Questions</h1>
<p>{answered} question(s) answered, {right} right.</p>
{body}
</body>
</html>
"""


def write(path: Path, entries, passed: set[str], standing: game.Standing | None, ideas: list[skills.Skill] = ()) -> None:
    path.write_text(render(entries, passed, standing, ideas), encoding="utf-8")
