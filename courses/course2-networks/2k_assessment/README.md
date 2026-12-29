# 2k: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [course2](../README.md) › **2k: the assessment**

**Time:** 45–75 min · **Before you start:** [2j: network diagnosis](../2j_diagnosis/README.md), and ideally a day or more after it

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2j: what's the first thing you check when "nothing works"?
   <details><summary>Answer</summary>Your own address, with <code>ipconfig</code>. Go from near to far.</details>
2. From 2g: does a lock in the address bar mean that a site can be trusted?
   <details><summary>Answer</summary>No. It means that the connection is encrypted and goes to the name in the address bar.</details>
3. From 2d: how do you read a domain name?
   <details><summary>Answer</summary>From the right: the registered name is just before the first single <code>/</code>.</details>

## Why it matters
Bringing it all back, a while later and without looking, is what makes it stay. The result tells you which lessons to visit again.

## You will be able to
- use everything from this course on new questions
- know which lessons to look at again

## How it works

There are 18 questions about everything from 2a to 2j (plus two from course0 and course1), and one network problem to solve. (2l and 2m were added later, so there are no questions about them.) There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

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
2. **The case:** read [`output-a.txt`](output-a.txt), then answer [`case_a.txt`](case_a.txt). (For a retake: [`output-b.txt`](output-b.txt) and [`case_b.txt`](case_b.txt).)

Save, then check: `py check.py 2k`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the grader names a lesson | that part isn't right yet | reread that lesson's "The idea", then try again |
| the B files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

## Explain it back
Which two ideas from this course would you explain to a family member, and how?

<details><summary>One good answer</summary>There's no single right answer. Good picks: reading a link from the right (2d), and what the lock does and doesn't say (2g).</details>

## Stop point
🎉 **That's course2.** Time for a **mentor checkpoint**: show your diagnosis report from 2j, and tell the story of 2i without looking. Then talk about what was hard.

## Optional challenge
Make three questions of your own, and ask your mentor to answer them. (Not graded.)

---
← [2j: project: network diagnosis](../2j_diagnosis/README.md) · Back to **[course2](../README.md)**
