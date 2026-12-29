# E2: Caesar's cipher, and how it breaks

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E2: Caesar's cipher, and how it breaks**

**Time:** 30–45 min · **Before you start:** [E1: counting on a clock](../E1_clock/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E1: what does "mod 26" mean?
   <details><summary>Answer</summary>The remainder on a clock with 26 hours: take away 26 until less than 26 is left.</details>
2. From 3g: why is a password from a list of common passwords weak?
   <details><summary>Answer</summary>An attacker tries the whole list in no time. Few possibilities means quickly guessed.</details>
3. From 3f: is Base64 encryption?
   <details><summary>Answer</summary>No. There's no key, so anybody can turn it back.</details>

## Why it matters
This is the oldest cipher that everybody knows, and it's broken in two different ways. Both ways still work today, on much newer ciphers that make the same mistakes.

## You will be able to
- encrypt and decrypt with a shift
- break a shift by trying all keys
- break it a second time, by counting letters

## New words
- **[cipher](../../course0-computerFoundations/GLOSSARY.md#cipher)**: a method to encrypt and decrypt.
- **[plaintext and ciphertext](../../course0-computerFoundations/GLOSSARY.md#plaintext-and-ciphertext)**: the readable text, and the encrypted one.
- **[frequency analysis](../../course0-computerFoundations/GLOSSARY.md#frequency-analysis)**: breaking a cipher by counting how often each letter appears.

## The idea

**1. A clock with 26 hours.** Julius Caesar moved every letter 3 places forward in his secret letters. A becomes D, B becomes E. After Z, you start again at A, so X becomes A. That's E1's clock, with letters on it.

| plaintext | h | e | l | l | o |
|---|---|---|---|---|---|
| 3 places forward | k | h | o | o | r |

The **key** is the number of places. To decrypt, move back the same number.

**2. Break it by trying everything.** How many keys are there? Only 25 (a shift of 0 does nothing). Write all 25 results below each other, and one of them is a sentence. That's a brute-force attack (3g), and here you can do it on one sheet of paper.

**3. Break it by counting.** Suppose there were too many keys to try: every letter gets its own random partner. That gives more possible keys than there are drops of water in the sea. Still broken!

In English, some letters are used far more than others. The letter e is about 1 in 8, and z almost never appears. If every e became p, then p is suddenly the most common letter. The *shape* of the text is still there.

![Two bar charts below each other. The top one shows how often each letter is used in English, with e as the highest bar. The bottom one shows the letters of the encrypted message in this lesson. It has the same shape, moved to the right, with p as the highest bar.](letter-frequency.svg)

In words: the top chart is ordinary English, the bottom chart is this lesson's encrypted message. The bars have the same pattern, only moved. The highest bar went from e to p, and that gives the key away.

This is called **frequency analysis**, and it's more than a thousand years old. The lesson in it is still new: **a cipher has to hide the patterns too, not only the letters.** You'll see the same mistake in a picture in E10.

## Try it

```powershell
cd courses\trackE-crypto
py by_hand.py shift "hello" 3
py by_hand.py shift "khoor" -3
py by_hand.py shifts "khoor"
py by_hand.py count E2_caesar\message.txt
```

The third command shows all 25 ways to go back. The fourth one counts the letters in a file, and puts the most common one first.

## More examples

For anybody who wants to see a few more secret words. You can skip this part.

**1. Past the end of the alphabet.** Move `pizza` 4 places forward:

| p | i | z | z | a |
|---|---|---|---|---|
| t | m | d | d | e |

The z goes z → a → b → c → **d**. The a is the first hour of the clock, not a stop.

**2. The wrong direction.** Somebody moved `door` 5 places forward and sent `ittw`. The reader also moves it 5 forward, and gets `nyyb`. That's 10 places away from `door`, not 0. To go back, they need −5.

There's a second way: 21 places *forward*. 5 + 21 = 26, one whole round. So "5 back" and "21 forward" are the same place on this clock.

```powershell
py by_hand.py shift "ittw" -5
py by_hand.py shift "ittw" 21
```

**3. A small word gives it away.** You find this note, and it still has its spaces:

> p svza h rlf

In English, only two words have one letter: `a` and `I`. So `p` and `h` are probably those two. If `h` is `a`, the shift is 7. Then `p` is 7 places back from p, and that's `i`. It fits! Move the rest back by 7: `i lost a key`.

You needed no list of 25 lines and no counting. Every bit of structure that stays in the text helps the attacker, also the spaces.

**4. Now you.** A note has only one word: `crrp`. Your colleague counts: "The r is in there most often, so r is e." Move everything back by that shift. What do you get, and what went wrong? Then find the real word.

<details><summary>Answer</summary>

From e to r is 13 places, and 13 back gives <code>peec</code>: not a word. Counting only works with a long text. In four letters, any letter can be the most common one by accident. Try all 25 shifts instead: 3 places back gives <code>zoom</code>.

</details>

## Your turn

1. [`note.txt`](note.txt) has a short message. Copy it and try all shifts.
2. [`message.txt`](message.txt) is longer. Break it by counting. When you know the shift, one line is enough to find the answer: put it between quotes after the `shift` command, with a minus sign before the number.
3. Answer the questions in [`answers.txt`](answers.txt), save, go back with `cd ..\..`, and check: `py check.py E2`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the most common letter isn't e | the text is short, or not in English | counting needs a long text; for a short one, try all shifts |
| the text gets even stranger | you moved forward again | to go back, use a minus: `-3` |
| only the first word is decrypted, or "needs 2 value(s)" | the text has spaces in it | put "quotes" around it (1a) |

## Explain it back
A cipher has so many keys that nobody can try them all. Why isn't that enough?

<details><summary>One good answer</summary>If patterns shine through, you don't need to try the keys. Counting letters breaks every cipher that always turns the same letter into the same other letter.</details>

## Stop point
✅ Good place to stop, or carry on with [E3: bits and XOR](../E3_xor/README.md).

## Optional challenge
Write a message of one sentence with a secret shift, and ask someone to break it without help. (Not graded.)

---
← [E1: counting on a clock](../E1_clock/README.md) · Next: **[E3: bits and XOR →](../E3_xor/README.md)**
