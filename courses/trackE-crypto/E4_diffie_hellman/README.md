# E4: Agreeing on a secret in public

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E4: agreeing on a secret in public**

**Time:** 40–60 min · **Before you start:** [E3: bits and XOR](../E3_xor/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E3: what is the problem with a one-time pad?
   <details><summary>Answer</summary>The key must be as long as the message, and it has to reach the other side secretly first.</details>
2. From E1: how do you calculate 5^4 on a clock with 23 hours?
   <details><summary>Answer</summary>Multiply by 5, take the remainder, and do that again until you have the 4th power.</details>
3. From 2g: what does a certificate tie together?
   <details><summary>Answer</summary>A website's name and its key.</details>

## Why it matters
Your browser has never met the website before, and everybody on the way can listen. Still, a second later they share a secret key. This lesson shows how, with numbers that fit on a napkin.

## You will be able to
- make a shared secret together with someone, in public
- explain what a listener sees, and why it isn't enough
- say what this trick does *not* prove

## New words
- **[key exchange](../../course0-computerFoundations/GLOSSARY.md#key-exchange)**: a way for two people to end up with the same secret key, over a line that others can listen to.

## The idea

**1. The problem.** To encrypt with a key, both sides need the same key. How do you send a key to someone, when the line isn't safe yet? In 1976, Whitfield Diffie and Martin Hellman published an answer: don't send it. **Make it together.**

**2. How it goes.** Everybody may know the clock (23 hours) and the start number (5). Then:

```mermaid
sequenceDiagram
    participant Y as You (secret: 3)
    participant L as Everybody can listen
    participant K as Kim (secret: 7)
    Note over Y,K: public: clock 23, start number 5
    Y->>K: 5^3 mod 23 = 10
    K->>Y: 5^7 mod 23 = 17
    Note over Y: 17^3 mod 23 = 14
    Note over K: 10^7 mod 23 = 14
    Note over L: sees 23, 5, 10 and 17, but not 14
```

In words: you raise the start number to your secret and send the result, 10. Kim does the same and sends 17. Then you each raise the *other's* number to your *own* secret. Both of you get 14. That number was never sent.

Why is it the same? You did "to the power 7, then to the power 3", and Kim did "to the power 3, then to the power 7". The order doesn't matter, just as 2 × 3 is the same as 3 × 2.

**3. Why the listener is stuck.** The listener sees 10, and knows that it's 5 to *some* power on a clock with 23 hours. Which one? Look at the powers of 5:

![A chart with the powers of 5 on a clock with 23 hours. The dots jump up and down without a pattern. A line at height 10 meets only one dot: the third power.](powers.svg)

In words: the results jump around without a pattern, so you can't see whether you're close. All you can do is try one after the other.

With 22 possibilities, that takes a minute. Real clocks have a number of more than 600 digits, and then the list never ends. Easy forwards, very hard backwards: that's E1, part 4.

(Too small is still a danger in real life. In 2015, an attack called **Logjam** showed that many servers could be talked into using old, short clocks of 512 bits, and that lots of them used the very *same* clock. So attackers could do the hard work once, and use it on all of them.)

**4. What it doesn't do.** It makes a secret, but it doesn't tell you *with whom*. Somebody in the middle could answer your call and make one secret with you, and another one with Kim. That's why HTTPS also needs certificates (2g), and why authentication (3e) is a separate question.

## Try it

```powershell
cd courses\trackE-crypto
py by_hand.py power 5 3 23
py by_hand.py power 17 3 23
py by_hand.py practice dh
```

The first command makes your public number, and the second one makes the shared secret from Kim's. Do the third with a friend, if you can: choose your own secrets, and say only the public numbers out loud.

## Your turn

Open [`answers.txt`](answers.txt) and answer every question. Use paper first, and the workbench to find a mistake. Save, then check from the main course folder: `py check.py E4`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| you and the other side get different numbers | one of you used the wrong clock, or the wrong secret | go through the steps: *their* number, to the power of *your* secret |
| "but they sent the secret!" | they sent the start number *to the power of* the secret | look at the picture again: what crosses the line? |
| 5^3 = 15 | that's 5 × 3 | E1: 5 × 5 × 5 |

## Explain it back
Explain to a friend how two people can make a secret while everybody listens.

<details><summary>One good answer</summary>Each picks a secret number, does an easy calculation with it, and sends only the result. Each combines the other's result with their own secret, and both get the same number. Walking back from a result to a secret takes far too long.</details>

## Stop point
✅ Good place to stop, or carry on with [E5: RSA: make your own keys](../E5_rsa_keys/README.md).

## Optional challenge
Do a key exchange with three people. (Hint: each number has to visit everybody.) (Not graded.)

---
← [E3: bits and XOR](../E3_xor/README.md) · Next: **[E5: RSA: make your own keys →](../E5_rsa_keys/README.md)**
