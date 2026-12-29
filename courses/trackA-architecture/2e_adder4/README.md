# A2e: Adding whole numbers

[README](../../../README.md) › [Courses](../../README.md) › [trackA](../README.md) › **A2e: adding whole numbers**

**Time:** 45–75 min · **Before you start:** [A2d: the full adder](../2d_full_adder/README.md)

**Ready?** Can you use a circuit as a box in another circuit? If not, do the demo in [A2d](../2d_full_adder/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From A2d: what is Cin?
   <details><summary>Answer</summary>Carry in: the bit that comes from the column on the right.</details>
2. From A2c: why is a half adder enough for the last column?
   <details><summary>Answer</summary>Nothing is to the right of it, so no carry can come in.</details>
3. From 1c: what's the difference between a relative and an absolute path?
   <details><summary>Answer</summary>A relative path starts in the current folder, an absolute one at the drive.</details>

## Why it matters
In 1996, the rocket Ariane 5 broke apart 40 seconds after its start. A number had become too big for the 16 bits that it had to fit into. In this lesson you see where that comes from.

## You will be able to
- build an adder for numbers of any length
- split a thick wire into single bits, and join it again
- explain what an overflow is

## New words
- **[overflow](../../course0-computerFoundations/GLOSSARY.md#overflow)**: a result that needs more bits than there are.

## The idea

**1. One full adder for each column.** Every carry goes to the next one on the left:

![Four full adders in a row. Each gets two bits from above and gives one sum bit below. The carry goes from right to left, from Cin to Cout](ripple.svg)

In words: the adder on the right gets A0, B0 and Cin, the lowest bits. Its carry goes to its left neighbour, and so on, until the last one gives Cout. Each one has to wait for the carry of the one before. The carry "ripples" through like a wave, so this is called a **ripple-carry adder**.

**2. Thick wires.** In the file, `A`, `B` and `S` are one wire of 4 bits each. A **Splitter** (in the folder *Wiring*) takes such a wire apart, or puts it together. It has one thick end and several thin ends:

| Setting | For this lesson | It means |
|---|---|---|
| **Bit Width In** | 4 | how many bits the thick wire has |
| **Fan Out** | 4 | how many thin ends there are |

Each thin end has the number of its bit next to it. Bit 0 is the lowest one, on the right when you write the number. For `S` you use a splitter the other way round: four thin wires go in, and one thick wire comes out.

**3. When there's no room.** S has 4 bits, so the biggest number is 1111, and that's 15. What's 15 + 1? On paper it's 10000, with five digits. The fifth one doesn't fit into S. It comes out at Cout, and S shows 0000. That's an **overflow**. If nobody looks at Cout, 15 + 1 is 0.

Real computers have 32 or 64 bits, but the problem is the same. Attackers love it: a length that "wraps around" to a small number makes a program reserve too little memory. You'll meet the result in trackB.

## Demo

**Where:** Logisim-evolution (in the Start menu). **File → Open**, and choose `courses\trackA-architecture\2e_adder4\adder4.circ`. **Goal:** see one splitter work.

1. In the folder **Wiring**, click **Splitter**. Before you place it, set **Fan Out** to 4 and **Bit Width In** to 4 in the table at the bottom left.
2. Place it to the right of the pin `A`, and connect the thick end to the pin.
3. With the **Poke Tool**, click on the single digits of `A`.

**You should see** the four thin ends change color, one for each digit. Find out which end belongs to the rightmost digit: that's bit 0.

## More examples

Four small cases about bit numbers and overflow. They're optional.

**1. Which bit is which?** The number 0110 (6) on the thick wire, taken apart by a splitter:

| bit 3 | bit 2 | bit 1 | bit 0 |
|---|---|---|---|
| 0 | 1 | 1 | 0 |

6 is a bad test number: read backwards, it's also 0110. If your wires are in the wrong order, you won't notice. Test with 0011 (3). When the order is wrong, that becomes 1100, so 12 instead of 3.

**2. Nothing is lost, if you look at Cout.** 1001 + 1010 is 9 + 10 = 19. That's too big for four bits. S shows 0011, so 3, and Cout is 1. This fifth place is worth 16, and 16 + 3 is 19. The result is only wrong for somebody who looks at S alone.

**3. How attackers use it.** A program gets two pieces of data, one with 200 bytes and one with 100. It keeps the length of both together in 8 bits, so there's only room for 0 to 255. Python has no such limit, but `% 256` shows what's left in 8 bits:

```python
first = 200
second = 100
room = (first + second) % 256
print("needed:", first + second)
print("reserved:", room)
```

```text
needed: 300
reserved: 44
```

The program reserves 44 bytes, and then copies 300 into them. The other 256 land on something else.

**4. Now you.** Your adder has no light for Cout. You add 1011 and 0110, and S shows 0001. Can you see from S alone that something went wrong?

<details><summary>Answer</summary>

Yes. If you add something to 11, the result can't be smaller than 11. S is 1, so there was an overflow (11 + 6 is 17, and 17 - 16 is 1). Careful programs check in exactly this way: is the sum smaller than one of the numbers?

</details>

## Your turn

Finish [`adder4.circ`](adder4.circ).

1. **Project → Add Circuit…**, call it `full_adder`, and build your full adder from A2d in it, with all its pins.
2. In `main`, place it four times.
3. Connect the splitters for `A` and `B`, then the carries from one box to the next, then the splitter for `S`.
4. Try something that you can calculate: 5 + 3, then 15 + 1.

Save, then check: `py check.py A2e`. The grader tries all 512 combinations.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| an orange wire, or "Incompatible widths" | a thick wire ends at a thin one | go through a splitter, with **Bit Width In** 4 |
| 1 + 0 gives 8 | the bits are in the wrong order | bit 0 of A, bit 0 of B and bit 0 of S belong to the same full adder |
| small numbers work, bigger ones don't | a carry is missing | connect each Cout to the Cin of the box for the next higher bit |
| `U` in S | the splitter of S isn't connected everywhere | all four thin ends need a wire |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py A2e`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A program counts visitors in 8 bits. What happens at visitor number 256?

<details><summary>One good answer</summary>The biggest number in 8 bits is 255. One more needs a ninth bit, and there's no room for it. So the counter goes back to 0: an overflow.</details>

## Stop point
✅ Good place to stop, or carry on with [A2f: numbers in bits](../2f_numbers/README.md).

## Optional challenge
Set Cin to 1, A to 0111 and B to 1100. What do you expect? You'll understand in A2h what this has to do with subtracting. (Not graded.)

---
← [A2d: the full adder](../2d_full_adder/README.md) · Next: **[A2f: numbers in bits →](../2f_numbers/README.md)**
