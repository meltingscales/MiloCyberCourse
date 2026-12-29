# A2j: Hello, LC-3!

[README](../../../README.md) › [Courses](../../README.md) › [trackA](../README.md) › **A2j: Hello, LC-3!**

**Time:** 25–40 min · **Before you start:** [A2f: numbers in bits](../2f_numbers/README.md), and ideally [A2g](../2g_add/README.md) for how to run a program

**Ready?** Can you read the address x3003? If hex still looks strange, reread [A2f](../2f_numbers/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From A2f: how is an instruction stored in memory?
   <details><summary>Answer</summary>As a number: 16 bits, the first four say which instruction it is.</details>
2. From 0c: what's the difference between local and remote?
   <details><summary>Answer</summary>Local is on your own computer, remote is on another one.</details>
3. From 3g: what is a salt?
   <details><summary>Answer</summary>Something random that is added to each password before hashing, so the same password gives different hashes.</details>

## Why it matters
A program doesn't know where a text ends. It only knows a rule. In 2014, the bug "Heartbleed" let attackers read passwords from servers, because a program sent more memory than the text was long.

## You will be able to
- say how a text is stored in memory
- explain the difference between an address and a value
- print a text

## New words
- **[string](../../course0-computerFoundations/GLOSSARY.md#string)**: a piece of text.
- **[trap](../../course0-computerFoundations/GLOSSARY.md#trap)**: a call to the operating system, for example to print something.

## The idea

**1. Letters are numbers.** Each character has a number, by a table that everybody uses (ASCII): A is 65, a is 97, a space is 32. That's an encoding (3f).

**2. A string is a row of numbers with a 0 at the end.** `.STRINGZ "cat"` puts four words into memory:

![Four places in memory: 99, 97, 116 and 0, for c, a, t and the end. The label PET is the name of the first address. LEA gives the address, LD gives the 99](string.svg)

In words: three letters, and a 0 that means "the end". The label `PET` is a name for the address of the first letter. The instruction that prints a string starts there, and goes on until it finds the 0. If the 0 is missing, it doesn't stop at the last letter.

**3. Address or value?** This is the most important difference in this whole track:

| Instruction | What is in R0 afterwards |
|---|---|
| `LEA R0, PET` | the **address**: x3003 (*load effective address*) |
| `LD R0, PET` | the **value** at this address: 99 (*load*) |

It's like a house: one is the address on the envelope, the other is the person who lives there.

**4. Asking for help: traps.** Your program can't print by itself. It asks the operating system, with a **trap**:

| Trap | What it does |
|---|---|
| `OUT` | prints the one character whose number is in R0 |
| `PUTS` | prints the string whose address is in R0 |
| `HALT` | stops the program |

Data comes **after** `HALT`. For the CPU, there's no difference between an instruction and a letter: both are numbers in memory. If the PC gets there, it runs the letters.

## Demo

**Where:** the main course folder. **Goal:** one letter on the screen. Look at [`demo.asm`](demo.asm): which number is printed, and why is it `LD` here?

```powershell
py grader/lc3.py run courses/trackA-architecture/2j_hello/demo.asm
py grader/lc3.py asm courses/trackA-architecture/2j_hello/demo.asm
```

**You should see** `M` between the two lines of the console output. The second command shows the machine code: on the last line there's x004D, and that's 77.

## More examples

These use only `LD` and `OUT`, like the demo. The exercise needs the other pair from the tables above.

**1. Two characters, one after the other.** `OUT` always prints what's in R0, so R0 has to change in between:

```asm
        .ORIG x3000
        LD R0, FIRST
        OUT
        LD R0, SECOND
        OUT
        HALT
FIRST   .FILL #111          ; o
SECOND  .FILL #107          ; k
        .END
```

```text
ok
```

**2. The number 5 isn't the character 5.** Somebody wants to print a 5, writes `.FILL #5`, and sees nothing, or a strange sign. In the table of characters, number 5 isn't something that you can see. The *character* 5 has the number 53:

```asm
        .ORIG x3000
        LD R0, FIVE
        OUT
        HALT
FIVE    .FILL #53           ; the character 5
        .END
```

```text
5
```

It's the same difference as `5` and `"5"` in Python.

**3. When the PC runs into data.** Here, the data stands *before* `HALT`:

```asm
        .ORIG x3000
        LD R0, STAR
        OUT
STAR    .FILL #42           ; not an instruction!
        HALT
        .END
```

```text
*
```

It works, but only by luck. After `OUT`, the CPU takes the 42 for an instruction. The first 4 bits of x002A are 0000, that's `BR`, and this one happens to be a jump that never jumps. Put -1 there, and the simulator stops with an error: xFFFF is a trap that doesn't exist. So data belongs behind `HALT`, also when it seems to work.

**4. Now you.** What does this print?

```asm
        .ORIG x3000
        LD R0, ONE
        OUT
        LD R0, TWO
        OUT
        OUT
        HALT
ONE     .FILL #90           ; Z
TWO     .FILL #79           ; O
        .END
```

<details><summary>Answer</summary>

<code>ZOO</code>. The second <code>LD</code> puts 79 into R0, and <code>OUT</code> doesn't change it. So the last <code>OUT</code> prints the same letter once more.

</details>

## Your turn

Finish [`hello.asm`](hello.asm): it prints exactly `Hello, LC-3!` and then goes to a new line (`\n` at the end of the string).

```powershell
py grader/lc3.py run courses/trackA-architecture/2j_hello/hello.asm
```

Then check: `py check.py A2j`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| only one strange character, or nothing | `LD` instead of `LEA`: PUTS got a value and not an address | PUTS wants the address |
| the output is right, but the grader says it's different | a comma, a capital or the new line is missing | compare sign by sign; the string ends with `!\n` |
| it works, although the string stands before `HALT` | luck: the CPU runs the letters, and as instructions they happen to do nothing. Other data can stop the program | put it behind `HALT` |
| `error: ...` at the line with the text | a quote is missing | the text stands between two `"` |

If you've been at this for more than 80 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py A2j`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What's the difference between LD and LEA?

<details><summary>One good answer</summary>LEA gives me the address of a place in memory. LD goes there, and gives me what is stored in it.</details>

## Stop point
✅ Good place to stop, or carry on with [A2k: the largest number in an array](../2k_max/README.md).

## Optional challenge
Take the exclamation mark out of the string, and print it with OUT afterwards. (On a copy of the file.) (Not graded.)

---
← [A2i: a loop, and a multiplication](../2i_multiply/README.md) · Next: **[A2k: the largest number in an array →](../2k_max/README.md)**
