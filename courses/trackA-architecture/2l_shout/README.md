# A2l: SHOUT: reading the keyboard

[README](../../../README.md) › [Courses](../../README.md) › [trackA](../README.md) › **A2l: SHOUT: reading the keyboard**

**Time:** 45–75 min · **Before you start:** [A2h: subtracting](../2h_subtract/README.md), [A2i: a loop](../2i_multiply/README.md) and [A2j: Hello, LC-3!](../2j_hello/README.md)

**Ready?** Can you say when `BRn` jumps? If not, reread [A2i](../2i_multiply/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From A2j: how does PUTS know where a string ends?
   <details><summary>Answer</summary>At the word that is 0.</details>
2. From A2h: what's the second step after NOT, to make a number negative?
   <details><summary>Answer</summary>Add 1.</details>
3. From 2e: what does a port number tell a computer?
   <details><summary>Answer</summary>Which program the network traffic is for.</details>

## Why it matters
This is a complete program: it reads, decides, writes, and knows when to stop. A chat, a web server and a login screen have the same shape.

## You will be able to
- read from the keyboard, character by character
- check if a value is in a range
- use constants that are too big for an instruction

## The idea

**1. Big and small letters** are 32 apart:

![A line with the numbers of the characters. 0 to 9 are 48 to 57, A to Z are 65 to 90, a to z are 97 to 122. An arrow from the small letters to the big ones says: 32 less](letters.svg)

In words: the letters are in order, so if A is 65, C is 67. And each small letter is exactly 32 more than its big one. Everything that isn't between 97 and 122 isn't a small letter.

**2. `GETC`** waits for a key, and puts its number into R0. It does *not* show the character. That's your program's job, with `OUT`. The key Enter gives 10 (`\n`, a new line).

**3. Constants that don't fit.** `ADD R1, R0, #-33` isn't possible: after `#` there's only room for -16 to 15 (A2f). So you store the number in memory, behind `HALT`, and load it with `LD`:

```text
        LD R1, NEG_MARK     ; R1 = -33
        ADD R1, R0, R1      ; R0 - 33: zero when R0 is '!'
        ...
NEG_MARK .FILL #-33
```

`.FILL` puts one number into memory. It's stored as a negative number, so you can add it directly.

**4. Is it in the range?** That takes two questions. Here with digits, which are 48 to 57:

```mermaid
flowchart LR
    R["the character"] --> A{"character - 48<br>negative?"}
    A -->|"yes: too low"| N["not a digit"]
    A -->|"no"| B{"character - 57<br>positive?"}
    B -->|"yes: too high"| N
    B -->|"no"| Y["a digit"]
```

In words: first, is it below the lowest one? Then, is it above the highest one? If neither, it's inside. Watch the borders: 48 and 57 themselves are digits.

## Demo

**Where:** the main course folder. **Goal:** one character in, a decision, and something out. [`demo.asm`](demo.asm) prints an exclamation mark three times, and anything else once.

```powershell
py grader/lc3.py run courses/trackA-architecture/2l_shout/demo.asm --input "!"
py grader/lc3.py run courses/trackA-architecture/2l_shout/demo.asm --input "x"
```

**You should see** `!!!`, and then `x`. `--input` plays the keyboard. In LC3Tools, you can really type.

## More examples

Four short programs about characters. They're optional.

**1. The next digit.** Characters are numbers, so you can calculate with them:

```asm
        .ORIG x3000
        GETC
        ADD R0, R0, #1
        OUT
        HALT
        .END
```

If you type `7`, it prints:

<!-- typed: 7 -->
```text
8
```

And if you type `9`? The CPU doesn't know what a digit is. It prints number 58 of the table, and that's `:`.

**2. Adding two digits, the wrong way.** This one reads two characters, and adds them:

```asm
        .ORIG x3000
        GETC
        ADD R1, R0, #0      ; keep the first one
        GETC
        ADD R0, R0, R1
        OUT
        HALT
        .END
```

With `3` and `4`, you'd like to see 7. You get:

<!-- typed: 3 | 4 -->
```text
g
```

`3` has the number 51, and `4` has 52. Together that's 103, and 103 is a `g`. Take 48 away once, the number of the character `0`, and it works:

```asm
        .ORIG x3000
        GETC
        ADD R1, R0, #0
        GETC
        ADD R0, R0, R1
        LD R1, NEG_ZERO
        ADD R0, R0, R1      ; 103 - 48 is 55, the character 7
        OUT
        HALT
NEG_ZERO .FILL #-48
        .END
```

<!-- typed: 3 | 4 -->
```text
7
```

**3. The borders of a range, by hand.** A keypad for PINs should only take digits, 48 to 57. Test the characters directly at the borders:

| character | number | number - 48 | number - 57 | a digit? |
|---|---|---|---|---|
| `/` | 47 | -1 | | no, too low |
| `0` | 48 | 0 | -9 | yes |
| `9` | 57 | 9 | 0 | yes |
| `:` | 58 | 10 | 1 | no, too high |

If a border is wrong by one, you see it in exactly these four, and in no other character.

**4. Now you.** This program compares two typed characters (that's A2k). What does it print for `7` and `7`? And for `a` and `A`?

```asm
        .ORIG x3000
        GETC
        NOT R1, R0
        ADD R1, R1, #1      ; minus the first one
        GETC
        ADD R1, R0, R1
        BRz SAME
        LD R0, NO
        OUT
        HALT
SAME    LD R0, YES
        OUT
        HALT
YES     .FILL #89           ; Y
NO      .FILL #78           ; N
        .END
```

<details><summary>Answer</summary>

<code>Y</code> for the two sevens. <code>N</code> for <code>a</code> and <code>A</code>: they're 97 and 65, so for the CPU they're simply different numbers. That's why a password with a wrong capital letter is a wrong password.

</details>

## Your turn

Finish [`shout.asm`](shout.asm). It reads one character after the other, and prints it, small letters as big ones. At a new line, it prints the new line and stops.

Build it in three steps, and run it after each one:
1. a loop that prints every character unchanged,
2. it stops at the new line,
3. the small letters become big.

```powershell
py grader/lc3.py run courses/trackA-architecture/2l_shout/shout.asm --input "hack the planet\n"
```

Then check: `py check.py A2l`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `the program asked for input ... but there is none left` | it doesn't stop at the new line, or your `--input` has no `\n` at the end | compare with 10, *before* you change anything |
| `{` or `` ` `` is changed too, or `z` isn't | a border is off by one | `a` (97) and `z` (122) are inside, 96 and 123 aren't |
| strange characters | R0 was overwritten by a comparison | calculate in R1, and leave the character in R0 |
| the new line is missing at the end | the program stops without printing it | `OUT` first, then `HALT` |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py A2l`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How does a program check that a character is a small letter?

<details><summary>One good answer</summary>With two comparisons. If the character minus 97 is negative, it's too low. If it minus 122 is positive, it's too high. If neither is true, it's a small letter.</details>

## Stop point
✅ Good place to stop, or carry on with [A2m: the assessment](../2m_assessment/README.md).

## Optional challenge
Turn it into a small cipher: each letter becomes the next one (Caesar's cipher with 1). What do you do with z? (Not graded.)

---
← [A2k: the largest number in an array](../2k_max/README.md) · Next: **[A2m: the assessment →](../2m_assessment/README.md)**
