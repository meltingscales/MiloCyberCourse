# 0g: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [course0](../README.md) › **0g: the assessment**

**Time:** 30–50 min · **Before you start:** [0f: reading error messages](../0f_reading_errors/README.md), and ideally a day or more after it

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 0f: which four kinds of problem are behind most error messages?
   <details><summary>Answer</summary>Setup, folder, typo and permission.</details>
2. From 0d: how do you check a process name that looks odd?
   <details><summary>Answer</summary>Compare it letter by letter with the real name: a zero for an o, or two letters swapped.</details>
3. From 0b: which part of a file name says what kind of file it is?
   <details><summary>Answer</summary>Only what comes after the last dot.</details>

## Why it matters
Reading something and still knowing it a few days later are two different things. This shows you which of the two it is, while going back is still easy.

## You will be able to
- use everything from this course on new questions
- know which lessons to look at again

## How it works

There are 17 questions about everything from 0a to 0f, and one case: a colleague's PC that's acting strange, with 9 questions. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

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
2. **The case:** read [`pc-a.txt`](pc-a.txt), then answer [`case_a.txt`](case_a.txt). (For a retake: [`pc-b.txt`](pc-b.txt) and [`case_b.txt`](case_b.txt).)

Save, then check from the main course folder: `py check.py 0g`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the grader names a lesson | that part isn't right yet | reread that lesson's "The idea", then try again |
| the B files still say `FILLMEIN` | nothing is wrong | they're only for a retake |
| an answer that you're sure of is wrong | maybe it has more words than the question asks for | write only the name, the number or the letter |

## Explain it back
What would you say to the colleague in the case, in three sentences and without technical words?

<details><summary>One good answer</summary>Good that you called, and good that you clicked No. The file wasn't a document but a program, and it's still running, so please don't type any passwords and leave the PC as it is. IT will look at it now, and you didn't do anything stupid: it was made to look real.</details>

## Stop point
🎉 **That's course0.** Tell your mentor, and show what the grader said. Next is **[course1: the terminal](../../course1-terminal/README.md)**.

## Optional challenge
Which question did you have to think about the longest? Explain that lesson to somebody else today. (Not graded.)

---
← [0f: reading error messages](../0f_reading_errors/README.md) · Next course: **[course1: the terminal →](../../course1-terminal/README.md)**
