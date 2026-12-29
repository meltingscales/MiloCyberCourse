# A2b: Everything from NAND

[README](../../../README.md) › [Courses](../../README.md) › [trackA](../README.md) › **A2b: everything from NAND**

**Time:** 45–75 min · **Before you start:** [A2a: logic gates](../2a_gates/README.md)

**Ready?** Can you write the truth table of NAND without looking? If not, reread [A2a](../2a_gates/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From A2a: when does XOR give 1?
   <details><summary>Answer</summary>When its two inputs are different.</details>
2. From 0f: what are the four kinds of problem behind most beginner errors?
   <details><summary>Answer</summary>Setup, folder (wrong place), typo, and permission.</details>

## Why it matters
The memory in a USB stick is called "NAND flash", after the gate. One kind of part, made billions of times, and everything else is a question of how you connect it.

## You will be able to
- work out the truth table of several gates behind each other
- show that two circuits do the same job
- build every gate from one single kind

## The idea

**1. Gates behind gates.** When the output of one gate goes into the next one, give the wire between them a name, and its own column in the table:

![A and B go into an AND gate. Its output, the wire m, goes into a NOT gate. One NAND gate does the same.](combine.svg)

| A | B | m = A AND B | out = NOT m |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

In words: first fill in the column m, row by row. Then turn each m around for the column out.

**2. The same table means the same job.** The last column above is the same as the column NAND in A2a. So the two circuits do the same, whatever is inside. That's how you prove it: compare the tables. And that's why NAND is called **universal**: with enough NAND gates, you can make a circuit with *any* table. A factory needs only one kind of part.

**3. An example with another gate.** NOR is universal too. This is an AND, built only from NOR gates:

![A goes into both inputs of a NOR gate, and B into both inputs of another one. The two results go into a third NOR gate.](and-from-nor.svg)

| A | B | not A | not B | NOR of these two |
|---|---|---|---|---|
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 1 |

In words: when both inputs of a NOR are the same wire, it works like a NOT. So the first two gates turn A and B around. The third one gives 1 only when both of these are 0, and that's when A and B are both 1. The last column is AND.

**4. Build on what you have.** You don't start from nothing each time. Once you have a NOT, you can use it for the next gate. A good order here: `NOT_A`, `AND`, `OR`, `NOR`, `XOR`.

## Demo

**Where:** paper. **Goal:** one circuit, one table, before you touch Logisim.

Take a NAND gate, and connect A to *both* inputs. A has two possible values, so the table has two rows. Look them up in the NAND column of A2a: which rows have the same value at both inputs?

**You should see** a table that you know. That's your first output.

## More examples

You can skip this. It's more practice with tables that have a column in the middle.

**1. "A, but not B".** The backup runs when it's night (A), but not when somebody is working (B). First turn B around, then use AND:

| A | B | m = NOT B | out = A AND m |
|---|---|---|---|
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |

Fill in m completely, before you begin with out. If you do both in your head at the same time, mistakes creep in.

**2. Three right rows aren't enough.** You built an OR, and you test it with 0 0, then 0 1, then 1 0. All three are right. Is it an OR? Compare it with XOR:

| A | B | OR | XOR |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | **0** |

Only the last row tells them apart. Two circuits do the same job when *all* rows are the same, so always try all of them. It's the same with software: the case that nobody tested is the one that breaks.

**3. Now you.** A and B go into an OR gate, and its output is the wire m. Then A and m go into an AND gate. Make the table with the columns A, B, m and out. What does this circuit really do?

<details><summary>Answer</summary>

| A | B | m = A OR B | out = A AND m |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 |

The column out is the same as the column A. So the two gates do nothing: one wire from A would be enough. Programs that design chips look for such places, and throw the gates away.

</details>

## Your turn

Finish [`nand_only.circ`](nand_only.circ): `NOT_A`, `AND`, `OR`, `NOR` and `XOR`, with **NAND gates only**. The grader refuses any other gate.

Three questions that help, one for each of the harder ones:
* `AND`: NAND is an AND that was turned around. What if you turn it around again?
* `OR`: when is OR 0? What happens if you turn A and B around *first*, as in the example?
* `XOR`: say it in words with gates that you have: "at least one of them, but not both".

Draw it on paper first, with a name for each wire between two gates. Save, then check: `py check.py A2b`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `only NAND Gate allowed here` | there's another gate in the file, maybe one that you forgot at the side | select it with the Edit Tool, and press Delete |
| one output is wrong in only one row | the idea is right, one wire isn't | set A and B to that row with the Poke Tool, and follow the colors from left to right |
| too many crossing wires | normal from the third output on | leave more space, or build each output in its own area with its own wires from A and B |
| `U`, or blue wires | an input of a gate is open | both inputs of each NAND need a wire |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py A2b`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How do you prove to somebody that your OR, made of NAND gates, really is an OR?

<details><summary>One good answer</summary>I write its truth table, with a column for each wire in between, and compare the last column with the table of OR. If all four rows are the same, it does the same job.</details>

## Stop point
✅ Good place to stop, or carry on with [A2c: the half adder](../2c_half_adder/README.md).

## Optional challenge
XOR works with only four NAND gates. Can you find it? One of them gets A and B, and its output is used twice. (Not graded.)

---
← [A2a: logic gates](../2a_gates/README.md) · Next: **[A2c: the half adder →](../2c_half_adder/README.md)**
