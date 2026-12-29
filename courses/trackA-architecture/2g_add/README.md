# A2g: Your first LC-3 program

[README](../../../README.md) › [Courses](../../README.md) › [trackA](../README.md) › **A2g: your first LC-3 program**

**Time:** 30–45 min · **Before you start:** [A2f: numbers in bits](../2f_numbers/README.md)

**Ready?** Can you say what -1 looks like in 4 bits? If not, reread [A2f](../2f_numbers/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From A2f: how many bits are in one hex digit?
   <details><summary>Answer</summary>Four.</details>
2. From 0a: what does the operating system do?
   <details><summary>Answer</summary>It runs the computer: it starts programs, manages files, and talks to the hardware.</details>
3. From 1e: a program opens a file by its plain name. In which folder does it look?
   <details><summary>Answer</summary>In the current folder of the terminal.</details>

## Why it matters
Every program that you've ever started ends up as steps like the ones on this page. If you can read them, you can look into a program whose source code nobody gives you. That's what malware analysts do all day.

## You will be able to
- say what registers, memory and the PC are
- write, run and trace a tiny program

## New words
- **[register](../../course0-computerFoundations/GLOSSARY.md#register)**: a place inside the CPU that holds one number.
- **[memory address](../../course0-computerFoundations/GLOSSARY.md#memory-address)**: the number of a place in memory.
- **[assembly language](../../course0-computerFoundations/GLOSSARY.md#assembly-language)**: the instructions of a CPU, written as words.
- **[machine code](../../course0-computerFoundations/GLOSSARY.md#machine-code)**: the same instructions as numbers.

## The idea

**First: what is the [LC-3](../../course0-computerFoundations/GLOSSARY.md#lc-3)?** It's a small computer that two professors designed for teaching. You can't buy one, so you use a simulator: a program that behaves like it. It works like the processor in your PC, but it has only 15 instructions, and a PC has about a thousand. So you can really understand all of it, and most of the ideas are the same in a real one.
The course page has a longer explanation, with a picture and a program step by step: [What is the LC-3?](../README.md#what-is-the-lc-3) Read it now if the LC-3 is new to you.

**1. The machine.** The LC-3 has a CPU and a memory:

![The CPU with the registers R0 to R7 and the PC. The PC holds x3001, and an arrow goes from there to the place x3001 in memory, where an ADD instruction is](machine.svg)

In words: the CPU has eight **registers**, R0 to R7. Each holds one 16-bit number, and calculating happens only there. **Memory** has 65,536 places, and each has a number, its **address**. The program is in memory too, and starts at x3000. The **PC** ("program counter") holds the address of the next instruction.

**2. A program in assembly language** has one instruction on each line. The assembler turns each line into the number that you know from A2f (**machine code**).

| Line | What it is |
|---|---|
| `; some text` | a comment, for people |
| `.ORIG x3000` | an order for the assembler: put the program at x3000 |
| `HALT` | an instruction: stop |
| `.END` | for the assembler again: here the text ends |

**3. `ADD` has two forms.** The **first** register always gets the result. The others are only read.

| You write | It does |
|---|---|
| `ADD R3, R4, #5` | R3 = R4 + 5. The number after `#` can be -16 to 15 (5 bits) |
| `ADD R6, R4, R5` | R6 = R4 + R5 |

**4. What the CPU does all day:**

```mermaid
flowchart LR
    F["get the instruction<br>the PC points at"] --> P["PC = PC + 1"] --> D["do it"] --> H{"was it HALT?"}
    H -->|"no"| F
    H -->|"yes"| S["stop"]
```

In words: get an instruction, move the PC one further, do what it says, and again from the start. The CPU never asks what the program is for, and it doesn't stop by itself.

## Demo

**Where:** the main course folder. **Goal:** run a program with a number that you choose. Look at [`demo.asm`](demo.asm) first: what will be in R3 when R4 is 2?

```powershell
py grader/lc3.py run courses/trackA-architecture/2g_add/demo.asm --set R4=2
py grader/lc3.py run courses/trackA-architecture/2g_add/demo.asm --set R4=2 --trace
```

**You should see** `R3 = x000E = 14`: (2 + 5) × 2. With `--trace` there's one line for each instruction, with its address, its number in hex, and all the registers after it. Compare it with the picture above.

You can do the same in **LC3Tools**, with windows and buttons: open the file, click *Assemble*, go to the simulator, double-click R4 to set it, and step through it.

## More examples

Three short programs without `HALT` and `.END`, and what's in the registers after them. Skip them if you like.

**1. Copying a register.** The LC-3 has no "copy". But adding 0 does the job:

```asm
ADD R5, R2, #0      ; R5 = R2 + 0
```

When R2 is 9, then R5 is 9 afterwards, and R2 is still 9. You'll see this line often.

**2. The registers in the wrong order.** Somebody wants R6 = R2 + 1, and writes:

```asm
ADD R2, R6, #1
```

| | R2 | R6 |
|---|---|---|
| before | 8 | 0 |
| after this line | 1 | 0 |
| after the right one, `ADD R6, R2, #1` | 8 | 9 |

The program runs without an error, and that makes it hard to find. Even worse: the 8 is gone. Read each line as a sentence that starts with the target: "R6 becomes R2 plus 1".

**3. A number that's too big for `#`.** You want to add 20, but 15 is the limit. Do it in two steps:

```asm
ADD R4, R4, #15
ADD R4, R4, #5
```

If R4 was 100, it's 115 after the first line, and 120 after the second one.

**4. Now you.** R2 is 7. What's in R3 at the end, and what's in R2?

```asm
ADD R3, R2, R2
ADD R3, R3, R2
```

<details><summary>Answer</summary>

R3 is 21, and R2 is still 7. After the first line R3 is 14, and the second one adds 7 once more. So the two lines calculate "three times R2". You can try it: put them into a copy of <code>demo.asm</code>, and start it with <code>--set R2=7</code>.

</details>

## Your turn

Open [`add.asm`](add.asm). The grader puts numbers into R1 and R2. When your program stops, R0 has to be R1 + R2. You need **one** instruction, in place of the comment with `FILLMEIN`. Try it:

```powershell
py grader/lc3.py run courses/trackA-architecture/2g_add/add.asm --set R1=3 --set R2=4
```

Then check: `py check.py A2g`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `can't open file ... lc3.py` | you're in the wrong folder (1e) | go to the main course folder |
| R0 is 0 | the result went into another register | the first register gets the result |
| `error: ...` with a line number | the assembler doesn't understand that line | look for a missing comma, or a missing `#` or `R` |
| the grader still says TODO | the word `FILLMEIN` is still in the file | delete the whole comment |

If you've been at this for more than 90 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py A2g`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What's the difference between a register and memory?

<details><summary>One good answer</summary>Registers are inside the CPU. There are only eight, and calculating happens there. Memory is big and outside, and each place has an address. Programs and data are stored there.</details>

## Stop point
✅ Good place to stop, or carry on with [A2h: subtracting without SUB](../2h_subtract/README.md).

## Optional challenge
Write a program that makes R0 = R1 × 4, with only two ADD instructions. (On a copy of the file.) (Not graded.)

---
← [A2f: numbers in bits](../2f_numbers/README.md) · Next: **[A2h: subtracting without SUB →](../2h_subtract/README.md)**
