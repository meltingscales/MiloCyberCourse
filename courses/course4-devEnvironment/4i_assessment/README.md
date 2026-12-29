# 4i: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [course4](../README.md) › **4i: the assessment**

**Time:** 60–90 min, in one or two sessions · **Before you start:** all the lessons from [4a](../4a_source_code/README.md) to [4h](../4h_debugger/README.md), and ideally a day or more after the last one

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 4h: a program is paused in the debugger, and a line is marked. Is that line done already?
   <details><summary>Answer</summary>No. It's the next one.</details>
2. From 4f: the setup check shows two problems. Which one do you repair first?
   <details><summary>Answer</summary>The top one. The lower ones can depend on it.</details>
3. From 1c: what does <code>..</code> mean in a path?
   <details><summary>Answer</summary>The folder above: one level up.</details>

## Why it matters
Bringing it all back, a while later and without looking, is what makes it stay. After this you write your own programs in course5, and then you'll use all of it every day.

## You will be able to
- repair a program with the help of its error messages
- find a wrong calculation that has no error message
- know which lessons to look at again

## How it works

There are three parts: a program that stops with errors, a program with a wrong result, and 18 questions about everything from 4a to 4h, plus one from an earlier course. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

* Try it without the lessons first. Looking something up is fine afterwards; that's what people do at work.
* There are **two versions**. Do the files that start with **`a`**, and `quiz_a.txt`. If a part doesn't work out, reread the lessons the grader names, and do the **`b`** version of that part, a day later if you can.
* Each part counts as passed when either version is right, so you never have to do both.

```mermaid
flowchart LR
    A["version A"] --> Q{"right?"}
    Q -->|"yes"| D["part passed"]
    Q -->|"no"| R["reread the lessons<br>the grader names"] --> V["fix A, or do<br>version B"] --> Q
```

In words: do version A. If a part isn't right, reread the lessons that the grader names, then fix it or do version B of that part.

## Your turn

| | Version A | Version B (for a retake) |
|---|---|---|
| **1. Three mistakes.** Run it, read the error, repair it, run it again | [`a1_fix_desk.py`](a1_fix_desk.py) | [`b1_fix_stock.py`](b1_fix_stock.py) |
| **2. The wrong total.** Find the one wrong line with the debugger | [`a2_fix_trip.py`](a2_fix_trip.py) | [`b2_fix_party.py`](b2_fix_party.py) |
| **3. The questions** | [`quiz_a.txt`](quiz_a.txt) | [`quiz_b.txt`](quiz_b.txt) |

At the top of each program stands what it should print, or how it should be on paper. Run the programs from this lesson's folder: `cd courses\course4-devEnvironment\4i_assessment`. Then go back to the main course folder, and check: `py check.py 4i`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "I repaired it, and now there's another error!" | that's progress: there are three | read the new one from the bottom (4g) |
| `FileNotFoundError` in version B | a wrong name, or the wrong folder | compare the name with the explorer, then check the terminal's folder (4d) |
| the total is right, and the grader still says no | you changed a number so that it fits | put the numbers back, and repair the calculation (4h) |
| the grader names a lesson | that part isn't right yet | reread its "The idea", then try again |
| the `b` files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

If you've been at this for more than 3 hours, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A colleague writes: "The program doesn't work." Which three questions do you ask first?

<details><summary>One good answer</summary>What does the last line of the error say? In which folder is your terminal? And which Python runs it: did you use the terminal, or the Run button? (There are other good ones. "What did you change?" is one.)</details>

## Stop point
🎉 **That's course4.** You have a workshop now, and you know your tools. Show your mentor how you find the wrong line in a program with the debugger.

## Optional challenge
Take one of the repaired programs, build in a mistake of your own, and give it to your mentor. (Not graded.)

---
← [4h: the debugger](../4h_debugger/README.md) · Back to **[course4](../README.md)**
