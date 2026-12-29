# trackA-architecture: from logic gates to a real (tiny) computer

[README](../../README.md) › [Courses](../README.md) › **trackA-architecture**

> **Later track** (see the [course list](../README.md)). It's optional, and you can start it once you have finished [course5](../course5-pythonFromZero/README.md).
> Lesson ids start with `A`: the folder `2a_gates` is lesson **A2a**, and you check it with `py check.py A2a`.

Every program you've written runs on billions of transistors arranged into **logic gates**.
In this track you build the gates yourself, combine them into circuits that add numbers,
then program **LC-3**: a small, complete computer used in universities to teach how CPUs actually work.
Once you know what the machine does, reverse engineering, exploits, and C pointers stop being magic.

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

## Part 2: numbers (2f)

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| A2f | [Numbers in bits](2f_numbers/README.md) | binary, hex, negative numbers, and how an instruction becomes a number | 45–70 min |

## Part 3: LC-3 assembly (2g–2l)

LC-3 has 8 registers (R0–R7), 65,536 words of memory, and just 15 instructions.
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
