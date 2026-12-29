# A2f: Numbers in bits

[README](../../../README.md) › [Courses](../../README.md) › [trackA](../README.md) › **A2f: numbers in bits**

**Time:** 45–70 min · **Before you start:** [course3](../../course3-securityFoundations/README.md). (Parts 1 and 2 are easier if you know [A2c](../2c_half_adder/README.md).)

**Ready?** Can you open a file in VS Code, change it and save it? If not, see [Your editor](../../../guide/EDITOR.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3f: a letter becomes a number with a table that everybody knows. Is that encryption?
   <details><summary>Answer</summary>No, it's encoding: there is no key and no secret.</details>
2. From 0b: what tells you what's really in a file, the name or the content?
   <details><summary>Answer</summary>The content. The extension is only part of the name.</details>
3. From 2b: what makes a private IP address special?
   <details><summary>Answer</summary>It only works inside the local network.</details>

## Why it matters
A hash, a memory address, a color on a web page, a strange error like `0xC0000005`: all of them are written in hex. And every program is, at the bottom, a list of such numbers.

## You will be able to
- read binary and hex numbers
- write a negative number in two's complement
- read and write one LC-3 instruction as a number

## New words
- **[binary](../../course0-computerFoundations/GLOSSARY.md#binary)**: numbers with only the digits 0 and 1.
- **[hexadecimal (hex)](../../course0-computerFoundations/GLOSSARY.md#hexadecimal-hex)**: numbers with 16 digits, 0 to 9 and A to F. One hex digit is four bits.
- **[two's complement](../../course0-computerFoundations/GLOSSARY.md#twos-complement)**: the usual way to write negative numbers in bits.

## The idea

**1. Binary places.** In our normal numbers, the places are worth 1, 10, 100. In binary they're worth 1, 2, 4, 8: each one is twice the one on its right. So 0101 is 4 + 1, and that's 5.

| 8 | 4 | 2 | 1 | |
|---|---|---|---|---|
| 0 | 1 | 0 | 1 | 4 + 1 = **5** |
| 1 | 1 | 0 | 0 | 8 + 4 = **12** |

**2. Hex is short for binary.** Long rows of bits are hard to read, so we put them into groups of four. Each group is one digit. Four bits can be 0 to 15, so we need 16 digits: after 9 come the letters.

| bits | hex | | bits | hex | | bits | hex | | bits | hex |
|---|---|---|---|---|---|---|---|---|---|---|
| 0000 | 0 | | 0100 | 4 | | 1000 | 8 | | 1100 | C (12) |
| 0001 | 1 | | 0101 | 5 | | 1001 | 9 | | 1101 | D (13) |
| 0010 | 2 | | 0110 | 6 | | 1010 | A (10) | | 1110 | E (14) |
| 0011 | 3 | | 0111 | 7 | | 1011 | B (11) | | 1111 | F (15) |

So 0101 1100 is x5C. The other way, the places in hex are worth 1, 16, 256, 4096: x5C is 5 × 16 + 12, and that's 92. (LC-3 writes `x5C`. Python and most other tools write `0x5C`.)

**3. Negative numbers: two's complement.** There's no minus sign in a wire. So half of the patterns are used for the negative numbers:

![A wheel with all sixteen 4-bit numbers. 0000 is at the top, 0 to 7 go clockwise on the right side, -8 is at the bottom, and -1 is left of 0000. Five of the negative numbers are question marks](wheel.svg)

In words: go clockwise, and each step is +1. One step *back* from 0000 is 1111, so 1111 is -1, and 1110 is -2. A number that starts with 1 is negative. Fill in the question marks yourself.

To make a number negative without the wheel: **turn every bit around, and add 1**. For 2: 0010, turned around 1101, plus 1 is 1110. That's -2. It works for any length: with 8 bits, 2 is 00000010, and -2 is 11111110.

With 4 bits, there's room for -8 to 7. With 5 bits, there are 32 patterns: half of them are negative, and the other half is 0 and the positive ones.

**4. An instruction is a number too.** The [LC-3](../README.md#what-is-the-lc-3) is the small teaching computer that you'll program from the next lesson on. A program for it is a list of 16-bit numbers. This is how `ADD R4, R1, #7` becomes one of them:

![The 16 bits in five groups: 0001 for ADD, 100 for the target R4, 001 for the first register R1, a 1 that says a number follows, and 00111 for the number 7. Together that's x1867](instruction.svg)

In words: the first 4 bits say which instruction it is. Then 3 bits for the register that gets the result, and 3 bits for the first register to calculate with. Then a 1, and a number in 5 bits. In groups of four, you can read it in hex: x1867.

| Instruction | First 4 bits | The rest |
|---|---|---|
| `ADD` | 0001 | target (3), first register (3), then 1 and a number (5), or 000 and a second register (3) |
| `AND` | 0101 | the same |
| `NOT` | 1001 | target (3), register (3), 111111 |

The number in the last 5 bits is in two's complement, so it can be negative: x16FF is 0001 011 011 1 11111, and that's `ADD R3, R3, #-1`.

## Demo

**Where:** the main course folder. **Goal:** check a number that you worked out on paper.

```powershell
py -c "print(0b01011100, hex(92), int('5C', 16))"
```

**You should see** `92 0x5c 92`. `0b` in front means binary, and `0x` means hex. Change the numbers and try your own.

## More examples

Number systems need practice more than explanation. Take the ones you need, on paper.

**1. From a normal number to bits.** Take away the biggest place that fits, again and again. Here with 150, and the places 128, 64, 32, 16, 8, 4, 2, 1:

| left over | biggest place that fits | then left |
|---|---|---|
| 150 | 128 | 22 |
| 22 | 16 | 6 |
| 6 | 4 | 2 |
| 2 | 2 | 0 |

So 128, 16, 4 and 2 get a 1, and the others a 0: 1001 0110. In hex that's x96. Python agrees:

```python
print(f"{150:08b}")
print(hex(150))
```

```text
10010110
0x96
```

(`:08b` means: in binary, with 8 places, filled up with zeros.)

**2. Seven bits, and the groups.** What's 1110101 in hex? If you start on the left, you get 1110 and 101, so "xE5". That's wrong. Start on the **right**: 0101, and then 111, filled up to 0111. So it's x75.

**3. The same bits can be two numbers.** What's 11110100? If it's a number without a sign, it's 244. If it's two's complement, it starts with 1, so it's negative. Which one? Turn it around: 00001011. Add 1: 00001100, and that's 12. So it's -12. Nothing in the bits tells you which one is meant. The program has to know. Programs that mix this up have had serious security holes.

**4. Now you.** You find the word x1DA9 in a program for the LC-3. Which instruction is it? Write the bits first, then use the table of part 4.

<details><summary>Answer</summary>

<code>ADD R6, R6, #9</code>. The bits are 0001 1101 1010 1001. In the groups of an instruction: 0001 is ADD, 110 is R6 (the target), 110 is R6 again, then a 1 (a number follows), and 01001 is 9.

</details>

## Your turn

Open [`numbers_quiz.py`](numbers_quiz.py), and answer the 11 questions: put your answer in place of each `FILLMEIN`. Do them on paper first, then check yourself with Python. When you're done, delete the line `FILLMEIN = None`. Save, then check: `py check.py A2f`.

Numbers are written without quotes (`12`), and text in quotes (`"x1F"`).

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `NameError: name 'x3000' is not defined` | a hex answer without quotes | write `"x3000"`, with quotes |
| a hex number has one digit too few | you grouped the bits from the left | start on the right, and fill up the left group with zeros |
| a negative number is off by one | you turned the bits around, but didn't add 1 | turn around, *then* add 1 |
| `SyntaxError` | a quote or a number is missing | VS Code underlines the place |

If you've been at this for more than 140 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why do people write memory addresses and hashes in hex, and not in our normal numbers?

<details><summary>One good answer</summary>One hex digit is exactly four bits. So you can see the bits in it, group by group, and it's four times shorter than binary. A normal number doesn't show the bits at all.</details>

## Stop point
✅ Good place to stop, or carry on with [A2g: your first LC-3 program](../2g_add/README.md).

## Optional challenge
The text on your screen is made of numbers too. Try `py -c "print(hex(ord('M')), chr(0x69))"`. (Not graded.)

---
← [A2e: adding whole numbers](../2e_adder4/README.md) · Next: **[A2g: your first LC-3 program →](../2g_add/README.md)**
