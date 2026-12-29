# A2d: The full adder

[README](../../../README.md) › [Courses](../../README.md) › [trackA](../README.md) › **A2d: the full adder**

**Time:** 30–50 min · **Before you start:** [A2c: the half adder](../2c_half_adder/README.md)

**Ready?** Can you say which gate makes S, and which one makes C in your half adder? If not, open your circuit from [A2c](../2c_half_adder/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From A2c: what is 1 + 1 in binary, and what do you do with the two digits?
   <details><summary>Answer</summary>10. You write down the 0, and carry the 1 to the next column.</details>
2. From A2a: what does the small circle at the output of a gate mean?
   <details><summary>Answer</summary>The result is turned around: 1 becomes 0, and 0 becomes 1.</details>
3. From 3b: what two things make a risk big?
   <details><summary>Answer</summary>How likely it is, and how bad it would be.</details>

## Why it matters
Nobody builds a big thing from single screws. You take parts that work, and put them together. That's true for circuits, for programs, and for networks.

## You will be able to
- add three bits, and say what sum and carry are
- build a bigger circuit out of smaller ones

## The idea

**1. Three bits to add.** In every column except the last one there can be a carry from the right. So a full adder has three inputs: A, B and **Cin** ("carry in"). Its outputs are S and **Cout** ("carry out").

![Two boxes. The half adder has the inputs A and B and the outputs S and C. The full adder has the inputs A, B and Cin and the outputs S and Cout](adders.svg)

In words: seen from outside, the full adder is a half adder with one more input. To fill in its table, count the ones in the row, and write that number in binary. The left digit is Cout, the right digit is S:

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

**2. Two steps instead of one.** How do *you* add three numbers? First two of them, then the third. The circuit can do the same, and you already have the part for it:

```mermaid
flowchart LR
    A["A"] --> H1["half adder 1"]
    B["B"] --> H1
    H1 -->|"S"| H2["half adder 2"]
    Ci["Cin"] --> H2
    H2 -->|"S"| S["S"]
    H1 -->|"C"| Q{"which gate?"}
    H2 -->|"C"| Q
    Q --> Co["Cout"]
```

In words: the first half adder adds A and B. The second one adds Cin to that sum. Each of them can give a carry. Which gate gives 1 when at least one of the two carries is 1?

**3. A circuit as a part.** In Logisim, a circuit can be used inside another one, as a box. That's called a **subcircuit**, and it's the same idea as a function in a program: build it once, give it a name, use it often.

## Demo

**Where:** Logisim-evolution (in the Start menu). **File → Open**, and choose `courses\trackA-architecture\2d_full_adder\full_adder.circ`. **Goal:** a half adder as a box.

1. **Project → Add Circuit…**, and call it `half_adder`. You see an empty drawing area.
2. Build your half adder from A2c in it. This time you place the pins yourself: two inputs, `A` and `B`, and two outputs, `S` and `C`. (The tools for input and output pins are in the toolbar above.)
3. On the left, **double-click** `main` to go back to the main circuit.
4. **Click once** on `half_adder` on the left, and then into the drawing area.

**You should see** a box with two pins on the left and two on the right. Point at a pin with the mouse to see its name. You can place a second box in the same way.

## More examples

These are about the thinking behind the circuit. Read them if you like, or start building.

**1. You've always added three things.** Calculate 58 + 67 on paper. On the right, 8 + 7 is 15: write 5, carry 1. In the next column there are three things: 5 + 6 + 1 is 12. Why is the carry never more than 1? The biggest column possible is 9 + 9 + 1, and that's 19. In binary it's the same, only with smaller digits. So one wire for the carry is always enough.

**2. The pattern of the wrong rows tells you where to look.** You try all 8 rows, and some are wrong. Don't change anything yet. Write down which ones:

| What's wrong | Where to look first |
|---|---|
| only rows with Cin = 1 | the wire from Cin, and the place where it arrives |
| Cout is 0 in all rows, and S is right | the last gate, or the wire to the pin Cout |
| S and Cout are both wrong in many rows | inside the box `half_adder`: both boxes have the same mistake |

The last one is the good and the bad side of a part that you use twice. A mistake in it shows up everywhere, but you only have to repair it once. That's true for a function in Python, too.

**3. The order doesn't matter.** You connected A to the pin Cin of your circuit, and Cin to A, by accident. Will the grader notice? No: 1 + 0 + 0 is the same as 0 + 0 + 1. The three inputs have different names, but the circuit only counts how many of them are 1.

**4. Now you.** Imagine a circuit that adds **four** bits. What's the biggest result, and how many outputs does it need?

<details><summary>Answer</summary>

The biggest result is 1 + 1 + 1 + 1, so 4. In binary that's 100, and that needs three outputs. This is why adders stop at three inputs: with three, two outputs are just enough.

</details>

## Your turn

Finish [`full_adder.circ`](full_adder.circ). Fill in the table on paper first. Then build it: with two of your boxes, or with single gates in the main circuit; the grader accepts both. Try all 8 rows with the Poke Tool, save, then check: `py check.py A2d`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the grader says that `S` is `U` | the box isn't connected, or a pin inside it isn't | double-click `half_adder`, and check that its wires reach the pins |
| Cout is wrong only for 1 + 1 + 0, or only for 1 + 0 + 1 | one of the two carries is missing | both half adders have a C, and both have to reach Cout |
| the main circuit is empty | you're looking at the other circuit | double-click `main` on the left |

If you've been at this for more than 100 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py A2d`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What do you gain when you build the full adder from two half adders, and not from single gates?

<details><summary>One good answer</summary>I already know that the half adder works, so there are fewer places for a mistake. And the drawing says what it does: add two, then add the third.</details>

## Stop point
✅ Good place to stop, or carry on with [A2e: adding whole numbers](../2e_adder4/README.md).

## Optional challenge
Your table for S has a simple rule: S is 1 when the number of ones is ... what? How would you build that with only two gates? (Not graded.)

---
← [A2c: the half adder](../2c_half_adder/README.md) · Next: **[A2e: adding whole numbers →](../2e_adder4/README.md)**
