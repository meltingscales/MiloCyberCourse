# A2m: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [trackA](../README.md) › **A2m: the assessment**

**Time:** 60–120 min, in one or two sessions · **Before you start:** all the lessons from [A2a](../2a_gates/README.md) to [A2l](../2l_shout/README.md), and ideally a day or more after the last one

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From A2l: how do you check that a number lies between 48 and 57?
   <details><summary>Answer</summary>With two comparisons: it isn't below 48, and it isn't above 57.</details>
2. From A2i: which value do you always test when a loop has a counter?
   <details><summary>Answer</summary>0 (and 1, and the biggest one).</details>
3. From A2e: what is an overflow?
   <details><summary>Answer</summary>The result needs more bits than there are, so the highest one is lost.</details>

## Why it matters
In the lessons, the page told you which gate or which instruction comes next. Here you only get the task.

## You will be able to
- build a circuit from a description, and write a program from a description
- know which lessons to look at again

## How it works

There are three parts: one circuit, one LC-3 program, and 18 questions about everything from A2a to A2l, plus one from an earlier course. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

**The rules**
* Try it without the lessons first. Looking something up is fine afterwards; that's what people do at work.
* Start on paper: the truth table for the circuit, and a flowchart for the program.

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
| **1. The circuit** (any gates, no Multiplexer) | [`a1_select.circ`](a1_select.circ): a switch. When `S` is 0, `OUT` is the same as `A`. When `S` is 1, `OUT` is the same as `B`. | [`b1_alarm.circ`](b1_alarm.circ): an alarm. When `ARMED` is 1, `ALARM` is the same as `DOOR`. When `ARMED` is 0, `ALARM` is the same as `PANIC`. |
| **2. The program** | [`a2_sum_positive.asm`](a2_sum_positive.asm): add up only the positive numbers of an array. | [`b2_count_negative.asm`](b2_count_negative.asm): count the negative numbers of an array. |
| **3. The questions** | [`quiz_a.txt`](quiz_a.txt) | [`quiz_b.txt`](quiz_b.txt) |

The full task of each program is at the top of its file. Save everything, then check from the main course folder: `py check.py A2m`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| you don't know where to start with the circuit | that's normal with three inputs | write all 8 rows, mark the ones where the output is 1, and say in words what they have in common |
| the program is right for three numbers, but not for one | the counter is off by one | go through it by hand with an array of one number |
| the grader names lessons | that part isn't right yet | reread their "The idea", then try again |
| the `b` files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How can a machine that only has gates run a program?

<details><summary>One good answer</summary>Gates can add, compare and choose. An instruction is a number, and its bits decide what the gates do and with which registers. The CPU takes one instruction after the other from memory, and does what its bits say.</details>

## Stop point
🎉 **That's the whole architecture track.** Show your mentor your 4-bit adder and your SHOUT program, and explain one of them from start to end.

## Optional challenge
Build a circuit with two bits of input, `S1` and `S0`, that gives A AND B, A OR B, A XOR B or NOT A. That's the heart of a CPU: the ALU. (Not graded.)

---
← [A2l: SHOUT: reading the keyboard](../2l_shout/README.md) · Back to **[trackA](../README.md)**
