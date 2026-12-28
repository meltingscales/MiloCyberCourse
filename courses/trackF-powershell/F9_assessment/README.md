# F9: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [trackF](../README.md) › **F9: the assessment**

**Time:** 60–120 min, in one or two sessions · **Before you start:** [F8: convert a folder of Word files](../F8_convert_all/README.md), and ideally a day or more after it

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From F8: what is a function?
   <details><summary>Answer</summary>A piece of a script with a name. You write it once, and call it as often as you like.</details>
2. From F6: what is in `$Matches[1]` after a successful `-match`?
   <details><summary>Answer</summary>The part of the text that fits the first pair of brackets in the pattern.</details>
3. From F4: why do you write `[int]` in front of a value from a CSV?
   <details><summary>Answer</summary>Everything in a CSV is text. Without it, "9" is bigger than "100".</details>

## Why it matters
In the lessons, half of each script was already there. At work, you get one sentence from a colleague and an empty file. This page is that step.

## You will be able to
- write a whole script yourself, from a description
- know which lessons to look at again

## How it works

There are 3 scripts and 18 questions, about everything from F1 to F8, plus a few from course0 and course1. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

**The rules**
* Try it without the lessons first. Looking something up is fine afterwards; that's what people do at work.
* The task is at the top of each script. It says *what* should come out, and not *how*. Choosing the commands is the test.

**Start small.** Nobody writes a script from top to bottom in one go:

```mermaid
flowchart LR
    A["one command<br>in the terminal"] --> B{"does it show<br>what I need?"}
    B -->|"no"| A
    B -->|"yes"| C["put it in<br>the script"] --> D["run the script"] --> E{"done?"}
    E -->|"no, next step"| A
    E -->|"yes"| F["compare the output<br>with the task,<br>sign by sign"]
```

In words: try one command in the terminal until it shows what you need, then put it in the script and run it. Then the next step. At the end, compare what it prints with the task, sign by sign.

**Two versions.** Do the files that start with **`a`** and `quiz_a.txt`. If something doesn't work out, reread the lessons the grader names, and take the **`b`** version of that part, a day later if you can: another task, same ideas.
Each part counts as passed when either version is right, so you never have to do both.

## Your turn

```powershell
cd courses\trackF-powershell\F9_assessment
```

Open each script in VS Code, read the task, and write your script in place of `FILLMEIN`.

| | Version A | Its practice files | Version B (for a retake) | Its practice files |
|---|---|---|---|---|
| 1 | [`a1_sort_camera.ps1`](a1_sort_camera.ps1) | `sample-camera` | [`b1_clean_shared.ps1`](b1_clean_shared.ps1) | `sample-shared` |
| 2 | [`a2_overdue.ps1`](a2_overdue.ps1) | [`loans.csv`](loans.csv) | [`b2_unused.ps1`](b2_unused.ps1) | [`accounts.csv`](accounts.csv) |
| 3 | [`a3_vpn.ps1`](a3_vpn.ps1) | [`vpn.log`](vpn.log) | [`b3_doors.ps1`](b3_doors.ps1) | [`doors.log`](doors.log) |

Script 1 moves files, so work on a copy, as in F3:

```powershell
Copy-Item sample-camera camera -Recurse
.\a1_sort_camera.ps1
```

To start again: `Remove-Item camera -Recurse`, then copy again. (For version B, it's `sample-shared` and `shared`.)

Then answer the questions in [`quiz_a.txt`](quiz_a.txt). (For a retake: [`quiz_b.txt`](quiz_b.txt).) Save everything, go back with `cd ..\..\..`, and check: `py check.py F9`.

The grader also runs your scripts with *other* files, so typing in the results that you see won't work.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| you don't know where to start | that's normal with an empty file | which lesson had the same kind of job? Type its first command in the terminal, and look |
| `expected ... but got ...`, and they look the same | a space, a capital or a colon is different | compare with the task, sign by sign |
| the second run of script 1 prints less | the files were moved already | remove the copy, and copy again |
| a number is missing when only one row fits | one row isn't a list | `@( )` around it (F5) |
| the grader names a lesson | that part isn't right yet | reread that lesson's "The idea", then try again |
| the `b` files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

## Explain it back
A colleague copies 200 rows from one spreadsheet to another every Monday. How do you explain what a script would do for them?

<details><summary>One good answer</summary>You describe the steps once: open this file, keep the rows that fit, save them there. Every Monday, one command does it in a second, the same way each time. And if a rule changes, you change one line.</details>

## Stop point
🎉 **That's the whole PowerShell track.** Show your mentor one script that you're proud of, and explain it line by line.

## Optional challenge
Which job do *you* do again and again on your PC? Write a script for it. Try it on a copy first. (Not graded.)

---
← [F8: convert a folder of Word files](../F8_convert_all/README.md) · Back to **[trackF](../README.md)**
