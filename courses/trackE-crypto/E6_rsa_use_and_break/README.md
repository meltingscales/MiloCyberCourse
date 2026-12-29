# E6: RSA: use it, then break it

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E6: RSA: use it, then break it**

**Time:** 45–70 min · **Before you start:** [E5: RSA: make your own keys](../E5_rsa_keys/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E5: which numbers are in the public key?
   <details><summary>Answer</summary>e and n.</details>
2. From E5: what do you need to calculate d?
   <details><summary>Answer</summary>e and phi, and for phi you need the two primes p and q.</details>
3. From E2: what are the two ways to break a shift cipher?
   <details><summary>Answer</summary>Trying all the keys, and counting letters.</details>

## Why it matters
First you send a secret with your own key. Then you change sides and break somebody else's, with only the public numbers. After that you know exactly why real keys are so long.

## You will be able to
- encrypt and decrypt a number with RSA
- break a small key by factoring
- explain what real RSA needs besides big numbers

## New words
- **[factoring](../../course0-computerFoundations/GLOSSARY.md#factoring)**: finding the primes that were multiplied to make a number.
- **[padding](../../course0-computerFoundations/GLOSSARY.md#padding)**: random extra data that's added to a message before it's encrypted.

## The idea

**1. Use it.** The message has to be a number smaller than n. With E5's example keys (e = 3, d = 7, n = 33), and the message 4:

> encrypt: 4^3 mod 33 = 64 mod 33 = **31**
>
> decrypt: 31^7 mod 33 = **4**

Both are powers on a clock, with E1's small steps. For decrypting:

| Step | Multiply | Remainder on the clock of 33 |
|---|---|---|
| 31^1 | 1 × 31 = 31 | **31** |
| 31^2 | 31 × 31 = 961 | **4** |
| 31^3 | 4 × 31 = 124 | **25** |
| 31^4 | 25 × 31 = 775 | **16** |
| 31^5 | 16 × 31 = 496 | **1** |
| 31^6 | 1 × 31 = 31 | **31** |
| 31^7 | 31 × 31 = 961 | **4** |

And there's the 4 again.

(It also works the other way round: something made with the *private* key can be checked by everybody with the public key. That's a **signature**, and it's how certificates (2g) and updates prove where they come from.)

**2. Break it.** You only know the public key, e and n. Then:

```mermaid
flowchart LR
    N["n<br>(public)"] -->|"factor it"| PQ["p and q"] -->|"(p-1) x (q-1)"| PHI["phi"] -->|"with e:<br>step 5 of the recipe"| D["d<br>(private!)"] -->|"decrypt"| M["every message"]
```

In words: find the two primes in n. Then phi and d follow from the same recipe that the owner used, and you can read everything.

For n = 33 you see it at once. The first step, **factoring**, is the only hard one.

**3. How hard?** The simplest way is to try 2, 3, 4, 5 ... until one fits. The workbench counts the tries:

![A bar chart of how many numbers you have to try. For a number of 4 digits, 52. For 13 digits, 1 million. For 15 digits, 10 million. For a real key of 617 digits, a 1 with about 308 zeros behind it.](factoring.svg)

In words: every two extra digits make it about ten times as much work. A real key has 617 digits (2048 bits), and no computer can finish that list. There are much smarter methods than trying one by one, and still nobody comes close: the biggest number of this kind that was publicly factored by 2020 had 250 digits.

Short keys do fall. In the 1990s, American law only allowed weak keys, of 512 bits, in software that was sold to other countries. The law went away, but the weak keys stayed switched on in many servers. In 2015, the attack **FREAK** talked browsers and servers into using one, and a key like that could be factored in hours on rented computers. *Switch off what you no longer need* (3c).

**4. What's still missing.** What you did is "textbook RSA", and it isn't safe, even with huge primes. The same message always gives the same result. If the message is "yes" or "no", an attacker encrypts both with your public key and compares. That's why real RSA adds random **padding** first.
So never build your own: use a library that experts have tested.

## Try it

```powershell
cd courses\trackE-crypto
py by_hand.py power 4 3 33
py by_hand.py power 31 7 33
py by_hand.py factor 3233
py by_hand.py factor 1000036000099
py by_hand.py factor 100000980001501
```

Look at the number of tries each time.

## More examples

One key for all four: e = 5, n = 57. You see it on somebody's website, and you don't know anything else. (Not needed for the exercise.)

**1. Attack and check.** You intercept the number 22.

* Factor: 2 doesn't divide 57, but 3 does. 57 = 3 × 19.
* phi = 2 × 18 = 36.
* d: 37, 73, 109, 145. And 145 = 5 × 29, so d = 29.
* Decrypt: 22^29 mod 57 = **10**.

29 steps by hand are a lot. But you can check the result with the short way forward: 10^5 mod 57 is 10, 43, 31, 25, **22**. It fits.

```powershell
py by_hand.py power 22 29 57
py by_hand.py power 10 5 57
```

**2. A message that's too big.** Somebody encrypts the number 60: 60^5 mod 57 = 15. The owner decrypts it: 15^29 mod 57 = **3**. The message is lost, because on a clock with 57 hours, 60 and 3 are the same place. Nobody gets an error message. The repair: cut the message into pieces that are smaller than n.

**3. No need to break the key.** An alarm system sends the number of the floor, from 1 to 9, encrypted with this public key. The attacker makes a table, with the public key only:

| Floor | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Encrypted | 1 | 32 | 15 | 55 | 47 | 24 | 49 | 50 | 54 |

Then the system sends 47, and the attacker reads: floor 5. That would also work with a key of 617 digits. Few possible messages and no random padding: that's the whole problem.

**4. Now you.** On the same line, you see the encrypted number 1. Without calculating anything: what was the message? Does it depend on the key?

<details><summary>Answer</summary>

It was 1. 1 × 1 × 1 × 1 × 1 is always 1, on every clock and with every e. The same goes for 0. That's another reason why real RSA mixes in random padding: a message must never stay as it was.

</details>

## Your turn

Open [`answers.txt`](answers.txt) and answer every question. Use paper first, and the workbench to find a mistake. Save, then check from the main course folder: `py check.py E6`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the decrypted number isn't the message | a step went wrong, or you used e in place of d | compare your steps with `py by_hand.py power ...` |
| the message is bigger than n | on this clock, it comes back as its remainder | use a message smaller than n |
| "I can't find d" | the first numbers in the list don't always work | keep going: phi + 1, 2 × phi + 1, 3 × phi + 1 ... (with e = 7, at most 7 tries) |

## Explain it back
What does an attacker have to do to break RSA, and why don't they?

<details><summary>One good answer</summary>Find the two primes that make n. For a small n that's easy. For a number of 617 digits, no computer can do it in a useful time.</details>

## Stop point
✅ Good place to stop, or carry on with [E7: simplified DES: shuffles and round keys](../E7_shuffles_and_keys/README.md).

## Optional challenge
Swap public keys with a friend (primes below 30), send each other a number, and break each other's key. (Not graded.)

---
← [E5: RSA: make your own keys](../E5_rsa_keys/README.md) · Next: **[E7: simplified DES: shuffles and round keys →](../E7_shuffles_and_keys/README.md)**
