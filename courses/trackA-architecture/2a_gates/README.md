# A2a: Logic gates

[README](../../../README.md) › [Courses](../../README.md) › [trackA](../README.md) › **A2a: logic gates**

**Time:** 30–45 min · **Before you start:** [course3](../../course3-securityFoundations/README.md), and the [track's Setup](../README.md#setup)

**Ready?** Does Logisim-evolution start on your PC? If not, do the [Setup](../README.md#setup) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 0d: what is a process?
   <details><summary>Answer</summary>A program that is running.</details>
2. From 3f: what is the difference between encoding and encryption?
   <details><summary>Answer</summary>Encoding has no secret: everybody who knows the table can turn it back. For encryption, you need a key.</details>

## Why it matters
Your PC has billions of tiny switches, and nothing else. In this track you find out how switches can calculate. It starts with six small parts.

## You will be able to
- say what each of the six gates does
- read a truth table, and write one
- build a circuit in Logisim, and try it out

## New words
- **[logic gate](../../course0-computerFoundations/GLOSSARY.md#logic-gate)**: a tiny circuit that gets bits, and gives one bit back.
- **[truth table](../../course0-computerFoundations/GLOSSARY.md#truth-table)**: a table with one row for every possible input, and what comes out.

## The idea

**1. Only 0 and 1.** A wire in a computer is off or on. We write 0 and 1 for that: one [bit](../../course0-computerFoundations/GLOSSARY.md#bit). A **gate** gets one or two bits on the left, and gives one bit on the right.

**2. The six gates:**

![The symbols of the six gates: AND, OR and NOT in the first row, NAND, NOR and XOR in the second](gates.svg)

In words: AND gives 1 when both inputs are 1. OR gives 1 when at least one is. XOR gives 1 when they're different. NOT has one input, and turns it around. The **small circle** at an output also means "turned around", so NAND is an AND with a NOT behind it, and NOR is an OR with a NOT behind it.

**3. A truth table** has one row for every possible input, and shows what comes out. For all six gates:

| A | B | AND | OR | NOT_A | NAND | NOR | XOR |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

Read it row by row. The third one says: when A is 1 and B is 0, then AND gives 0, OR gives 1, NOT_A gives 0, and so on. Two inputs have 4 rows (2 × 2), and three inputs have 8 (2 × 2 × 2).

**4. The colors in Logisim** tell you what a wire carries:

| Color | It means |
|---|---|
| light green | 1 |
| dark green | 0 |
| blue | not known: nothing decides what's on this wire |
| gray | not connected to anything |
| red | two outputs fight on one wire, or something else is wrong |

## Demo

**Where:** Logisim-evolution (in the Start menu). **File → Open**, and choose `courses\trackA-architecture\2a_gates\gates.circ`. **Goal:** the first of the six gates.

1. On the left, open the folder **Gates**, click **AND Gate**, and click into the middle of the drawing area.
2. The gate is still selected. In the table at the bottom left, set **Number Of Inputs** to 2.
3. With the **Edit Tool** (the arrow), drag a wire from the pin `A` to the upper input of the gate, and one from `B` to the lower one. Then one from the output of the gate to the pin `AND`.
4. Take the **Poke Tool** (the hand), and click on `A` and `B`.

**You should see** the pin `AND` show 1 only when both are 1. If you want to start over: **Edit → Undo**, or close the file without saving.

A wire that starts in the middle of another one is fine: Logisim draws a dot where they're connected. Two wires that only cross, without a dot, aren't connected.

## More examples

Three more small cases, if you'd like them. Otherwise go on with the exercise.

**1. "Or" in everyday language is often XOR.** The menu says "soup or salad". You may have one of them, but not both. That's XOR. "Members or students get in" is different: a member who is also a student gets in too. That's OR.
Whenever you turn a sentence into a circuit, ask about the last row of the table: what should happen when *both* are 1?

**2. Two gates, one after the other.** A payment goes out when two people have signed, or when the boss has. So first A AND B, and then that result OR C:

| A | B | C | A AND B | out |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 1 |

Look at the order of the rows. The column on the right changes in every row, the next one in every second row, and the left one only once. If you always write them like this, you can't forget one.

**3. Now you.** Somebody gives you a box with two inputs. You try all four rows, and get 1, 0, 0, 1 from top to bottom. No single gate from this lesson does that. Which two gates, one behind the other, could be in the box?

<details><summary>Answer</summary>

XOR, and a NOT behind it. The column of XOR is 0, 1, 1, 0, and turned around that's 1, 0, 0, 1. The box says "both are the same".

</details>

## Your turn

Finish [`gates.circ`](gates.circ): one gate for each output, `AND`, `OR`, `NOT_A`, `XOR`, `NOR` and `NAND`. Use the built-in gates.

The pins are already there. Don't rename or delete them: the grader finds them by their labels. Try all four rows with the Poke Tool, compare them with the table, then **File → Save**, and check from the main course folder: `py check.py A2a`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `U` in the grader's message, or a blue wire | nothing is connected there | drag the wire until it ends exactly on the dot of the gate or pin |
| a red wire, or `E` | two outputs are connected to each other | each output pin gets one wire from one gate |
| `no pin labeled ...` | a pin was renamed or deleted | **Edit → Undo**, or open the original file again |
| everything is right, but the grader still says TODO | the file isn't saved | **File → Save**, then check again |

If you've been at this for more than 90 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py A2a`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You're at a door that opens with a badge **or** a code, but not while the alarm is on. Which gates do you need?

<details><summary>One good answer</summary>An OR for the badge and the code. A NOT for the alarm, because it has to be off. And an AND that brings both together.</details>

## Stop point
✅ Good place to stop, or carry on with [A2b: everything from NAND](../2b_nand_only/README.md).

## Optional challenge
Give an AND gate three inputs. How many rows does its truth table have, and in how many of them is the output 1? (Not graded.)

---
← [trackA](../README.md) · Next: **[A2b: everything from NAND →](../2b_nand_only/README.md)**
