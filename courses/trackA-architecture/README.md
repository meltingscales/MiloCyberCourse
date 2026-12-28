# trackA-architecture: from logic gates to a real (tiny) computer

[README](../../README.md) › [Courses](../README.md) › **trackA-architecture**

> **Later track** (see the [course list](../README.md)). This was course2-LC3-and-logisim. It is optional, and you can start it once you have finished course5-pythonFromZero,
> and it still works and is still graded. Item IDs in the grader now start with `A` (e.g. `A2g`).

Every program you've written runs on billions of transistors arranged into **logic gates**.
In this course you build the gates yourself, combine them into circuits that add numbers,
then program **LC-3**: a small, complete computer used in universities to teach how CPUs actually work.
Once you know what the machine does, reverse engineering, exploits, and C pointers stop being magic.

```bash
pytest grader/test_trackA_architecture.py
```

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

Each `.circ` file already has its **input and output pins placed and labeled**. Open it in Logisim-evolution,
add gates, wire them up, and **File → Save**. Don't rename the pins: the grader finds them by label.
Use the hand tool (poke tool) to click inputs and watch the outputs change.
The grader runs every combination of inputs and compares your outputs with the reference circuit.

| Item | File | Build |
|---|---|---|
| 2a | `2a_gates/gates.circ` | One output per gate: AND, OR, NOT_A, XOR, NOR, NAND (use Logisim's built-in gates) |
| 2b | `2b_nand_only/nand_only.circ` | NOT_A, AND, OR, NOR, XOR again, but using **only NAND gates**. NAND is "universal": every other gate (so every computer) can be built from it. |
| 2c | `2c_half_adder/half_adder.circ` | Half adder: add bits A + B → sum S and carry C |
| 2d | `2d_full_adder/full_adder.circ` | Full adder: A + B + Cin → S, Cout. Hint: two half adders + an OR. Bonus: build 2c as a *subcircuit* (Project → Add Circuit) and reuse it. |
| 2e | `2e_adder4/adder4.circ` | 4-bit ripple-carry adder: 4-bit A + 4-bit B + Cin → 4-bit S, Cout. Chain four full adders; use **Splitters** to break a 4-bit wire into bits. |

The adders must be built from gates: the grader rejects Logisim's built-in Adder component.

### The gates (2a)

A gate gets bits on the left, and gives one bit on the right:

![The symbols of the six gates: AND, OR and NOT in the first row, NAND, NOR and XOR in the second](gates.svg)

In words: AND gives 1 when both inputs are 1. OR gives 1 when at least one is. XOR gives 1 when they're different. NOT has one input, and turns it around. The **small circle** at an output also means "turned around", so NAND is an AND with a NOT behind it, and NOR is an OR with a NOT behind it.

A **truth table** has one row for every possible input, and shows what comes out. For all six gates:

| A | B | AND | OR | NOT_A | NAND | NOR | XOR |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

Read it row by row. The third one says: when A is 1 and B is 0, then AND gives 0, OR gives 1, NOT_A gives 0, and so on. Two inputs have 4 rows (2 × 2), and three inputs have 8. In Logisim, click the inputs with the poke tool, and compare your circuit with every row.

### Gates behind gates (2b)

When the output of one gate goes into the next one, give the wire between them a name, and its own column in the table:

![A and B go into an AND gate. Its output, the wire m, goes into a NOT gate. One NAND gate does the same.](combine.svg)

| A | B | m = A AND B | out = NOT m |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

In words: the last column is the same as the column NAND above. **Two circuits with the same truth table do the same job**, whatever is inside. That's the whole idea of 2b: find circuits made only of NAND gates that have the same columns as NOT_A, AND, OR, NOR and XOR.

Where to begin? With NOT_A. You have a gate with two inputs, and only one input A. What could you connect to the second one? Try it, and look at the table. You can use what you've built for the next one.

### Adding (2c, 2d, 2e)

You add binary numbers like on paper, column by column, from the right. In binary, 1 + 1 is `10`: write 0, carry 1.

![0110 plus 0011 in columns, with the carries on top. The last column has two numbers, and the others have three because of the carry](columns.svg)

In words: in the last column there are only two bits to add. In every other column there can be a third one: the carry from the right. So you need two kinds of adder. From outside, they look like this:

![Two boxes. The half adder has the inputs A and B and the outputs S and C. The full adder has the inputs A, B and Cin and the outputs S and Cout](adders.svg)

In words: S is the bit that you write down, and C (or Cout, "carry out") is the bit that you carry to the next column. Cin ("carry in") is the one that came from the right.

**The truth table first, then the circuit.** Copy these two on paper, and fill in the rest. The half adder:

| A | B | A + B | C | S |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | ? | ? |
| 1 | 0 | 1 | ? | ? |
| 1 | 1 | 2, in binary `10` | ? | ? |

The full adder:

| A | B | Cin | how many ones? | Cout | S |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | ? | ? | ? |
| 0 | 1 | 0 | ? | ? | ? |
| 0 | 1 | 1 | ? | ? | ? |
| 1 | 0 | 0 | ? | ? | ? |
| 1 | 0 | 1 | ? | ? | ? |
| 1 | 1 | 0 | ? | ? | ? |
| 1 | 1 | 1 | 3, in binary `11` | 1 | 1 |

Then look at one output column at a time, and compare it with the table of the six gates. For the half adder, you'll find both columns there.

For 2e, one full adder for each column, and every carry goes to the next one:

![Four full adders in a row. Each gets two bits from above and gives one sum bit below. The carry goes from right to left, from Cin to Cout](ripple.svg)

In words: the adder on the right gets A0, B0 and Cin, the lowest bits. Its carry goes to its left neighbour, and so on, until the last one gives Cout. The carry "ripples" through, so this is called a ripple-carry adder. In the file, A and B are one thick wire of 4 bits each. A **Splitter** (in the folder *Wiring*) takes such a wire apart into bits 0 to 3, and another one puts S together again.

Learning:
* Logisim-evolution has a built-in tutorial: **Help → Tutorial**
* *But How Do It Know?* by J. Clark Scott: the best gentle book on gates → CPU
* *Code* by Charles Petzold, chapters on logic gates and adders
* Nand2Tetris, project 1 & 2 (free): <https://www.nand2tetris.org/>
* Example circuits from the course author's LC-3 tutoring days: <https://github.com/meltingscales/cs-350/tree/master/Logisim>

## Part 2: numbers (2f)

`2f_numbers/numbers_quiz.py`: binary, hex, two's complement, and reading/writing LC-3 machine code by hand.

## Part 3: LC-3 assembly (2g–2l)

LC-3 has 8 registers (R0–R7), 65,536 words of memory, and just 15 instructions.
Programs start at `x3000`. The grader sets up registers (and memory or keyboard input), runs your program
until `HALT`, then checks the result.

| Item | File | Task |
|---|---|---|
| 2g | `2g_add/add.asm` | R0 = R1 + R2 (one instruction!) |
| 2h | `2h_subtract/subtract.asm` | R0 = R1 − R2 with no SUB instruction (two's complement) |
| 2i | `2i_multiply/multiply.asm` | R0 = R1 × R2 with a loop |
| 2j | `2j_hello/hello.asm` | Print `Hello, LC-3!` with `.STRINGZ` + `PUTS` |
| 2k | `2k_max/max.asm` | Largest number in an array in memory (`LDR`, loops, comparisons) |
| 2l | `2l_shout/shout.asm` | Read keys with `GETC`, echo them in UPPERCASE with `OUT` |

Two ways to run your code:

* **LC3Tools** (GUI): open the `.asm`, click *Assemble*, switch to the *Simulator*, double-click registers to set them,
  and **step one instruction at a time**. It's the 1d debugger lesson again, but at the CPU level.
* **The grader's own simulator** (command line):
  ```bash
  python grader/lc3.py run courses/trackA-architecture/2g_add/add.asm --set R1=3 --set R2=4
  python grader/lc3.py run courses/trackA-architecture/2i_multiply/multiply.asm --set R1=6 --set R2=7 --trace
  python grader/lc3.py asm courses/trackA-architecture/2g_add/add.asm      # see the machine code
  ```

Learning:
* *Introduction to Computing Systems: From Bits & Gates to C/C++ & Beyond* by Patt & Patel: THE LC-3 book.
  Chapters 1–3 cover Part 1, chapters 4–7 cover Part 3.
* The ISA reference (every instruction, bit by bit), Appendix A of that book:
  <https://www.cs.colostate.edu/~cs270/.Spring23/resources/PattPatelAppA.pdf>
* Overview: <https://en.wikipedia.org/wiki/Little_Computer_3>
* LC3Tools docs and source: <https://github.com/chiragsakhuja/lc3tools>

## Connects to

* 2f (binary, hex, two's complement) is the bottom layer under F4's "text vs numbers" and trackB's bytes and null byte.
* 2i's loop and 2k's array are the same ideas as loops and lists in Python (course5) and PowerShell (trackF), one level down.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
