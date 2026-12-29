# A2i: A loop, and a multiplication

[README](../../../README.md) › [Courses](../../README.md) › [trackA](../README.md) › **A2i: a loop, and a multiplication**

**Time:** 35–60 min · **Before you start:** [A2g: your first LC-3 program](../2g_add/README.md)

**Ready?** Can you run a program with `--trace`, and find R0 in each line? If not, do the demo in [A2g](../2g_add/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From A2g: which numbers can stand after # in an ADD?
   <details><summary>Answer</summary>-16 to 15, because there are only 5 bits for them.</details>
2. From A2f: a number in two's complement starts with 1. What do you know?
   <details><summary>Answer</summary>It's negative.</details>
3. From 0d: how can you see which programs are running right now?
   <details><summary>Answer</summary>In Task Manager.</details>

## Why it matters
Every loop in every language ends up as this: count, compare, jump back. And the most common mistake is the same everywhere too: one round too many, or one too few.

## You will be able to
- jump to another line, or not, depending on a result
- write a loop with a counter
- test the special cases, like 0

## New words
- **[condition codes](../../course0-computerFoundations/GLOSSARY.md#condition-codes)**: three bits, N, Z and P, that say if the last result was negative, zero or positive.

## The idea

**1. The CPU remembers what the last result was like.** Each time an instruction like ADD, AND, NOT or LD writes a register, it sets one of three bits, the **condition codes**: **N** (negative), **Z** (zero) or **P** (positive). Exactly one of them is on.

**2. `BR` jumps, if you want.** "BR" is short for *branch*. The letters behind it say when:

| Instruction | It jumps when the last result was |
|---|---|
| `BRn` | negative |
| `BRz` | zero |
| `BRp` | positive |
| `BRnz` / `BRzp` / `BRnp` | one of the two |
| `BR` | always |

Where to? To a **label**: a name at the start of a line, like `LOOP`. If it doesn't jump, the program goes on with the next line.

**3. A loop with a counter.** This program starts with 1, and doubles it R2 times:

```text
        AND R0, R0, #0      ; R0 = 0
        ADD R0, R0, #1      ; R0 = 1
LOOP    ADD R0, R0, R0      ; double it
        ADD R2, R2, #-1     ; one round less to do
        BRp LOOP            ; still more than 0? Then once more
        HALT
```

`AND` with 0 always gives 0 (look at the AND column in A2a). That's how you clear a register: nobody promises that it's 0 at the start.

```mermaid
flowchart TD
    A["R0 = 1"] --> L["LOOP: double R0"] --> D["R2 = R2 - 1"] --> Q{"is R2 still<br>positive?"}
    Q -->|"yes: BRp jumps"| L
    Q -->|"no"| H["HALT"]
```

In words: do the work, count down, and look at the counter. As long as it's positive, jump back.

**4. Test the edges.** What if R2 is 0 from the start? The work is done *before* the first look at the counter, so it's done once, and that's wrong. Good testers always try 0, 1, and the biggest value. So do attackers.

## Demo

**Where:** the main course folder. **Goal:** see the loop in [`demo.asm`](demo.asm) work, and see it fail.

```powershell
py grader/lc3.py run courses/trackA-architecture/2i_multiply/demo.asm --set R2=5
py grader/lc3.py run courses/trackA-architecture/2i_multiply/demo.asm --set R2=5 --trace
py grader/lc3.py run courses/trackA-architecture/2i_multiply/demo.asm --set R2=0
```

**You should see** 32 for the first one: 1, doubled five times. In the trace, watch R0 grow, R2 shrink, and `CC` change to Z at the end. The last one gives 2, but 1, doubled zero times, is 1. That's the edge from part 4.

## More examples

Three small programs with a jump, and one question. If the demo was clear, you can go on.

**1. A jump without a loop.** `BR` can also skip a line, like an `if`. This one makes sure that R2 is never negative:

```asm
        ADD R2, R2, #0      ; changes nothing, but sets N, Z or P
        BRzp FINE           ; zero or positive: skip the next line
        AND R2, R2, #0
FINE    HALT
```

With R2 = -7 you get 0, and with R2 = 7 it stays 7. The first line looks useless. But the condition codes belong to the last register that was *written*, and at the start of a program nobody has written R2 yet.

**2. Two lines swapped.** This is the loop of part 3, but the counter is changed first:

```asm
LOOP    ADD R2, R2, #-1
        ADD R0, R0, R0
        BRp LOOP
```

Now `BRp` looks at R0, not at the counter. With R0 = 1 and R2 = 3 it doesn't stop after 3 rounds, but after 15. Then R0 has become too big for 16 bits, and looks negative: -32768. (That's A2e's overflow.) R2 is -12 by then.

**3. How often does it fit?** There are R1 files, and 6 of them fit on one page of the report. How many pages will be full? Take away 6 until it's negative, and count:

```asm
        AND R0, R0, #0
LOOP    ADD R1, R1, #-6
        BRn DONE            ; there weren't 6 left
        ADD R0, R0, #1
        BR LOOP
DONE    HALT
```

With R1 = 20, it goes 14, 8, 2, -4. R0 is 3. That's a division, without an instruction for it. Try the edges: with R1 = 5 you get 0, and with R1 = 6 you get 1.

**4. Now you.** This loop should run until R2 is 0. With R2 = 6, it works. What happens with R2 = 5?

```asm
LOOP    ADD R2, R2, #-2
        BRnp LOOP
        HALT
```

<details><summary>Answer</summary>

It never stops. R2 goes 3, 1, -1, -3 and so on, and jumps over the 0. <code>BRnp</code> says "as long as it isn't exactly 0". With <code>BRp</code>, it stops at -1. When you test a counter, "is it still positive?" is safer than "is it exactly 0?".

</details>

## Your turn

Finish [`multiply.asm`](multiply.asm): R0 = R1 × R2. Multiplying is adding again and again: 6 × 7 is 6 + 6 + 6 + 6 + 6 + 6 + 6. Think about the edge first: what has to happen when R2 is 0?

```powershell
py grader/lc3.py run courses/trackA-architecture/2i_multiply/multiply.asm --set R1=6 --set R2=7
py grader/lc3.py run courses/trackA-architecture/2i_multiply/multiply.asm --set R1=9 --set R2=0
```

Then check: `py check.py A2i`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| 9 × 0 gives 9 | the loop runs once before it looks at the counter | look at R2 before the loop, and jump over it |
| the program runs until the simulator stops it | the counter never gets to 0, or `BRp` looks at another register | the instruction directly before `BRp` has to be the one that changes the counter |
| the result is too big by a strange number | R0 wasn't 0 at the start | clear it with `AND` |
| `BRz` jumps at the wrong time | another instruction came in between | the condition codes belong to the *last* register that was written |

If you've been at this for more than 120 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py A2i`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A loop does its work and then counts down. Why is 0 a dangerous start value?

<details><summary>One good answer</summary>The work is done before anybody looks at the counter, so it happens once although it shouldn't happen at all. Then the counter is -1. Depending on the check, the loop stops one round too late, or doesn't stop at all.</details>

## Stop point
✅ Good place to stop, or carry on with [A2j: Hello, LC-3!](../2j_hello/README.md).

## Optional challenge
6 × 100 and 100 × 6 give the same. Which one is faster in your program, and how could it choose? (Not graded.)

---
← [A2h: subtracting without SUB](../2h_subtract/README.md) · Next: **[A2j: Hello, LC-3! →](../2j_hello/README.md)**
