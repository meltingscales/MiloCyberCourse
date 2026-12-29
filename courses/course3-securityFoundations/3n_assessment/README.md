# 3n: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3n: the assessment**

**Time:** 45–75 min · **Before you start:** [3m: a security review](../3m_security_review/README.md), and ideally a day or more after it

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3m: in which order do you do a security review?
   <details><summary>Answer</summary>What matters, the weak spots, the risks with a score, the controls, and then a short text for the owner.</details>
2. From 3f: which three things look alike, and what is each one for?
   <details><summary>Answer</summary>Encoding: another form, no secret. Hashing: checking that it's the same. Encryption: keeping it secret, with a key.</details>
3. From 3c: what is an attack surface?
   <details><summary>Answer</summary>All the places where somebody could try to get in.</details>

## Why it matters
Bringing it all back, a while later and without looking, is what makes it stay. The result tells you which lessons to visit again.

## You will be able to
- use everything from this course on new questions
- know which lessons to look at again

## How it works

There are 19 questions about everything from 3a to 3l (plus two from course0 and course2), and one short case. (3o was added later, so there are no questions about it.) There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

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
2. **The case:** read [`story-a.txt`](story-a.txt), then answer [`case_a.txt`](case_a.txt). (For a retake: [`story-b.txt`](story-b.txt) and [`case_b.txt`](case_b.txt).)

Save, then check: `py check.py 3n`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the grader names a lesson | that part isn't right yet | reread that lesson's "The idea", then try again |
| the B files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

## Explain it back
Which idea from this course has already changed something you do?

<details><summary>One good answer</summary>There's no single right answer. Good ones: a password manager and MFA (3g), checking a message another way (3h), a backup that isn't connected (3i).</details>

## Stop point
🎉 **That's course3.** You now speak the language of security. Time for a **mentor checkpoint**: show your one-page review from 3m, and talk about what was hard.

## Optional challenge
Make three questions of your own, and ask your mentor to answer them. (Not graded.)

---
← [3m: project: a security review](../3m_security_review/README.md) · Back to **[course3](../README.md)**
