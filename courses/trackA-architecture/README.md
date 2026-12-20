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
Truth tables first: write out the table on paper, *then* build the circuit.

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
