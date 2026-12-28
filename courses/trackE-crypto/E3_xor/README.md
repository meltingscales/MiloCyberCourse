# E3: Bits and XOR

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E3: bits and XOR**

**Time:** 40–60 min · **Before you start:** [E2: Caesar's cipher, and how it breaks](../E2_caesar/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E2: why does counting letters break a letter-swapping cipher?
   <details><summary>Answer</summary>The same letter always becomes the same other letter, so the most common one stays the most common one.</details>
2. From E1: what's the remainder of 15 on a clock with 12 hours?
   <details><summary>Answer</summary>3.</details>
3. From 3f: what makes decryption possible?
   <details><summary>Answer</summary>Having the key.</details>

## Why it matters
Inside the computer, there are no letters, only zeros and ones. XOR is the small step that mixes them with a key. Every modern cipher uses it, and so will you, for the rest of this track.

## You will be able to
- turn a small number or a letter into 8 bits, and back
- encrypt and decrypt with XOR
- explain why a key may never be used twice

## New words
- **[bit](../../course0-computerFoundations/GLOSSARY.md#bit)**: one 0 or 1.
- **[XOR](../../course0-computerFoundations/GLOSSARY.md#xor)**: compare two bits: the same gives 0, different gives 1.
- **[one-time pad](../../course0-computerFoundations/GLOSSARY.md#one-time-pad)**: XOR with a random key that is as long as the message, and used only once.

## The idea

**1. Numbers with only 0 and 1.** In our normal numbers, the places are worth 1, 10, 100. With **bits**, they're worth 1, 2, 4, 8: every place is twice the one to its right.

| 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 | |
|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 64 + 1 = **65** |
| 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 64 + 8 = **72** |

To go the other way, start on the left and take the biggest place that still fits. For 72: 128 doesn't fit, 64 does (8 left), 32 and 16 don't, 8 does (nothing left). That gives 01001000.

**2. Letters are numbers too.** Computers agreed long ago that A is 65, B is 66, C is 67, and so on until Z, which is 90. So 01001000 is 72, and 72 is H. That's an encoding (3f): no secret in it.

**3. XOR: are they different?** Put two rows of bits below each other. In each column: **the same gives 0, different gives 1**.

![The letter H as bits, the key below it, and the result of XOR below that. The columns where the two bits differ are orange, and have a 1 in the result. Then the same key is used again, and the letter H comes back.](xor.svg)

In words: H is 01001000 and the key is 00110101. Where they differ, the result has a 1, so it's 01111101. Do XOR with the same key again, and you get H back.

That's what makes it so useful: **the same step encrypts and decrypts**.

**4. The perfect cipher, and its one rule.** Take a key that's random, as long as the message, secret, and used only once. That's a **one-time pad**, and it's impossible to break: every message is equally possible.

"Only once" is the rule that people break. If you use the same key for two messages, somebody who knows (or guesses) a piece of one message can calculate the key: *message XOR encrypted = key*. And with the key, they read the other one.

```mermaid
flowchart LR
    M1["message 1<br>(guessed)"] --> X1(("XOR"))
    C1["encrypted 1"] --> X1
    X1 --> K["the key"]
    K --> X2(("XOR"))
    C2["encrypted 2"] --> X2
    X2 --> M2["message 2"]
```

In words: a known message and its encrypted version give the key. That key opens every other message that was made with it.

It really happened: in the 1940s, Soviet spies used pages of their key books twice, and American codebreakers read parts of thousands of messages.

## Try it

First on paper: what is 0110 XOR 0101? Then check:

```powershell
cd courses\trackE-crypto
py by_hand.py xor 0110 0101
py by_hand.py xor 01001000 00110101
py by_hand.py xor 01111101 00110101
py by_hand.py practice xor
```

## Your turn

Open [`answers.txt`](answers.txt) and answer every question. Use paper first, and the workbench to find a mistake. Save, then check from the main course folder: `py check.py E3`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| 1 XOR 1 = 1, or 2 | XOR isn't adding | ask: are they different? No, so 0 |
| a letter gives a number below 65 or above 90 | a bit is in the wrong place | write the places 128, 64, 32 ... above the bits |
| "needs 8 bits" | a 0 at the front is missing | always write all 8: 72 is 01001000, not 1001000 |

## Explain it back
Why is a one-time pad hardly ever used, if it's perfect?

<details><summary>One good answer</summary>The key is as long as everything you want to send, and it has to reach the other side secretly first. If you can do that, you could have sent the message that way.</details>

## Stop point
✅ Good place to stop, or carry on with [E4: agreeing on a secret in public](../E4_diffie_hellman/README.md).

## Optional challenge
Write your initials in bits, and encrypt them with a key from 16 coin flips. (Not graded.)

---
← [E2: Caesar's cipher, and how it breaks](../E2_caesar/README.md) · Next: **[E4: agreeing on a secret in public →](../E4_diffie_hellman/README.md)**
