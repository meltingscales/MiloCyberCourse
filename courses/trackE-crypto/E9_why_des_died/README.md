# E9: Why DES died, and what came after

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E9: why DES died, and what came after**

**Time:** 30–45 min · **Before you start:** [E8: simplified DES: two rounds by hand](../E8_two_rounds/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E8: what do the S-boxes add?
   <details><summary>Answer</summary>A replacement that can't be undone with simple arithmetic. Shuffles and XOR alone would be easy to undo.</details>
2. From E6: why did FREAK work in 2015?
   <details><summary>Answer</summary>Weak keys of 512 bits were still switched on in many servers, and a key like that can be factored.</details>
3. From 3g: how does an attacker find a password from a hash?
   <details><summary>Answer</summary>By guessing: hash one guess after the other, and compare.</details>

## Why it matters
DES was designed by experts, and nobody found a big hole in it. It still died, because its key was too short. If you know why, you can judge any "strong encryption" claim you'll ever read.

## You will be able to
- calculate how many keys a key length gives
- explain what ended DES
- say why nobody should make their own encryption

## New words
- **[AES](../../course0-computerFoundations/GLOSSARY.md#aes)**: the block cipher that almost everything uses today.

## The idea

**1. Every bit doubles the work.** A key of 1 bit can be 0 or 1: two keys. With 2 bits there are four, with 3 bits eight. Our 10 bits give 1,024 keys, and a computer tries those before you can blink.

**2. 56 bits were not enough.** DES has a key of 56 bits. That's 72,057,594,037,927,936 keys: 72 million billion. In 1977, some experts already said it was too few. In 1998, a group for digital rights, the EFF, built a machine called **Deep Crack** for less than 250,000 dollars. It found a DES key in less than three days, just by trying.

![Three bars for the number of keys. Simplified DES, with 10 bits, has a number of 4 digits. DES, with 56 bits, has 17 digits. AES, with 128 bits, has 39 digits.](key-lengths.svg)

In words: the bars show how many *digits* the number of keys has. AES's bar is only a bit more than twice as long as the one for DES, but every digit means ten times as many keys.

What does that mean in time? Suppose a computer tries a million million keys per second:

| Cipher | Key | Trying them all takes |
|---|---|---|
| simplified DES | 10 bits | no time at all |
| DES | 56 bits | 20 hours |
| AES | 128 bits | 10 million million million years |

**3. What came after.** First people used DES three times in a row: **3DES** (say "triple DES"). It was safe enough for a while, but slow, and E10 shows its other problem.
Then the American standards office held an open competition. Teams from all over the world sent in a cipher, and everybody tried to break the others' for years. The winner came from two Belgians, Joan Daemen and Vincent Rijmen. Since 2001 it's called **AES**. It has blocks of 128 bits, keys of 128, 192 or 256 bits, and 10 rounds or more. You know its steps: replace with a box, shuffle, mix, and XOR with a round key.

```mermaid
flowchart LR
    D["1977<br>DES<br>56 bits"] --> C["1998<br>Deep Crack finds<br>a key in days"] --> T["3DES<br>for a while"] --> A["2001<br>AES<br>128 bits or more"]
```

In words: DES became the standard in 1977 and was beaten by a machine in 1998. 3DES filled the gap, and AES has been the standard since 2001.

**4. Secret methods aren't stronger.** Everybody may know how AES works. Only the *key* is secret. That sounds strange, but it's a rule from 1883 (by Auguste Kerckhoffs): assume that the enemy knows your method. A method that thousands of people tried to break, and couldn't, is worth more than one that nobody has seen.

So in real work: **never make your own encryption.** Use AES, from a well-known library. What you made in this track is for understanding, and never for a real secret.

## Try it

If you know one block and its encrypted version, you can try all 1,024 keys. This pair is from E8's example:

```powershell
cd courses\trackE-crypto
py by_hand.py sdes-break 10011100 11111101
```

More than one key fits! There are 1,024 keys, and only 256 different blocks, so about four keys fit by accident. A second pair tells you which one is real. (E8's key was 1010001000. Is it in the list?)

## Your turn

Open [`answers.txt`](answers.txt) and answer every question. Use paper first, and the workbench to find a mistake. Save, then check from the main course folder: `py check.py E9`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "128 bits is about twice as safe as 56" | every single bit doubles the work | 72 bits more = doubled 72 times |
| "DES was broken because people knew how it worked" | that was never the problem | the key was too short |
| "we made our own, so nobody can know it" | then nobody has tested it either | use AES |

## Explain it back
Why is AES safe, although everybody can read how it works?

<details><summary>One good answer</summary>Only the key has to be secret. There are far too many keys to try, and years of attempts by experts haven't found a useful shortcut.</details>

## Stop point
✅ Good place to stop, or carry on with [E10: blocks and patterns](../E10_blocks_and_patterns/README.md).

## Optional challenge
How many bits would a key need, so that trying them all takes your computer about a day? First see how long it takes for 1,024 keys. (Not graded.)

---
← [E8: simplified DES: two rounds by hand](../E8_two_rounds/README.md) · Next: **[E10: blocks and patterns →](../E10_blocks_and_patterns/README.md)**
