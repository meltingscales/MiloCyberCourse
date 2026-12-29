# E11: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E11: the assessment**

**Time:** 60–100 min · **Before you start:** [E10: blocks and patterns](../E10_blocks_and_patterns/README.md), and ideally a day or more after it. Paper, a pencil and a spreadsheet

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E10: what goes wrong when every block is encrypted by itself?
   <details><summary>Answer</summary>Equal blocks give equal results, so the pattern stays visible.</details>
2. From E5: what are the steps to make an RSA key pair?
   <details><summary>Answer</summary>Two primes, n = p × q, phi = (p − 1) × (q − 1), an e that shares no divisor with phi, and a d so that e × d = 1 on the clock of phi.</details>
3. From E1: how do you keep the numbers small when you calculate a power?
   <details><summary>Answer</summary>Take the remainder after every step.</details>

## Why it matters
Bringing it all back, a while later and without looking, is what makes it stay. The result tells you which lessons to visit again.

## You will be able to
- do every calculation of this track on new numbers
- know which lessons to look at again

## How it works

There are 15 calculations, and 15 questions about the ideas. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

* Paper, a calculator and a spreadsheet are fine. The tables for simplified DES are in [`tables.txt`](tables.txt), because nobody learns those by heart.
* Try it without the workbench first. Use it afterwards, to find the step that went wrong.
* There are **two versions**. Do version A: `calc_a.txt` and `quiz_a.txt`. If a part doesn't work out, reread the lessons the grader names, and do version B of that part, a day later if you can. It has other numbers and other questions.
* Each part counts as passed when either version is right, so you never have to do both.

```mermaid
flowchart LR
    A["version A"] --> Q{"right?"}
    Q -->|"yes"| D["part passed"]
    Q -->|"no"| R["reread the lessons<br>the grader names"] --> V["fix A, or do<br>version B"] --> Q
```

In words: do version A. If a part isn't right, reread the lessons that the grader names, then fix it or do version B of that part.

## Your turn

1. **The calculations:** [`calc_a.txt`](calc_a.txt). (For a retake: [`calc_b.txt`](calc_b.txt).)
2. **The questions:** [`quiz_a.txt`](quiz_a.txt). (For a retake: [`quiz_b.txt`](quiz_b.txt).)

Save, then check: `py check.py E11`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the grader names a lesson | that part isn't right yet | reread that lesson's "The idea", then try again |
| one wrong step makes the next ones wrong | c5 to c8 and c11 to c15 are built on each other | fix the first wrong one first |
| the B files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

## Explain it back
Which of these ideas surprised you most, and why?

<details><summary>One good answer</summary>There's no single right answer. Good ones: making a secret in public (E4), a key you can give to everybody (E5), or a good cipher that still shows a picture (E10).</details>

## Stop point
🎉 **That's the by-hand part of trackE.** You've done with a pencil what your browser does thousands of times a day. Tell your mentor which step took the longest. The second part of this track does it in Python, and breaks real AES (used badly). It starts with [E12](../E12_bytes/README.md), after course5.

## Optional challenge
Explain RSA to someone who has never heard of it, with p = 3 and q = 11, in five minutes. (Not graded.)

---
← [E10: blocks and patterns](../E10_blocks_and_patterns/README.md) · Back to **[trackE](../README.md)**, or after course5: **[E12: bytes, hex and Base64 in Python →](../E12_bytes/README.md)**
