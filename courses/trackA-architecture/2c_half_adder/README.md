# A2c: The half adder

[README](../../../README.md) › [Courses](../../README.md) › [trackA](../README.md) › **A2c: the half adder**

**Time:** 20–35 min · **Before you start:** [A2a: logic gates](../2a_gates/README.md)

**Ready?** Can you find a gate in the table of [A2a](../2a_gates/README.md) when you only have its output column? If not, look at that table again first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From A2a: how many rows does a truth table with 3 inputs have?
   <details><summary>Answer</summary>8: every new input doubles the number.</details>
2. From 3a: what do the three letters of CIA stand for?
   <details><summary>Answer</summary>Confidentiality, integrity and availability.</details>

## Why it matters
Until now, gates only answered yes or no. Now two of them do something that looks like thinking: they add.

## You will be able to
- add two binary numbers on paper
- say what sum and carry are
- find the gates for a circuit in its truth table

## New words
- **[binary](../../course0-computerFoundations/GLOSSARY.md#binary)**: numbers with only the digits 0 and 1.
- **[carry](../../course0-computerFoundations/GLOSSARY.md#carry)**: what you take along to the next column when the sum has two digits.

## The idea

**1. Adding in binary** goes like on paper, column by column, from the right. In our normal numbers, 7 + 5 is 12: you write 2 and carry 1. In binary there are only the digits 0 and 1, so it happens much sooner: 1 + 1 is `10`. Write 0, carry 1.

![0110 plus 0011 in columns, with the carries on top. The last column has two numbers, and the others have three because of the carry](columns.svg)

In words: 6 + 3. From the right: 0 + 1 is 1. Then 1 + 1 is `10`: write 0, carry 1. Then 1 + 0 and the carry: again `10`. Then only the carry is left. The result is 1001, and that's 9.

**2. The half adder** does the last column: it adds two bits. It has two outputs. **S** (sum) is the bit that you write down. **C** (carry) is the bit that goes to the next column. It's only *half* an adder, because it can't take a carry from the right. The other columns need that, and that's A2d.

**3. The table first, then the circuit.** This is how circuits are really made: write down what should come out, then look for gates that do it. Copy this on paper, and fill in the rest:

| A | B | A + B | C | S |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | ? | ? |
| 1 | 0 | 1 | ? | ? |
| 1 | 1 | 2, in binary `10` | ? | ? |

Now cover everything except one output column, and compare it with the table of the six gates in [A2a](../2a_gates/README.md). You'll find both columns there.

## Demo

**Where:** paper. **Goal:** add 0101 and 0001 (5 + 1).

Write them below each other. From the right: 1 + 1 is `10`, so write 0 and carry 1. Then 0 + 0 and the carry is 1. Then 1. Then 0.

**You should see** 0110. Check it: 4 + 2 is 6.

## More examples

Do these on paper, or skip them if the columns are clear.

**1. One carry in the middle.** 1010 + 0011 is 10 + 3:

```
carries    0 1 0
         1 0 1 0
       + 0 0 1 1
         -------
         1 1 0 1
```

From the right: 0 + 1 is 1, and nothing is carried. Then 1 + 1 is `10`: write 0, carry 1. Then 0 + 0 and the carry is 1. Then 1 + 0 is 1. Check: 8 + 4 + 1 is 13.

**2. The numbers don't have the same length.** What's 1101 + 10? Write them so that they end at the same place **on the right**. If you line them up on the left, you add 10 as if it were 1000:

| | lined up on the left (wrong) | lined up on the right |
|---|---|---|
| first number | `1101` | `1101` |
| second number | `10` + two empty places | two empty places + `10` |
| what you really add | 13 + 8 = 21 | 13 + 2 = 15, so `1111` |

It helps to fill up the short one with zeros: 0010. The same mistake happens with our normal numbers, in a column of prices for example.

**3. A forgotten carry.** Somebody calculates 0110 + 0110, and gets 0000: "1 + 1 is 0, and 1 + 1 is 0". But 6 + 6 can't be 0. The first 1 + 1 gives 0 and a carry, and this carry goes into the next column. Always do a quick check with normal numbers. The right result is 1100, and that's 12.

**4. Now you.** What's 1001 + 0101? Check it with normal numbers, too.

<details><summary>Answer</summary>

1110. From the right: 1 + 1 is `10`, write 0 and carry 1. Then 0 + 0 and the carry is 1. Then 0 + 1 is 1. Then 1 + 0 is 1. Check: 9 + 5 is 14, and 8 + 4 + 2 is 14.

</details>

## Your turn

Build it in [`half_adder.circ`](half_adder.circ), with the outputs `S` and `C`. Use any gates, but not Logisim's own Adder: the grader refuses it. Save, then check: `py check.py A2c`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| S and C are swapped | in the table, C stands on the left, because it's the bigger place | S is the bit that you write down |
| S is 1 for 1 + 1 | you took an OR | is S really 1 in the last row of your table? |
| `isn't allowed here; build it from gates` | you used the built-in Adder | delete it, and use gates |

If you've been at this for more than 70 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py A2c`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does a half adder need two outputs, although it adds only two bits?

<details><summary>One good answer</summary>1 + 1 is 2, and in binary that's 10: two digits. So there's one output for the digit that you write down, and one for the digit that you carry.</details>

## Stop point
✅ Good place to stop, or carry on with [A2d: the full adder](../2d_full_adder/README.md).

## Optional challenge
Add 1111 and 0001 on paper. How many digits does the result need? (Not graded.)

---
← [A2b: everything from NAND](../2b_nand_only/README.md) · Next: **[A2d: the full adder →](../2d_full_adder/README.md)**
