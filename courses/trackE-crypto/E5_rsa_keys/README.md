# E5: RSA: make your own keys

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E5: RSA: make your own keys**

**Time:** 40–60 min · **Before you start:** [E4: agreeing on a secret in public](../E4_diffie_hellman/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E4: what does a listener need, to find the shared secret?
   <details><summary>Answer</summary>One of the two secret numbers. They can only find it by trying, and with real numbers that takes far too long.</details>
2. From E3: what happens if you XOR twice with the same key?
   <details><summary>Answer</summary>You get the original back: one key locks and unlocks.</details>
3. From 3f: whoever has the key ...?
   <details><summary>Answer</summary>... has the data. So the key has to be protected.</details>

## Why it matters
With RSA, you can put your key on a billboard. Everybody can use it to lock a message for you, and only you can open it. It's in websites, bank cards, and signed updates, and you're going to make a key pair yourself.

## You will be able to
- explain what a public and a private key are for
- make an RSA key pair from two small primes
- say which numbers must stay secret

## New words
- **[prime number](../../course0-computerFoundations/GLOSSARY.md#prime-number)**: a number above 1 that can only be divided by 1 and by itself.
- **[public key and private key](../../course0-computerFoundations/GLOSSARY.md#public-key-and-private-key)**: a pair: what one locks, only the other can unlock.

## The idea

**1. Two keys.** So far, one key did both jobs: locking and unlocking. **RSA** (1977, named after Rivest, Shamir and Adleman) has two:

* the **public key** is like an open padlock. Give copies to everybody. Anyone can click it shut on a box.
* the **private key** is the only thing that opens it. It never leaves your hands.

```mermaid
flowchart LR
    M["message"] -->|"lock with your<br>PUBLIC key"| C["encrypted"] -->|"unlock with your<br>PRIVATE key"| M2["message"]
    E["everybody has<br>the public key"] -.-x|"can't unlock"| C
```

In words: anybody can encrypt a message with your public key. Only your private key decrypts it. The public key can't undo its own work.

**2. Primes.** A **prime number** can only be divided by 1 and by itself: 2, 3, 5, 7, 11, 13, 17, 19, 23 ... Multiplying two of them is easy. Finding out which two were multiplied is much harder. That's the lock.

**3. The recipe.** Let's make a key pair with p = 3 and q = 11.

| Step | Do this | Here |
|---|---|---|
| 1 | choose two different primes, p and q | 3 and 11 |
| 2 | **n** = p × q. This is the size of the clock. | 3 × 11 = **33** |
| 3 | **phi** = (p − 1) × (q − 1) | 2 × 10 = **20** |
| 4 | choose **e**: bigger than 1, smaller than phi. No number (except 1) may divide both e and phi. | 3 (nothing divides both 3 and 20) |
| 5 | find **d**, so that e × d = 1 on a clock with phi hours | 3 × 7 = 21, and 21 mod 20 = 1. So d = **7** |

* The public key is **e and n**: 3 and 33.
* The private key is **d** (with n): 7. Keep p, q and phi secret too, because anyone who has them can calculate d, just as you did.

**How to find d by hand.** You need a number that is one more than a whole number of rounds: phi + 1, or 2 × phi + 1, or 3 × phi + 1 ... Go through that list until you find one that e divides. Here, the first one works: 21 ÷ 3 = 7.

*phi* (say "fie", it's a Greek letter) counts how many numbers below n share no divisor with n. You don't have to know why the recipe works to use it. The challenge below has a hint.

## Try it

Do the recipe once more on paper with p = 7, q = 11 and e = 7. Step 5 takes a few tries this time: 61, 121, 181, 241, 301. Then check:

```powershell
cd courses\trackE-crypto
py by_hand.py rsa 3 11 3
py by_hand.py rsa 7 11 7
py by_hand.py practice rsa
```

## Your turn

Open [`answers.txt`](answers.txt) and answer every question. Use paper first, and the workbench to find a mistake. Save, then check from the main course folder: `py check.py E5`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| phi = p × q | that's n | phi = (p − 1) × (q − 1): make both one smaller first |
| no number in the list can be divided by e | e and phi share a divisor | choose another e |
| e × d mod n = 1 | wrong clock | step 5 uses the clock of **phi**, not n |

## Explain it back
How can a key be public, and the message still be secret?

<details><summary>One good answer</summary>The public key only locks. To unlock, you need d, and to calculate d you need the two primes. Those are never published.</details>

## Stop point
✅ Good place to stop, or carry on with [E6: RSA: use it, then break it](../E6_rsa_use_and_break/README.md).

## Optional challenge
Take n = 10. Write down which numbers from 1 to 9 share no divisor with 10. How many are there? Compare with (2 − 1) × (5 − 1). (Not graded.)

---
← [E4: agreeing on a secret in public](../E4_diffie_hellman/README.md) · Next: **[E6: RSA: use it, then break it →](../E6_rsa_use_and_break/README.md)**
