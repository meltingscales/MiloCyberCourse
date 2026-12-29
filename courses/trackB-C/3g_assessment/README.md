# B3g: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [trackB](../README.md) › **B3g: the assessment**

**Time:** 75–120 min, in one or two sessions · **Before you start:** all the lessons from [B1a](../1a_from_python/README.md) to [B3f](../3f_structs/README.md), and ideally a day or more after the last one

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From B3f: when do you write <code>p-&gt;size</code>, and when <code>p.size</code>?
   <details><summary>Answer</summary>The arrow when p is an address, the dot when p is the struct itself.</details>
2. From B3e: what do a buffer overflow and a command injection have in common?
   <details><summary>Answer</summary>The program trusts the input, and doesn't check it first.</details>
3. From B3b: what are the four steps for memory from the heap?
   <details><summary>Answer</summary>Ask for it, check for NULL, use it, give it back.</details>

## Why it matters
Writing code that works is one half. Seeing what's wrong in code that *seems* to work is the other half, and that's what security people get paid for. Here you do both.

## You will be able to
- write a C program from a description
- find memory bugs in a program that seems to work
- know which lessons to look at again

## How it works

There are three parts: one program to write, one program to repair, and 18 questions about everything from B1a to B3f, plus one from an earlier course. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

**The rules**
* Try it without the lessons first. Looking something up is fine afterwards; that's what people do at work.
* Use `-Wall` and `-fsanitize=address` all the time. The grader does too.

**Two versions.** Do the files that start with **`a`** and `quiz_a.txt`. If something doesn't work out, reread the lessons the grader names, and take the **`b`** version of that part, a day later if you can: another task, same ideas.
Each part counts as passed when either version is right, so you never have to do both.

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
| **1. Write it** | [`a1_hosts.c`](a1_hosts.c): computers and their open ports | [`b1_users.c`](b1_users.c): users and their failed logins |
| **2. Repair it** (three bugs) | [`a2_fix_labels.c`](a2_fix_labels.c): labels for devices | [`b2_fix_initials.c`](b2_fix_initials.c): names and initials |
| **3. The questions** | [`quiz_a.txt`](quiz_a.txt) | [`quiz_b.txt`](quiz_b.txt) |

The full task of each program is at the top of its file, with the command that compiles it. Do this in Ubuntu, in `~/course/courses/trackB-C/3g_assessment`. Then `cd ~/course`, and `python check.py B3g`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "I only find two of the three bugs" | your tests are too friendly | try a long word, many words and one word. Then read each `[ ]`, each copy and each `malloc` |
| `AddressSanitizer` and a lot of text | it found something | read the first line, and the first line with the name of your file: it has the line number |
| it doesn't compile at first | that's normal in part 1: the pieces are missing | write the struct first, then one function after the other |
| the grader names lessons | that part isn't right yet | reread their "The idea", then try again |
| the `b` files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A program passes all its tests. Why can it still have a memory bug?

<details><summary>One good answer</summary>C doesn't check addresses. A wrong write can land in memory that nobody needs at that moment, and then everything looks right. With another input, or on another computer, it hits something important. So you test the edges, and use a tool that watches every address.</details>

## Stop point
🎉 **That's the whole C track.** Show your mentor one of your two attacks from B3e, and the line that stops it.

## Optional challenge
Take the program from part 2, and write down for each bug what an attacker could do with it. (Not graded.)

---
← [B3f: structs](../3f_structs/README.md) · Back to **[trackB](../README.md)**
