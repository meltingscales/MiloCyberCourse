# A2k: The largest number in an array

[README](../../../README.md) › [Courses](../../README.md) › [trackA](../README.md) › **A2k: the largest number in an array**

**Time:** 45–75 min · **Before you start:** [A2h: subtracting](../2h_subtract/README.md) and [A2i: a loop](../2i_multiply/README.md)

**Ready?** Can you write a loop that runs R2 times? If not, do [A2i](../2i_multiply/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From A2h: how do you calculate R1 - R2 without a SUB instruction?
   <details><summary>Answer</summary>Turn R2 around with NOT, add 1, and add that to R1.</details>
2. From A2g: which register in an ADD gets the result?
   <details><summary>Answer</summary>The first one.</details>
3. From 3c: what is an attack surface?
   <details><summary>Answer</summary>All the places where an attacker could try to get in.</details>

## Why it matters
Lists, tables, pictures and network packets are all the same in memory: numbers next to each other, an address where they start, and a length. If the length is wrong, the program reads or writes something that isn't its own.

## You will be able to
- go through an array with an address in a register
- compare two numbers
- find the biggest one

## New words
- **[array](../../course0-computerFoundations/GLOSSARY.md#array)**: values next to each other in memory.
- **[pointer](../../course0-computerFoundations/GLOSSARY.md#pointer)**: a value that is the address of something else.

## The idea

**1. An array** is a row of numbers, next to each other in memory. To know it, you need two things: the address of the first number, and how many there are.

![Four numbers at x4000 to x4003. R1 is x4001 and points at the second one, -4](array.svg)

In words: R1 doesn't hold a number of the array, it holds an *address*. Such a value is called a **pointer**. The numbers are neighbours, so pointer + 1 is the next one.

**2. `LDR` follows the pointer.** `LDR R3, R1, #0` means: take the address in R1, add 0, go there, and put what you find into R3. With `#1` at the end it reads the neighbour. `LD` from A2j needs a label; `LDR` works with an address that changes while the program runs.

**3. Comparing is subtracting.** Is A bigger than B? Calculate A - B (A2h), and look at the condition codes (A2i):

| A - B is | Then |
|---|---|
| positive | A is bigger |
| zero | they're the same |
| negative | A is smaller |

**4. The plan.** How do you find the highest card in a pile? You take the first one into your hand. Then you look at each of the others, and swap if it's higher.

```mermaid
flowchart TD
    A["the first number<br>is the best so far"] --> N{"any numbers<br>left?"}
    N -->|"yes"| G["take the next one"] --> C{"bigger than<br>the best?"}
    C -->|"yes"| S["it's the new best"] --> N
    C -->|"no"| N
    N -->|"no"| H["HALT"]
```

In words: start with the first number, and not with 0. In an array with only negative numbers, 0 would win, and it isn't even there.

## Demo

**Where:** the main course folder. **Goal:** a comparison. [`demo.asm`](demo.asm) puts 1 into R0 when R1 is bigger than R2, and 0 when it isn't.

```powershell
py grader/lc3.py run courses/trackA-architecture/2k_max/demo.asm --set R1=9 --set R2=4
py grader/lc3.py run courses/trackA-architecture/2k_max/demo.asm --set R1=4 --set R2=9
py grader/lc3.py run courses/trackA-architecture/2k_max/demo.asm --set R1=4 --set R2=4
```

**You should see** R0 = 1, then 0, then 0 again. Which letters behind `BR` take care of the last case?

## More examples

More practice with addresses and comparisons, if you'd like some. In all of them, the memory looks like this:

| address | x5010 | x5011 | x5012 | x5013 |
|---|---|---|---|---|
| value | 15 | 8 | 23 | 4 |

**1. One pointer reaches several places.** R1 is x5011.

| Instruction | It reads the address | R4 is then |
|---|---|---|
| `LDR R4, R1, #0` | x5011 | 8 |
| `LDR R4, R1, #1` | x5012 | 23 |
| `LDR R4, R1, #-1` | x5010 | 15 |

R1 itself stays x5011 all the time.

**2. Plus 1, but to what?** Both programs start with R1 = x5010:

| | A | B |
|---|---|---|
| first line | `LDR R4, R1, #0` | `ADD R1, R1, #1` |
| second line | `ADD R4, R4, #1` | `LDR R4, R1, #0` |
| R4 at the end | 16 | 8 |

A reads the first number, and adds 1 to the *number*. B adds 1 to the *address*, so it reads the next number. If your program finds numbers that aren't in the array at all, look for A.

**3. "More than 5", or "5 or more"?** An account should be locked at the 5th wrong password. So the program calculates R0 = tries - 5, and then jumps to LOCK, or doesn't:

| tries | tries - 5 | `BRp LOCK` | `BRzp LOCK` |
|---|---|---|---|
| 4 | -1 | goes on | goes on |
| 5 | 0 | **goes on** | locks |
| 6 | 1 | locks | locks |

One letter gives an attacker one more try. The two only differ when both numbers are the same, so that's the case you have to test.

**4. Now you.** R1 is x5010, the address of the first number. R2 is 4, the number of values. What's in R0 afterwards?

```asm
ADD R3, R1, R2
LDR R0, R3, #-1
```

<details><summary>Answer</summary>

4, the **last** number. x5010 + 4 is x5014, and that's already one place behind the array. One back is x5013. The first one is at "+0", so the last of 4 is at "+3".

</details>

## Your turn

Finish [`max.asm`](max.asm). R1 is the address of the first number, and R2 says how many there are. When you stop, R0 is the largest one.

Decide first which register does which job, and write that into comments at the top. Then follow the plan. `--mem` puts numbers into memory:

```powershell
py grader/lc3.py run courses/trackA-architecture/2k_max/max.asm --set R1=x4000 --set R2=3 --mem x4000=5 --mem x4001=#-2 --mem x4002=9
```

Try an array with one number, and one with only negative numbers. Then check: `py check.py A2k`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| only negative numbers give 0 | you started with best = 0 | start with the first number of the array |
| the last number is ignored, or one too many is read | the counter is off by one | go through it by hand with an array of one number |
| the result is an address like x4002 | you compared R1 itself | `LDR` first, then compare what it found |
| it works with 3 numbers, but not when the best comes first | you overwrite the best too often | swap only when the new one is really bigger |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py A2k`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What's the difference between R1 and what R1 points at?

<details><summary>One good answer</summary>R1 holds an address, for example x4001. What it points at is the number that is stored there, for example -4. Adding 1 to R1 goes to the next number. It doesn't change any number.</details>

## Stop point
✅ Good place to stop, or carry on with [A2l: SHOUT: reading the keyboard](../2l_shout/README.md).

## Optional challenge
Make it find the smallest number. How many instructions do you have to change? (Not graded.)

---
← [A2j: Hello, LC-3!](../2j_hello/README.md) · Next: **[A2l: SHOUT: reading the keyboard →](../2l_shout/README.md)**
