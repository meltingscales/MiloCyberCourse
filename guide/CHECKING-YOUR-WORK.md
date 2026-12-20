# Checking your work

[README](../README.md) › [Start here](START-HERE.md) › **Checking your work**

The **[grader](../courses/course0-computerFoundations/GLOSSARY.md#grader)** runs your code on test inputs and compares the results with a correct
[reference solution](../courses/course0-computerFoundations/GLOSSARY.md#reference-solution).
It cares about *results*: your code can look completely different from the reference, as long as it gives the same answers.
(File names, and the function names a lesson asks for, do have to match exactly, because that's how the grader finds your work.)

**Time:** about 15 minutes.

## On your PC (fast, do this often)

In the VS Code terminal (**Ctrl+\`**), from the course folder:

```powershell
py check.py 0a         # check one lesson (here: 0a)
py check.py 0a 0b      # check several lessons
py check.py course1    # check one course
py check.py            # check everything, and see your progress map
```

Each lesson tells you its exact command. `check.py` is a short way to run the grader, which is called pytest.
You may see `py -m pytest -k test_0a` in older pages and in the `answers.txt` files: it does the same job.
(On a Mac or Linux, type `python3` instead of `py`.)

## On GitHub (automatic, every time you upload)

1. In GitHub Desktop, your changed files appear on the left. Type a short summary of what you did, click **Commit to main**, then **Push origin**.
   ("Commit" saves a snapshot; "push" uploads it. Course6 explains both properly.)
2. On GitHub, open your copy of the course → **Actions** tab → the newest run → **Summary**. The results table is there.

Your PC and GitHub run the same grader, so you normally only need GitHub to back up your work.
The exceptions are lessons marked SKIP on your PC (below): GitHub can grade those.

## Reading the results table

The grader ends with a table like this:

```
| Course               | Item | Title         | Test                  | Status | Details / hint                         |
|----------------------|------|---------------|-----------------------|--------|----------------------------------------|
| course904-pythonExcel| p4a  | apple stats   | test_p4a_stats        | PASS   |                                        |
| course901-programmin | p1f  | slots: payout | test_p1f_payout       | FAIL   | payout(['SEVEN', ...], 1) should be 50 |
| trackB-C             | B3d  | qsort 1M ...  | test_B3d_sort         | TODO   | FILLMEIN left: sort.c does not compile |
```

Read it left to right: which course, which lesson (**Item**), what was checked (**Title**), the result (**Status**), and a hint.

| Status | What it means | What to do |
|--------|---------------|------------|
| **PASS** | Your result matches the reference. | Nothing. Well done. |
| **TODO** | The file still contains `FILLMEIN`, so you haven't finished it yet. TODO never counts as a failure. | Carry on with the lesson. |
| **FAIL** | You've finished (no `FILLMEIN` left), but a result is wrong. | Read the hint in the last column: it usually says which input gave the wrong answer. |
| **MISSING** | A file the lesson needs isn't there. The hint says what it found instead: a near-miss name, wrong capital letters, the file in another folder, or how to get a deleted file back. | Follow the hint. |
| **SKIP** | This PC can't run that check (for example, it needs a tool you don't have). | Nothing. GitHub will grade it when you push. |

A FAIL can mean several different things: a typo, a wrong folder, a setup problem, or a real misunderstanding.
When the grader can tell which, the hint starts with a label:

| Hint starts with | What it means | What to do |
|------------------|---------------|------------|
| **SETUP:** | Something is missing from your computer, such as a Python package. It isn't your work. | Do what the hint says, or run the setup check: `py scripts\check_setup.py` |
| **SYNTAX:** | Python can't read your file at all, so nothing else could be checked. The hint gives the line. | Fix that line first: look for a missing `:`, `)` or quote. Then check again. |
| **tip: do 0c first.** | This lesson builds on an earlier one you haven't finished. | Finish the earlier lesson, then come back. |

Without a label, it's a wrong answer: the hint says what was expected.
[When you're stuck](WHEN-YOU-ARE-STUCK.md) helps with the rest.

## Your progress map

When you check **everything** (`py check.py`, with no lesson after it), the grader ends with a map of the beginner path:

```
The beginner path:
  course0   ######......  3/6     Computer foundations
  course1   ............  0/7     Terminal and filesystem foundations
  course2   (being written)       How the internet and networks work

You are here: 0d  Processes   (courses/course0-computerFoundations/README.md)
  usually takes 20-30 min. Check it with:  py check.py 0d
Next mentor checkpoint: at the end of course1 (After terminal foundations)
```

It tells you which lesson is next, how long it usually takes, and when to meet your mentor. On GitHub it's in the run's **Summary** too.
If a lesson fails and an earlier lesson it builds on isn't done yet, the hint starts with **tip: do 0c first**.

## One more warning you might see

On your PC, the grader also warns about files that exist but that you never committed.
GitHub only sees what you commit and push, so commit them (GitHub Desktop lists them on the left).

---

← [Your editor](EDITOR.md) · Next: **[When you're stuck →](WHEN-YOU-ARE-STUCK.md)**
