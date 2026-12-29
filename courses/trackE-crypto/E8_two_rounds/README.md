# E8: Simplified DES: two rounds by hand

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E8: simplified DES: two rounds by hand**

**Time:** 60–90 min · **Before you start:** [E7: simplified DES: shuffles and round keys](../E7_shuffles_and_keys/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E7: where do K1 and K2 come from?
   <details><summary>Answer</summary>From the one 10-bit key: shuffle, turn both halves, and pick 8 bits. For K2, turn two more places.</details>
2. From E3: why can XOR be undone?
   <details><summary>Answer</summary>XOR with the same bits a second time gives the original back.</details>
3. From E5: what's the difference between RSA's keys and the key here?
   <details><summary>Answer</summary>RSA has two keys, one public. DES has one key, that both sides must keep secret.</details>

## Why it matters
This is the heart of the track: a complete cipher, by hand, bit by bit. AES in your phone does the same kind of steps, only bigger. After this, "encrypted" is no longer magic.

## You will be able to
- do a round of simplified DES by hand
- use a replacement box (S-box)
- explain how the same machine also decrypts

## New words
- **[S-box](../../course0-computerFoundations/GLOSSARY.md#s-box)**: a table that replaces a few bits with other bits. It's what makes a cipher hard to undo with arithmetic.

## The idea

**1. One round.** The block of 8 bits is cut into a left and a right half. The right half and the round key make 4 new bits, and those are XORed onto the left half. The right half itself doesn't change.

![One round. The right half 1010 goes through EP and becomes 01010101. XOR with K1 gives 10010001. The boxes S0 and S1 give 11 and 10. P4 gives 1011. XOR with the left half 0101 gives the new left half 1110.](round.svg)

In words: the right half is stretched to 8 bits (EP), mixed with the key (XOR), replaced by the boxes (S0 and S1), and shuffled (P4). The result is XORed onto the left half.

**2. The boxes.** Shuffles and XOR are easy to undo with a bit of arithmetic. The **S-boxes** aren't, and that's what makes the cipher strong. Each box takes 4 bits and gives back 2:

* bits **1 and 4** choose the row,
* bits **2 and 3** choose the column.

| S0 | 00 | 01 | 10 | 11 | | S1 | 00 | 01 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|
| **00** | 01 | 00 | 11 | 10 | | **00** | 00 | 01 | 10 | 11 |
| **01** | 11 | 10 | 01 | 00 | | **01** | 10 | 00 | 01 | 11 |
| **10** | 00 | 10 | 01 | 11 | | **10** | 11 | 00 | 01 | 00 |
| **11** | 11 | 01 | 11 | 10 | | **11** | 10 | 01 | 00 | 11 |

For example, S0 with 1001: bits 1 and 4 are 11, so that's the row. Bits 2 and 3 are 00, the column. The box says 11.

**3. The whole thing.** Shuffle (IP), round 1 with K1, let the halves trade places, round 2 with K2, and shuffle back (IP-1). Why trade places? Because a round only changes the left half. After the trade, the second round changes the other one.

And **decrypting is the same machine**, with K2 first and then K1. The right half was never changed, so the other side can make the same 4 bits again, and XOR takes them off. This clever design is called a *Feistel* cipher, after Horst Feistel of IBM.

**4. An example, all the way.** The block 10011100, with E7's keys K1 = 11000100 and K2 = 01000001:

| Step | How | Round 1 (K1) | Round 2 (K2) |
|---|---|---|---|
| start | IP: `2 6 3 1 4 8 5 7`; then the halves trade places | 0101 1010 | 1010 1110 |
| stretch the right half | EP: `4 1 2 3 2 3 4 1` | 01010101 | 01111101 |
| XOR with the round key | 1 where they differ | 10010001 | 00111100 |
| the boxes | S0: first 4 bits, S1: last 4 bits | 11 and 10 | 10 and 01 |
| shuffle | P4: `2 4 3 1` | 1011 | 0101 |
| XOR onto the left half | | 1110 | 1111 |

At the end, put round 2's new left half before its right half: 1111 1110. Shuffle with IP-1 (`4 1 3 5 7 2 8 6`), and you have the encrypted block: **11111101**.

## Try it

Cover the table above, and do round 1 yourself on squared paper. Then look at all the steps, and decrypt it again:

```powershell
cd courses\trackE-crypto
py by_hand.py sdes encrypt 10011100 1010001000
py by_hand.py sdes decrypt 11111101 1010001000
```

The last line of the second command should be 10011100, where you started. All the tables are in [`tables.txt`](tables.txt), so you can print them or keep them next to you.

## More examples

Optional. Each of these is one small piece of the machine, with other numbers. Pick the piece that you're unsure about.

**1. The outside pair, and the inside pair.** Look up 1101 in S0, and 0101 in S1:

| | Row: bits 1 and 4 | Column: bits 2 and 3 | The box says |
|---|---|---|---|
| S0 with **1**10**1** | 11 | 10 | 11 |
| S1 with **0**10**1** | 01 | 10 | 01 |

The typical mistake is to take the first two bits as the row. With 1101 in S0, that's row 11 and column 01, and the box says 01: wrong, and everything after it is wrong too.

**2. XOR takes off what it put on.** This is why decrypting works. The left half is 0011, and the round made the 4 bits 0110:

> encrypt: 0011 XOR 0110 = 0101
>
> decrypt: 0101 XOR 0110 = 0011

For this, the reader needs the same 4 bits again. They come from the right half and the round key, and the reader has both. Nobody has to go backwards through a box.

**3. One bit changes a lot.** We take the block from part 4 with the same key, and change only its last bit:

| Block | Encrypted |
|---|---|
| 10011100 | 11111101 |
| 1001110**1** | 00111111 |

One bit is new at the top, and three of the eight are new in the result. With XOR alone (E3), it would be exactly one. The boxes and the rounds spread every change. With the 16 rounds of real DES, about half of all bits change, wherever you begin.

```powershell
py by_hand.py sdes encrypt 10011101 1010001000
```

**4. Now you: one round.** The left half is 0011, the right half is 0011 too, and the round key is 10100101. Do EP, XOR, the boxes, P4, and the last XOR.

<details><summary>Answer</summary>

EP: 10010110. XOR with the round key: 00110011. S0 with 0011 is row 01, column 01: 10. S1 with 0011 is row 01, column 01: 00. P4 of 1000 is 0001. And 0011 XOR 0001 = <strong>0010</strong>, the new left half. The right half stays 0011.

</details>

## Your turn

Now your own block, with the round keys you made in E7. Write every step in [`worksheet.txt`](worksheet.txt). You can stop halfway and come back: the grader checks each step by itself.

Save, then check from the main course folder: `py check.py E8`. If more than one step is wrong, **fix the first one first**. The later ones are built on it.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the box gives something strange | you took bits 1 and 2 for the row | the row is the *outside* pair (1 and 4), the column is the *inside* pair (2 and 3) |
| round 1 is right, and round 2 isn't | the halves didn't trade places | the old right half goes to the left, unchanged |
| EP on all 8 bits | EP only takes the right half | 4 bits in, 8 bits out: every bit is used twice |
| everything after one step is wrong | that's normal | fix the first wrong step, then do the later ones again |

## Explain it back
How can you decrypt, when the boxes can't be undone?

<details><summary>One good answer</summary>You never have to undo them. The right half is still there, so you make the same 4 bits again with the same round key, and XOR takes them off the left half.</details>

## Stop point
✅ Good place to stop, or carry on with [E9: why DES died, and what came after](../E9_why_des_died/README.md).

## Optional challenge
Change only one bit of the block, and encrypt it again with the workbench. How many bits of the result change? (Not graded.)

---
← [E7: simplified DES: shuffles and round keys](../E7_shuffles_and_keys/README.md) · Next: **[E9: why DES died, and what came after →](../E9_why_des_died/README.md)**
