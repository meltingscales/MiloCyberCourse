# E10: Blocks and patterns

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E10: blocks and patterns**

**Time:** 35–50 min · **Before you start:** [E9: why DES died, and what came after](../E9_why_des_died/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E9: why did DES die?
   <details><summary>Answer</summary>Its key of 56 bits was too short: a machine could try them all.</details>
2. From E6: why does real RSA add random padding?
   <details><summary>Answer</summary>Without it, the same message always gives the same result, and an attacker can compare guesses.</details>
3. From E2: how did you break the longer message?
   <details><summary>Answer</summary>By counting letters: the same letter always became the same other letter, so the pattern was still there.</details>

## Why it matters
You can take the best cipher in the world and still use it wrong. This lesson shows two ways how. One of them you can see with your own eyes.

## You will be able to
- explain what goes wrong when every block is encrypted by itself
- say how chaining fixes that
- explain why small blocks are a danger

## New words
- **[block mode (ECB, CBC)](../../course0-computerFoundations/GLOSSARY.md#block-mode-ecb-cbc)**: the way a block cipher goes from one block to the next.
- **[collision](../../course0-computerFoundations/GLOSSARY.md#collision)**: two different things that happen to give the same result.

## The idea

**1. Every block by itself.** A block cipher encrypts one block. A picture has thousands of them. The obvious way is to encrypt each block by itself, with the same key. This is called **ECB**, and here's what it does to a picture of a padlock. It's encrypted with your own simplified DES from E8:

![Three pictures next to each other. The first is a dark padlock on a light background. In the second, encrypted block by block, the colors are different but the padlock is still clearly visible. In the third, where each block was mixed with the one before it, only noise is left.](picture.svg)

In words: on the left is the padlock. In the middle, each block was encrypted by itself: other colors, but you can still see the padlock. On the right, each block was first mixed with the one before it, and only noise is left.

The cipher did nothing wrong. The same block with the same key gives the same result, so the pattern stays. **It's E2 again**: count the letters, or look at the shape.

**2. The fix: a chain.** Before you encrypt a block, XOR it with the *encrypted* block before it. That's called **CBC**. The first block has no block before it, so it gets a random start value.

```mermaid
flowchart LR
    S["random<br>start value"] --> X1(("XOR")) --> E1["encrypt"] --> C1["block 1,<br>encrypted"] --> X2(("XOR")) --> E2["encrypt"] --> C2["block 2,<br>encrypted"]
    P1["block 1"] --> X1
    P2["block 2"] --> X2
```

In words: every block is mixed with the one before it, and then encrypted. Two blocks that are the same now give different results, because what came before them is different.

**3. Small blocks run out.** Here's a question: how many people do you need in a room, before two of them probably share a birthday? Not 183. Only **23**! You aren't looking for *your* birthday, but for *any* two that match, and 23 people make 253 pairs.

Encrypted blocks have the same problem. A block of 64 bits has 2^64 possible values, but after about 2^32 blocks, two of them are quite likely to be the same: a **collision**. That's only 34 gigabytes.

![A curve that starts flat and then climbs. Left to right: gigabytes of traffic with one key, from 0 to 120. Bottom to top: the chance that two blocks are the same. At 34 gigabytes it's 39 percent, and at 100 gigabytes it's almost certain.](birthday.svg)

In words: the more you send with one key, the bigger the chance that two encrypted blocks are the same. After 34 GB it's already about 39%, and after 100 GB it's almost certain.

And what does the attacker get from a collision? In CBC, two equal results mean that the two inputs were equal too. Those inputs were *block XOR the encrypted block before it*, and the attacker can see the encrypted ones. So they can calculate how the two original blocks **differ**. If they know one of them, they can read the other.

In 2016, the attack **SWEET32** did exactly this to 3DES (blocks of 64 bits), and stole a login cookie from a very long HTTPS connection. The key was long enough. The *block* was too small.

**4. What to use.** AES has blocks of 128 bits, so this needs an unthinkable amount of data. And modern modes (the one you'll meet most is called **GCM**) also notice if somebody changed something on the way: confidentiality *and* integrity (3a).

## Try it

```powershell
cd courses\trackE-crypto
py by_hand.py picture
```

It prints the padlock three times: the original, each block by itself, and chained. Above each one is the number of different blocks.

## More examples

Skip them if the padlock told you everything. All numbers here come from simplified DES, with E8's key 1010001000.

**1. Answers in a survey.** A form asks "Would you like to change your job?" and stores Y or N as one encrypted block for each person. Y is 01011001, and N is 01001110:

| Ada | Ben | Cleo | Dan |
|---|---|---|---|
| 00101000 | 00101000 | 01000000 | 00101000 |

The boss doesn't have the key. But Ada told him that she said yes. So now he knows what Ben and Dan said, and Cleo's answer too. ECB gave equal answers equal blocks.

**2. The same answers in a chain.** The start value is 10010110. Each block is first mixed with the encrypted one before it:

| | Ada: Y | Ben: Y | Cleo: N | Dan: Y |
|---|---|---|---|---|
| mixed with | 10010110 | 00110111 | 11101100 | 10110101 |
| after XOR | 11001111 | 01101110 | 10100010 | 11101100 |
| encrypted | 00110111 | 11101100 | 10110101 | 00101001 |

Three times Y, and three different blocks. Ada's answer now tells nothing about the others.

**3. The start value that never changes.** A lazy program uses 10010110 every day. On Tuesday the answers are Y, Y, Y. The first two blocks are 00110111 and 11101100 again, exactly as on Monday. So everybody sees: these two messages begin the same way, and the first difference is in block 3. The repair costs nothing: a new random start value each time, sent along in front.

**4. Now you.** Our small blocks have 8 bits, so there are only 256 different ones. You send 20 blocks in a chain. How many *pairs* of blocks is that? Is a collision still unlikely?

<details><summary>Answer</summary>

The first block has 19 partners, and so has every other one. Each pair is counted twice, so it's 20 × 19 ÷ 2 = <strong>190</strong> pairs. With 256 possible values, a collision is quite likely: about 53%. With 8 bits you're in trouble after 20 blocks, with 64 bits after some gigabytes, and with AES's 128 bits not in your lifetime.

</details>

## Your turn

Open [`answers.txt`](answers.txt) and answer every question. Use paper first, and the workbench to find a mistake. Save, then check from the main course folder: `py check.py E10`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "it's AES, so it's safe" | with ECB, even AES shows the pattern | ask which mode is used |
| "the start value must be secret" | it only has to be unpredictable, and new every time | it's sent along with the message |
| "half of 365 people for a shared birthday" | that's for *your* birthday | count the pairs, not the people |

## Explain it back
Somebody encrypted a photo, and you can still see who's in it. How is that possible?

<details><summary>One good answer</summary>Every block was encrypted by itself with the same key, so equal parts of the photo became equal parts of the result. The colors changed, and the shapes stayed.</details>

## Stop point
✅ Good place to stop, or carry on with [E11: the assessment](../E11_assessment/README.md).

## Optional challenge
Ask everybody you meet this week for their birthday. How many people did you need for the first match? (Not graded.)

---
← [E9: why DES died, and what came after](../E9_why_des_died/README.md) · Next: **[E11: the assessment →](../E11_assessment/README.md)**
