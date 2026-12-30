# trackA-architecture: from logic gates to a real (tiny) computer

[README](../../README.md) › [Courses](../README.md) › **trackA-architecture**

> **Later track** (see the [course list](../README.md)). It's optional, and you can start it once you have finished [course5](../course5-pythonFromZero/README.md).
> Lesson ids start with `A`: the folder `2a_gates` is lesson **A2a**, and you check it with `py check.py A2a`.

Every program you've written runs on billions of transistors arranged into **logic gates**.
In this track you build the gates yourself, combine them into circuits that add numbers,
then program the **LC-3**: a small, complete computer that universities use to teach how CPUs work ([what is the LC-3?](#what-is-the-lc-3)).

**Who this is for.** This is a track *for the curious*: it's the most "computer-science" of the tracks, and nothing on the core path needs it. Do it because you want to see what's under every program you run. When you've finished it, a register, a memory address, a pointer and a jump are familiar things, not magic, and ideas like binary, hex and two's complement (A2f) come back everywhere.
It is **not** a shortcut to hacking. The track stops before subroutines and the stack (`JSR`/`RET`), which is the part that exploits lean on most, and it uses a teaching CPU, not the x86-64 in your PC. If it's the security side that draws you — how a real program is attacked and defended — [trackB](../trackB-C/README.md) (C, memory, and the buffer overflow in B3e) is the track that does that hands-on, and it doesn't need this one first.

**Before you start:** [course3](../course3-securityFoundations/README.md) for the "Remember?" questions, and course5 (Python) for loops and `if`, which come back here one level down.
**Total time:** about 8–14 hours, over several sessions.

```mermaid
flowchart LR
    G["A2a, A2b<br>gates"] --> AD["A2c–A2e<br>adders"] --> Z["A2m<br>assessment"]
    N["A2f<br>numbers in bits"] --> P["A2g–A2i<br>calculate, loop"] --> L["A2k, A2l<br>arrays, keyboard"] --> Z
    N --> H["A2j<br>Hello, LC-3!"] --> L
```

In words: there are two ways in. The gates (A2a to A2e) and the programs (A2f to A2l) don't need each other, so you can start with the one you like better. The assessment needs both.

## Setup

Run the bootstrap script for your OS from the repo root (see [Setup](../../guide/SETUP.md)). It installs Java,
**Logisim-evolution** (the circuit simulator), and **LC3Tools** (the LC-3 editor + simulator):

* Windows: `.\scripts\bootstrap-windows.ps1 -Track architecture` in an Administrator PowerShell
* Linux / WSL: `bash scripts/bootstrap-linux.sh --track architecture`

By hand instead: Logisim-evolution <https://github.com/logisim-evolution/logisim-evolution/releases>,
LC3Tools <https://github.com/chiragsakhuja/lc3tools/releases>. In a pinch there's an in-browser LC-3 simulator:
<https://wchargin.com/lc3web/>.

---

## Part 1: Logisim (2a–2e)

Each `.circ` file already has its **input and output pins placed and labeled**. You add the gates and the wires.
The grader runs every combination of inputs and compares your outputs with the reference circuit.

| # | Lesson | You'll build | Time |
|---|--------|--------------|------|
| A2a | [Logic gates](2a_gates/README.md) | one output for each gate, and your first truth table | 30–45 min |
| A2b | [Everything from NAND](2b_nand_only/README.md) | the same outputs with only one kind of gate | 45–75 min |
| A2c | [The half adder](2c_half_adder/README.md) | a circuit that adds two bits | 20–35 min |
| A2d | [The full adder](2d_full_adder/README.md) | one that adds three, built from parts | 30–50 min |
| A2e | [Adding whole numbers](2e_adder4/README.md) | a 4-bit adder, and an overflow | 45–75 min |

These six gates are all you need:

![The symbols of the six gates: AND, OR and NOT in the first row, NAND, NOR and XOR in the second](2a_gates/gates.svg)

In words: AND gives 1 when both inputs are 1. OR gives 1 when at least one is. XOR gives 1 when they're different. NOT turns its input around, and so does the small circle at an output. Their **truth table**, with one row for every possible input:

| A | B | AND | OR | NOT_A | NAND | NOR | XOR |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

And this is where it goes, four full adders in a row:

![Four full adders in a row. Each gets two bits from above and gives one sum bit below. The carry goes from right to left, from Cin to Cout](2e_adder4/ripple.svg)

In words: each box adds one column of two binary numbers, and hands its carry to the box on its left. Everything in the boxes is made of the six gates above.

Learning:
* Logisim-evolution has a built-in tutorial: **Help → Tutorial**
* *But How Do It Know?* by J. Clark Scott: the best gentle book on gates → CPU
* *Code* by Charles Petzold, chapters on logic gates and adders
* Nand2Tetris, project 1 & 2 (free): <https://www.nand2tetris.org/>
* Example circuits from the course author's LC-3 tutoring days: <https://github.com/meltingscales/cs-350/tree/master/Logisim>

## What is the LC-3?

The **LC-3** ("Little Computer 3") is a small computer that was designed for teaching. Two professors, Yale Patt and Sanjay Patel, made it for their textbook *Introduction to Computing Systems*, and many universities use it.
You can't buy a PC with an LC-3 in it. You use a **simulator**: a program that behaves exactly like this computer would. LC3Tools is one, and the grader has its own. For your program, it makes no difference.

**An everyday picture.** Imagine an office worker who does everything by a list of instructions:

| In the office | In the LC-3 | |
|---|---|---|
| a wall with numbered pigeonholes, one note in each | **memory** | 65,536 places, each with room for 16 bits. The number on the pigeonhole is its [address](../course0-computerFoundations/GLOSSARY.md#memory-address) |
| eight small slips of paper on the desk | the **[registers](../course0-computerFoundations/GLOSSARY.md#register)** R0 to R7 | the numbers you're working with right now |
| a pocket calculator | the **calculating unit** | it can only add, and do AND and NOT |
| a finger on the list: "here I go on" | the **program counter** (PC) | the address of the next instruction |
| a note: "the last result was negative" | the **[condition codes](../course0-computerFoundations/GLOSSARY.md#condition-codes)** N, Z, P | so that the next step can depend on it |
| a phone to the front desk | a **[trap](../course0-computerFoundations/GLOSSARY.md#trap)** | the operating system reads the keyboard for you, and writes on the screen |

The list of instructions isn't somewhere else. It's in the pigeonholes too, next to the data.

![The parts of the LC-3: the CPU with the program counter, eight registers, the calculating unit and the condition codes. The program counter points at x3001 in memory. Below them the operating system, with the keyboard and the screen](lc3.svg)

In words: on the left is the CPU. The program counter holds x3001, so the instruction at this place in memory is the next one. Numbers go from memory into a register and back, and calculating happens only in the CPU. For the keyboard and the screen, the program asks the operating system. (`x` in front of a number means [hex](../course0-computerFoundations/GLOSSARY.md#hexadecimal-hex). That's lesson A2f.)

**What it does, over and over:**

1. **Fetch:** get the number that the program counter points at, and move the program counter one place on.
2. **Decode:** find out what this number means. Its first 4 bits say which instruction it is.
3. **Execute:** do it. Then start again with 1.

There are only **15 instructions**. Three calculate (`ADD`, `AND`, `NOT`), seven move numbers between memory and registers (like `LD`, *load*, and `ST`, *store*), three jump to another place in the program, one is the trap, and one is only for the operating system. That's enough for every program there is, it just takes more steps.

**Assembly and the assembler.** The CPU only knows numbers. Nobody likes to write `x1B64`, so people write `ADD R5, R5, #4`. That's [assembly language](../course0-computerFoundations/GLOSSARY.md#assembly-language): one line for each instruction. The **assembler** is a program that turns your `.asm` file into the numbers, line by line. It also counts addresses for you: you call a place `STOCK`, and the assembler knows that it's x3004.

**A tiny program, step by step.** There are 20 mice in stock, and 4 more arrive:

```asm
        .ORIG x3000         ; put the program at x3000
        LD R5, STOCK        ; R5 = what's in memory at STOCK
        ADD R5, R5, #4      ; R5 = R5 + 4
        ST R5, STOCK        ; write R5 back to memory
        HALT                ; stop
STOCK   .FILL #20           ; a place in memory with a 20 in it
        .END
```

| Step | PC before | The number there | It means | R5 after | x3004 (`STOCK`) after | PC after |
|---|---|---|---|---|---|---|
| start | | | | 0 | 20 | x3000 |
| 1 | x3000 | x2A03 | `LD R5, STOCK` | **20** | 20 | x3001 |
| 2 | x3001 | x1B64 | `ADD R5, R5, #4` | **24** | 20 | x3002 |
| 3 | x3002 | x3A01 | `ST R5, STOCK` | 24 | **24** | x3003 |
| 4 | x3003 | xF025 | `HALT` | 24 | 24 | it stops |

In words: each step changes one small thing, and moves the program counter on. The picture above shows the moment after step 1. Notice that the memory still says 20 after step 2: a change in a register isn't saved until you store it. You don't have to remember the instructions now. A2g begins with just `ADD` and `HALT`.

**Why not learn on your own PC's processor?** An Intel or AMD processor has about a thousand different instructions, with thousands of variants. The LC-3 has the same basic parts, and you can know all of it:

| | LC-3 | a usual PC (Intel or AMD, 64 bits) |
|---|---|---|
| instructions | 15 | about 1,000 names |
| length of an instruction | always 16 bits | 8 to 120 bits |
| registers for calculating | 8, with 16 bits each | 16, with 64 bits each, and many special ones |
| memory | 65,536 places of 16 bits | with 16 GB, about 17 billion places of 8 bits |
| program counter, and codes for the last result | yes | yes (`RIP` and "flags") |
| fetch, decode, execute | one after the other | the same idea, billions of times per second, and many at the same time |
| keyboard, screen | ask the operating system | ask the operating system |

**What you take with you** to a real processor: programs and data are both numbers in memory, registers are few and fast, a jump only changes the program counter, and the operating system does what a program can't do alone. When you look into malware, or read about an attack on a program, you meet these four things again and again. The names of the instructions are different, and you can look them up.

**Want to read more?** The [LC-3 Assembly Lab Manual](LC3-AssemblyManualAndExamples.pdf) (PDF, 56 pages) has a quick reference of all instructions, and more programs to try. It's written for university students, so it's easier after A2i. You don't need it for this track.
George M. Georgiou and Brian Strader wrote it at California State University, San Bernardino. This is an unchanged copy, in case the [original at Georgetown University](https://people.cs.georgetown.edu/~squier/Teaching/HardwareFundamentals/LC3-trunk/docs/LC3-AssemblyManualAndExamples.pdf) ever goes offline.

## Part 2: numbers (2f)

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| A2f | [Numbers in bits](2f_numbers/README.md) | binary, hex, negative numbers, and how an instruction becomes a number | 45–70 min |

## Part 3: LC-3 assembly (2g–2l)

New to the LC-3? Read [what it is](#what-is-the-lc-3) first: 8 registers (R0–R7), 65,536 places in memory, and just 15 instructions.
The grader sets up registers (and memory or keyboard input), runs your program until `HALT`, then checks the result.

| # | Lesson | Your program | Time |
|---|--------|--------------|------|
| A2g | [Your first LC-3 program](2g_add/README.md) | adds two numbers, with one instruction | 30–45 min |
| A2h | [Subtracting without SUB](2h_subtract/README.md) | R1 - R2, although there's no such instruction | 25–40 min |
| A2i | [A loop, and a multiplication](2i_multiply/README.md) | R1 × R2 with a loop | 35–60 min |
| A2j | [Hello, LC-3!](2j_hello/README.md) | prints a text | 25–40 min |
| A2k | [The largest number in an array](2k_max/README.md) | goes through numbers in memory | 45–75 min |
| A2l | [SHOUT](2l_shout/README.md) | reads the keyboard, and answers in capitals | 45–75 min |
| A2m | [The assessment](2m_assessment/README.md) | a circuit, a program and 18 questions, in two versions | 60–120 min |

Two ways to run your code:

* **LC3Tools** (GUI): open the `.asm`, click *Assemble*, switch to the *Simulator*, double-click registers to set them,
  and **step one instruction at a time**. It's what a debugger does, but at the CPU level.
* **The grader's own simulator** (command line):
  ```bash
  py grader/lc3.py run courses/trackA-architecture/2g_add/add.asm --set R1=3 --set R2=4
  py grader/lc3.py run courses/trackA-architecture/2i_multiply/multiply.asm --set R1=6 --set R2=7 --trace
  py grader/lc3.py asm courses/trackA-architecture/2g_add/add.asm      # see the machine code
  ```

Learning:
* *Introduction to Computing Systems: From Bits & Gates to C/C++ & Beyond* by Patt & Patel: THE LC-3 book.
  Chapters 1–3 cover Part 1, chapters 4–7 cover Part 3.
* The ISA reference (every instruction, bit by bit), Appendix A of that book:
  <https://www.cs.colostate.edu/~cs270/.Spring23/resources/PattPatelAppA.pdf>
* Overview: <https://en.wikipedia.org/wiki/Little_Computer_3>
* LC3Tools docs and source: <https://github.com/chiragsakhuja/lc3tools>

**Mentor checkpoint (suggested):** after A2m, show your 4-bit adder and your SHOUT program, and explain one of them from start to end.

## Connects to

* A2f (binary, hex, two's complement) is the bottom layer under F4's "text vs numbers" and trackB's bytes and null byte.
* A2e's overflow, A2j's 0 at the end of a string and A2k's pointers are what goes wrong in trackB: reading or writing past the end.
* A2a's XOR and A2f's bits are the tools of [trackE](../trackE-crypto/README.md) (E3, E7, E8).
* A2i's loop and A2k's array are the same ideas as loops and lists in Python (course5) and PowerShell (trackF), one level down.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
