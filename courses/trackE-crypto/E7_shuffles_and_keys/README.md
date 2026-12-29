# E7: Simplified DES: shuffles and round keys

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E7: simplified DES: shuffles and round keys**

**Time:** 35–50 min · **Before you start:** [E6: RSA: use it, then break it](../E6_rsa_use_and_break/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E6: why is textbook RSA not safe, even with huge primes?
   <details><summary>Answer</summary>The same message always gives the same result, so an attacker can encrypt guesses and compare. Real RSA adds random padding.</details>
2. From E3: 1010 XOR 0110?
   <details><summary>Answer</summary>1100: a 1 where they differ.</details>
3. From E2: what should a good cipher hide, besides the letters?
   <details><summary>Answer</summary>The patterns: how often each letter appears.</details>

## Why it matters
RSA is slow, so it's only used to share a key. The real work, encrypting your film or your bank page, is done by a block cipher. You're going to do one by hand, and this lesson makes the keys for it.

## You will be able to
- shuffle a row of bits with a table
- make two round keys from one key
- explain what a block cipher is

## New words
- **[block cipher](../../course0-computerFoundations/GLOSSARY.md#block-cipher)**: a cipher that cuts the data into pieces of the same size, and encrypts them one by one.
- **[round](../../course0-computerFoundations/GLOSSARY.md#round)**: a small set of steps that a cipher repeats, each time with another key.
- **[DES](../../course0-computerFoundations/GLOSSARY.md#des)**: a famous block cipher from 1977. It's no longer safe.

## The idea

**1. Blocks and rounds.** A **block cipher** cuts the data into blocks of the same size, and scrambles each block with the key. It does that in **rounds**: a few simple steps, repeated. One round hides little. Many rounds hide everything, like shuffling a deck of cards more than once.

**DES** was the standard block cipher for more than 20 years. Real DES has blocks of 64 bits, a key of 56 bits, and 16 rounds. We use **simplified DES**, made for teaching (by Edward Schaefer, in 1996): blocks of **8** bits, a key of **10** bits, and **2** rounds. It has the same parts, and fits on one sheet of paper.

```mermaid
flowchart LR
    K["key<br>10 bits"] --> S["shuffle, turn,<br>shuffle"]
    S --> K1["K1<br>8 bits"]
    S --> K2["K2<br>8 bits"]
    B["block<br>8 bits"] --> R1["round 1"] --> R2["round 2"] --> C["encrypted block<br>8 bits"]
    K1 --> R1
    K2 --> R2
```

In words: the key is turned into two **round keys**, K1 and K2. The block goes through two rounds, and each round uses its own key. This lesson makes the round keys, and E8 does the rounds.

**2. A shuffle is a list of places.** The table **P10** is `3 5 2 7 4 10 1 9 8 6`. It says: the first new bit is the old bit number 3, the second one is old number 5, and so on. (We count places from 1, on the left.)

![The key 1010001000 on top, and the shuffled key 1001001000 below it. Lines show where every bit goes. The line from place 3 to place 1 is orange.](shuffle.svg)

In words: the key 1010001000 becomes 1001001000. The orange line is the first step: old place 3 goes to new place 1.

A shuffle hides nothing by itself, because all the bits are still there. Its job is to spread them, so that the next step mixes bits that were far apart.

**3. The two round keys.** Follow along with the key 1010001000:

| Step | What you do | Result |
|---|---|---|
| 1 | shuffle with P10: `3 5 2 7 4 10 1 9 8 6` | 10010 01000 |
| 2 | cut into two halves of 5, and turn each half **1** place to the left | 00101 10000 |
| 3 | shuffle with P8: `6 3 7 4 8 5 10 9`. That's **K1** | **11000100** |
| 4 | go back to step 2's result, and turn each half **2** more places | 10100 00010 |
| 5 | shuffle with P8 again. That's **K2** | **01000001** |

*Turning left* means: the first bit goes to the end, and the others move up. 10010 becomes 00101. It's a clock again (E1).

P8 takes only 8 of the 10 bits: places 1 and 2 are left out.

## Try it

Do the table above yourself, on paper with squares: one bit in each square. Then compare:

```powershell
cd courses\trackE-crypto
py by_hand.py sdes encrypt 10011100 1010001000
py by_hand.py practice sdes
```

For now, only look at the first three lines of the first command: the key, K1 and K2. The rest is E8.

## More examples

Optional. Take squared paper: these are about the places where a pencil usually slips.

**1. There and back.** The table 4 1 5 2 3 on the word LEMON: the 4th letter is O, the 1st is L, the 5th is N, then E and M. So **OLNEM**.

Which table brings it back? Ask for each old place where it went. The L (place 1) is now at place 2, the E (2) at 4, the M (3) at 5, the O (4) at 1, and the N (5) at 3. So the table is 2 4 5 1 3, and OLNEM becomes LEMON. A shuffle can always be undone. That's exactly what IP and IP-1 do in E8.

**2. Two halves, not one row.** After P10, you have 11010 00111. Turn 1 to the left:

| | Result |
|---|---|
| right: each half by itself | 10101 01110 |
| wrong: all ten as one row | 10100 01111 |

In the wrong row, the first bit wandered over into the other half. Draw a thick line in the middle, and no bit may cross it.

**3. A weak key.** Take the key 1111111111. Shuffle it, turn it, shuffle it: it stays the same. K1 = 11111111, and K2 = 11111111. All the work of making round keys was for nothing, because both rounds do the same. Real DES has a few of these *weak keys* too, and programs that make DES keys should leave them out.

**4. Now you.** The key is 0000000001: a single 1, at place 10. Follow it through the steps. Where is it in K1, and where in K2?

<details><summary>Answer</summary>

P10 brings place 10 to place 6: 00000 10000. Turned by 1, it goes from the start of its half to the end: 00000 00001, so place 10. P8 has the 10 in its 7th place: K1 = <strong>00000010</strong>. Turned by 2 more: 00000 00100, so place 8. P8 has the 8 in its 5th place: K2 = <strong>00001000</strong>. It's one bit of the key, and it sits somewhere else in each round. To compare, look at the first three lines of:

```powershell
py by_hand.py sdes encrypt 00000000 0000000001
```

</details>

## Your turn

Open [`answers.txt`](answers.txt) and answer every question. Use paper first, and the workbench to find a mistake. Save, then check from the main course folder: `py check.py E7`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the shuffled row is right, but in the wrong order | you *sent* bit 1 to place 3 | read the table the other way: the new first bit *comes from* place 3 |
| the halves got mixed while turning | you turned all 10 bits as one row | cut in two first; a bit never leaves its half |
| K1 is right, but K2 isn't | you turned K1, or started again at step 1 | step 4 starts from the result of step 2 |

## Explain it back
Why does a cipher use a different key in each round?

<details><summary>One good answer</summary>So that the rounds don't all do the same thing. If they did, an attacker who understands one round understands them all.</details>

## Stop point
✅ Good place to stop, or carry on with [E8: simplified DES: two rounds by hand](../E8_two_rounds/README.md).

## Optional challenge
Find a 10-bit key for which K1 and K2 are the same. Why would that be a bad key? (Not graded.)

---
← [E6: RSA: use it, then break it](../E6_rsa_use_and_break/README.md) · Next: **[E8: simplified DES: two rounds by hand →](../E8_two_rounds/README.md)**
