# Lesson template

**Audience:** whoever writes a lesson (people or AI agents). Every new lesson on the beginner path follows this.
**Why:** Milo's feedback asked for a consistent structure that separates *instruction*, *guided practice* and *assessment*
(see [the feedback](Milo_Cyber_Course_Curriculum_Feedback.md#recommended-lesson-structure) and
[the roadmap](REVAMP-ROADMAP-2026.md)). Before writing, re-read the roadmap's
[learner profile](REVAMP-ROADMAP-2026.md#learner-profile).

## Files in a lesson folder

```
courses/course5-pythonFromZero/5d_if_else/
  README.md        # INSTRUCTION: the sections below, in this order
  demo.py          # a complete, working example that the README walks through (not graded)
  predict.py       # "what will this print?" answers, graded with check_quiz (cheap and quick)
  guided.py        # GUIDED LAB: partly done, with FILLMEIN prompts; run it and it checks itself and prints ✓/✗ + a hint
  exercise.py      # ASSESSMENT: the independent task, graded by pytest against the reference
```

Not every lesson needs every file. A concepts-only lesson (e.g. course3 "CIA triad") can be README + `predict.py`/quiz only.
The guided lab must not need pytest: `py guided.py` is enough, because it has to work before the learner knows what pytest is.

Also, for every lesson:
* an entry in [`curriculum.toml`](../curriculum.toml) (`id`, `title`, `core`, `requires`, `minutes`),
* a line in [`courses/README.md`](../courses/README.md) and in the course's own README,
* its new words in the [Glossary](../courses/course0-computerFoundations/GLOSSARY.md), one `###` heading per term,
* the solved files at the same path in the solutions repo, and a test with an `item` marker (see CLAUDE.md).

## README.md sections (all required; keep each short)

1. **Before you start** (assumed knowledge): links to the exact earlier lessons.
2. **You will be able to**: 2–4 learning objectives.
3. **New words**: each term defined in one or two plain sentences, linked to its Glossary entry.
4. **The idea**: the concept explained directly, with an analogy from everyday or office work where it helps.
   External links go in "Want more?" at the end, never in place of the explanation.
5. **Demo**: walk through `demo.py` line by line.
6. **Predict**: what `predict.py` asks, and how to check it.
7. **Guided practice**: how to run `guided.py`, and what its ✓/✗ output means.
8. **Your turn**: the graded exercise, with its exact input/output spec.
9. **Common errors**: the 3–5 most likely error messages for *this* lesson, what each means, and the fix. Include at least one
   "wrong folder" case and one "typo/syntax" case where they apply. Link to [When you're stuck](../guide/WHEN-YOU-ARE-STUCK.md) for the rest.
10. **Time**: a typical range ("20–40 min"), plus: "if you're past double this, stop and ask your mentor; that's information, not failure."
11. **Stop point**: "Good place to stop" or "Keep going", and any mentor checkpoint.
12. **Optional challenge**: clearly marked; never needed for later lessons.

## Writing rules

* At most **two new concepts** per lesson, both explained in "The idea". Nothing the exercise needs may be left for the learner to research.
* Short sentences. Define a word before using it, or link it to the Glossary the first time it appears.
* Commands are Windows-first, as the learner types them: `py -m pytest -k test_5d`, `py demo.py`.
  (Use `-k test_5d` rather than `-k 5d`: `-k` matches any part of a name, so `5d` would also match a track item like `A5d`.)
* Every page starts with a breadcrumb and ends with previous/next links, so the learner never has to guess where to go.

## Copy-paste README skeleton

```markdown
# 5d: if and else

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5d: if and else**

**Time:** 20–40 min · **Before you start:** [5c comparisons](../5c_comparisons/README.md), [5b booleans](../5b_booleans/README.md)

## You will be able to
- ...

## New words
- **[branch](../../course0-computerFoundations/GLOSSARY.md#branch)**: ...

## The idea
...

## Demo
Open `demo.py` and run it (▶ in VS Code, or `py demo.py` in the terminal). ...

## Predict
Open `predict.py` and write what you think each snippet prints. Check: `py -m pytest -k test_5d_predict`

## Guided practice
Run `py guided.py`. Each ✓ is a step done; each ✗ comes with a hint. Fill in the `FILLMEIN`s until it's all ✓.

## Your turn
Fill in `exercise.py`. It must ... (exact spec). Check: `py -m pytest -k test_5d`

## Common errors
| You see | It means | Fix |
|---|---|---|
| `IndentationError: expected an indented block` | ... | ... |
| `can't open file 'exercise.py'` | wrong folder | ... |

If you've been at this for more than 80 minutes, stop and ask your mentor; that's information, not failure.

## Stop point
✅ Good place to stop for today.

## Optional challenge
...

---
← [5c comparisons](../5c_comparisons/README.md) · Next: **[5e lists →](../5e_lists/README.md)**
```
