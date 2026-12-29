# Lesson template

**Audience:** whoever writes a lesson (people or AI agents). Every new lesson on the beginner path follows this.
**Why:** Milo's feedback asked for a consistent structure that separates *instruction*, *guided practice* and *assessment*
(see [the feedback](Milo_Cyber_Course_Curriculum_Feedback.md#recommended-lesson-structure) and
[the roadmap](REVAMP-ROADMAP-2026.md)). Before writing, re-read the roadmap's
[learner profile](REVAMP-ROADMAP-2026.md#learner-profile).

## Files in a lesson folder

```
courses/course5-pythonFromZero/5h_if_else/
  README.md        # INSTRUCTION: the sections below, in this order
  demo.py          # a complete, working example that the README walks through (not graded)
  quiz.txt         # first 2–3 "what does this print?" questions (Predict), then 2–3 about the ideas (Quick quiz); graded with check_answers
  guided.py        # GUIDED LAB: partly done, with FILLMEIN prompts; run it and it checks itself and prints [ok] / [not yet] + a hint
  exercise.py      # ASSESSMENT: the independent task, graded by pytest against the reference
```

Not every lesson needs every file. A concepts-only lesson (e.g. course3 "CIA triad") can be README + `quiz.txt` only.

**`guided.py`** (models: 5a to 5m):
* It must not need pytest: `py guided.py` is enough. It isn't graded, and the grader doesn't open it.
* It always runs, also with every gap open: a first line gives the name FILLMEIN a harmless value (`FILLMEIN = ""`), so a gap is a wrong value and never a crash.
* 3–5 numbered steps, each with a comment that says what to do. Then a line "don't change anything below", and the self-check under it, all in one file.
* The check prints `[ok]      step 1` or `[not yet] step 1: hint`, and `All done.` at the end. Plain ASCII: an old Windows console can't print ✓. Where it can, it runs the learner's part again with *other* values, so a typed-in result isn't enough.
* A test in `tests/` runs the solved file (it must reach `All done.`) and the skeleton (it must not, and it must not crash). Models: `tests/test_course5_demos.py`, which also
  checks that the page shows what `demo.py` and the short examples really print.

**`exercise.py`** with `input()` or with values at the top: `grader/screen.py` plays it with typed answers and changed values, and compares what it *prints* (not the wording of its questions).

Also, for every lesson:
* an entry in [`curriculum.toml`](../curriculum.toml) (`id`, `title`, `requires`, `minutes`, `recalls`),
* a line in [`courses/README.md`](../courses/README.md) and in the course's own README,
* its new words in the [Glossary](../courses/course0-computerFoundations/GLOSSARY.md), one `###` heading per term,
* the solved files at the same path in the solutions repo, and a test with an `item` marker (see CLAUDE.md).

## README.md sections (all required; keep each short)

The grader suggests `py feedback.py <id>` when a lesson first passes, so a lesson page doesn't have to.
A course ends with an **assessment** item in two versions (models: 2k and G12; see CLAUDE.md).
A course's own README (not a lesson's) ends with **Connects to**: where its ideas come back in other courses, from the
[concept map](CONCEPT-MAP.md).


1. **Before you start** (assumed knowledge): links to the exact earlier lessons. Under it, the readiness check: `**Ready?** Can you ...? If not, reread [5c](...) first.`
   Ask for one thing the learner can *do* that this lesson needs, and don't repeat a "Remember?" question.
2. **Remember?** (spaced recall; every lesson except a path's first): 2–3 questions with the answer hidden in `<details>`, from the
   previous lesson or two, one 3–6 lessons back, and one from an earlier course. List those lesson ids in `recalls` in `curriculum.toml`.
   How to choose them, and which ideas connect: the [concept map](CONCEPT-MAP.md).
3. **Why it matters**: one or two sentences with a concrete security or everyday example.
   Then **You will be able to**: 2–4 learning objectives.
4. **New words**: each term defined in one or two plain sentences, linked to its Glossary entry.
5. **The idea**: the concept explained directly, with an analogy from everyday or office work where it helps.
   External links go in "Want more?" at the end, never in place of the explanation.
   When the lesson uses an earlier idea in a new way, say so ("this is 0b again: ..."): that's the strongest kind of recall.
6. **Demo**: walk through `demo.py` line by line. A demo and a guided lab say **where** to start (which folder), the **goal**, what you **should see**, and how to start over.
   **More examples** (`## More examples`, right after the demo): 2–4 short worked cases with *other* values than the demo, the exercise and the quiz. Go from easy to a surprise: a plain case, an edge or a typical
   mistake, a case from work or security, and at the end one to solve first, with its answer in `<details>`. The learner may skip it. `tests/test_more_examples.py` runs each `python`, `c`, `asm`, `powershell` and `sql` block
   that is followed by a `text` block, and compares the output (typed answers: `<!-- typed: 15 | yes -->` above the `text` block). Other tests of a page ignore this section.
7. **Predict**: the first questions of `quiz.txt` ("what does this print?"), answered **before** running anything. The expected answers in the solutions repo are calculated by running the snippets, never typed by hand.
8. **Guided practice**: how to run `guided.py`, and what `[ok]` and `[not yet]` mean.
9. **Your turn**: the graded exercise, with its exact input/output spec. It's like the demo or the guided task, but never the same, and with less help.
10. **Common mistakes** (or **Common errors**; the grader's WHAT NOW block looks for either heading): the 3–5 most likely error messages for *this* lesson, what each means, and the fix. Include at least one
   "wrong folder" case and one "typo/syntax" case where they apply. Link to [When you're stuck](../guide/WHEN-YOU-ARE-STUCK.md) for the rest.
11. **Time**: a typical range ("20–40 min"), plus: "if you're past double this, stop and ask your mentor; that's information, not failure."
12. **Quick quiz**: 3–5 questions on this lesson's ideas, graded with `check_answers` (`quiz.txt`). In a programming lesson, they're the rest of the file that "Predict" began. In a lesson whose exercise already is an
   `answers.txt` with questions, that is the quiz. Ask about the idea in a new example, not for a sentence from the page.
    **Explain it back**: one question to answer out loud, with a model answer in `<details>`. Not graded; the mentor can ask it at a checkpoint.
13. **Stop point**: "Good place to stop" or "Keep going", and any mentor checkpoint.
14. **Optional challenge**: clearly marked; never needed for later lessons.

## Hints

`py check.py 5h --hint` gives hints in four layers, and `grader/hints.py` makes them from what's already there. Good hints need three things from you:

* Each question has a `#hint` line in the solutions repo. Name the numbered part when there is one ("The idea, part 3: ..."), because layer 2 then shows that part of the page.
* "The idea" has numbered parts, each starting with `**1. ...**`.
* Choices are written `a) ...   b) ...` or `(yes or no)` or `(setup / folder / typo)`, so layer 3 can take some away.

A glossary entry has a definition that makes sense on its own (it becomes the tooltip), then a line with an example, related words and the lesson that teaches it.

## Writing rules

* At most **two new concepts** per lesson, both explained in "The idea". Nothing the exercise needs may be left for the learner to research.
* Short sentences. Define a word before using it, or link it to the Glossary the first time it appears.
* Commands are Windows-first, as the learner types them: `py check.py 5h`, `py demo.py`.
  (`py check.py` selects the item by its exact id. Don't tell learners `-k 5h`: `-k` matches any part of a name, so it would also match `A5h`.)
* "Remember?" questions also feed the daily review (`py review.py`), so each has to make sense **outside its lesson**. Start with the lesson it asks about
  ("From 0b: ..."), and add new ones at the end of the section: the review remembers them by number.
* Every page starts with a breadcrumb and ends with previous/next links, so the learner never has to guess where to go.

* **Every lesson has at least one diagram**, and ideally one for each main idea. Diagrams are Mermaid or SVG. Use a ```` ```mermaid ```` block for flows and sequences, and an `.svg` file in the lesson folder, embedded with
  `![what it shows](name.svg)`, when the layout matters. Give an SVG a white background (dark mode) and a `<title>`.
  Follow every diagram with an "In words:" paragraph that says the same thing, for when it doesn't load.
* The lessons are also the [course website](https://meltingscales.github.io/MiloCyberCourse/), built from the same files by `scripts/build_site.py`.
  Link words to `GLOSSARY.md#term`: the first paragraph of the definition becomes the tooltip, so it has to make sense on its own.

Python from 5m on has type hints on every function, in the files and on the page (see "Conventions" in `CLAUDE.md`).

## Copy-paste README skeleton

```markdown
# 5h: if and else

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5h: if and else**

**Time:** 20–40 min · **Before you start:** [5g: comparisons, True and False](../5g_comparisons/README.md)

**Ready?** Can you write a comparison that is `False`? If not, reread [5g](../5g_comparisons/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5g: what does `3 > 2` give you?
   <details><summary>Answer</summary><code>True</code>: a comparison's answer is a boolean.</details>
2. From trackF's F3: what did `if` / `elseif` / `else` do in the tidy script?
   <details><summary>Answer</summary>Picked one folder per file: only the first matching branch runs. Python's <code>if</code>/<code>elif</code>/<code>else</code> is the same idea.</details>

## Why it matters
...

## You will be able to
- ...

## New words
- **[branch](../../course0-computerFoundations/GLOSSARY.md#branch)**: ...

## The idea
...

## Demo
**Where:** this lesson's folder. **Goal:** ... Open `demo.py` and run it (▶ in VS Code, or `py demo.py` in the terminal). **You should see** ... To start over: ...

## Predict
Open [`quiz.txt`](quiz.txt) and answer the first three questions: *what does this print?* Write down your guess before you run anything.

## Guided practice
Run `py guided.py`. Each `[ok]` is a step done; each `[not yet]` comes with a hint. Replace the `FILLMEIN`s, one at a time, until it says `All done.`

## Your turn
Fill in `exercise.py`. It must ... (exact spec). Check: `py check.py 5h`

## Common errors
| You see | It means | Fix |
|---|---|---|
| `IndentationError: expected an indented block` | ... | ... |
| `can't open file 'exercise.py'` | wrong folder | ... |

If you've been at this for more than 80 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the rest of [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py 5h`.

## Explain it back
...

<details><summary>One good answer</summary>...</details>

## Stop point
✅ Good place to stop for today.

## Optional challenge
...

---
← [5g: comparisons](../5g_comparisons/README.md) · Next: **[5i: lists →](../5i_lists/README.md)**
```
