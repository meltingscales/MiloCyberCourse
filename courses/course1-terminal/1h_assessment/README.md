# 1h: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [course1](../README.md) › **1h: the assessment**

**Time:** 40–60 min · **Before you start:** [1g: different shells](../1g_shells/README.md), and ideally a day or more after it

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 1g: how do you see which shell you're in?
   <details><summary>Answer</summary>By the prompt: <code>PS</code> is PowerShell, <code>MINGW64</code> is Git Bash, only a <code>&gt;</code> is Command Prompt.</details>
2. From 1c: what's the difference between an absolute and a relative path?
   <details><summary>Answer</summary>An absolute path starts at the drive and works from anywhere. A relative path starts in the current folder.</details>
3. From 0e: what's least privilege?
   <details><summary>Answer</summary>Give every person and program only the access it needs, and no more.</details>

## Why it matters
From here on, every course uses the terminal without explaining it again. If you can do this one, that will feel easy.

## You will be able to
- use everything from this course on new questions
- know which lessons to look at again

## How it works

There are 17 questions about everything from 1a to 1g (three of them are from course0), and one case with 7 questions that you solve with the terminal. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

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
2. **The case:** somewhere in the folder `office-a` is a code word. Go there from the main course folder:
   ```powershell
   cd courses\course1-terminal\1h_assessment\office-a
   ```
   Start with `cat read-me-first.txt`, and use only the terminal. Then answer [`case_a.txt`](case_a.txt). (For a retake: the folder `office-b` and [`case_b.txt`](case_b.txt).)

Save, then check from the main course folder: `py check.py 1h`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the grader names a lesson | that part isn't right yet | reread that lesson's "The idea", then try again |
| the B files still say `FILLMEIN` | nothing is wrong | they're only for a retake |
| the program can't find its file | your terminal is in another folder than the program needs | run `pwd`, then go to the folder that the note names (1e) |
| you moved or deleted something in the office | the case may not work any more | GitHub Desktop → right-click the changed files → **Discard changes** |

## Explain it back
In the case, the program and the file it needs are in different folders. How do you get them to work together?

<details><summary>One good answer</summary>Put the terminal in the folder with the <em>file</em>, because that's where the program looks. Then start the program with its relative path: <code>py ..\folder\program.py</code>.</details>

## Stop point
🎉 **That's course1.** Time for a **mentor checkpoint**: go over course0 and course1 together. Solve the other office on your mentor's screen, and say out loud what you type and why.

## Optional challenge
Hide a word for your mentor: make an office of your own with `mkdir` and `echo`, with two wrong notes and one right one. (Not graded.)

---
← [1g: different shells](../1g_shells/README.md) · Next course: **[course2: networks →](../../course2-networks/README.md)**
