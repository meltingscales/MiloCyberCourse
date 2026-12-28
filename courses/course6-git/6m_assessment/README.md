# 6m: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [course6](../README.md) › **6m: the assessment**

**Time:** 60–100 min · **Before you start:** [6l: project: who changed the payment page?](../6l_project/README.md), and ideally a day or more after it

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 6l: does the name in a commit prove who made it?
   <details><summary>Answer</summary>No. Anybody can set any name in Git's settings.</details>
2. From 6j: is a secret safe after you delete the file?
   <details><summary>Answer</summary>No. It's still in the history: change it.</details>
3. From 6b: what are the three places?
   <details><summary>Answer</summary>Your folder, the staging area and the history.</details>

## Why it matters
From now on, Git is a tool, and not a subject: every later course expects that you can commit, branch and push without looking it up.

## You will be able to
- use everything from this course on new questions
- know which lessons to look at again

## How it works

There are 18 questions about everything from 6a to 6l (and one or two older ones), and a repository with three problems. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

* Try it without the lessons first. Looking something up is fine afterwards.
* There are **two versions**. Do version A: `quiz_a.txt` and `case_a.txt`. If a part doesn't work out, reread the lessons the grader names, and do version B of that part, a day later if you can.
* Each part counts as passed when either version is right, so you never have to do both.

```mermaid
flowchart LR
    A["version A"] --> Q{"right?"}
    Q -->|"yes"| D["part passed"]
    Q -->|"no"| R["reread the lessons<br>the grader names"] --> V["fix A, or do<br>version B"] --> Q
```

In words: do version A. If a part isn't right, reread the lessons that the grader names, then fix it or do version B of that part.

## Your turn

1. **The questions:** [`quiz_a.txt`](quiz_a.txt). (For a retake: [`quiz_b.txt`](quiz_b.txt).)
2. **The case.** From the main course folder: `cd courses\course6-git`, `py git_lab.py start 6m-a`, and go there with the `cd` line that you see. First answer c1 to c4 in [`case_a.txt`](case_a.txt). Then repair three things:
   * There's a branch that was never merged into main. Merge it. **Both** changes are right: the one on main and the one on the branch.
   * Somebody removed a rule from `rules.txt`. Bring it back with Git, so everybody can see what happened.
   * There's a file in the folder that Git doesn't follow yet. It has to stay on the disk, and never go into a commit. Make sure of that.

   Check with `py ..\check.py`, and write the code in `case_a.txt`. (For a retake: `start 6m-b` and [`case_b.txt`](case_b.txt).)

Save, then check from the main course folder: `py check.py 6m`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the grader names a lesson | that part isn't right yet | reread that lesson's "The idea", then try again |
| the B files still say `FILLMEIN` | nothing is wrong | they're only for a retake |
| you made a mess of the repository | that happens to everybody | `py git_lab.py again 6m-a` |

## Explain it back
Which command from this course would have saved you the most trouble in the past, and when?

<details><summary>One good answer</summary>There's no single right answer. Good ones: <code>git restore</code> after a bad evening with a document, or <code>git log</code> when nobody knew who changed something.</details>

## Stop point
🎉 **That's course6.** Time for a **mentor checkpoint**: show your report from 6l and its history, and solve a conflict on your mentor's screen while you say out loud what you do.

## Optional challenge
Explain the three places (6b) to somebody, with a parcel or a suitcase in place of a computer. (Not graded.)

---
← [6l: project: who changed the payment page?](../6l_project/README.md) · Back to **[course6](../README.md)**
