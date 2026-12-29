# E21: The assessment of the Python part

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E21: the assessment of the Python part**

**Time:** 75–120 min, in one or two sessions · **Before you start:** all the lessons from [E12](../E12_bytes/README.md) to [E20](../E20_tls/README.md), and ideally a day or more after the last one

**Ready?** Can you say in one sentence each what E15, E18 and E19 do? If one is missing, have a quick look at it first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E20: what does somebody on the way still see of a TLS connection?
   <details><summary>Answer</summary>The address, how much and when, and usually the name of the website. Not the page and not the password.</details>
2. From E19: what comes first, checking the seal or decrypting?
   <details><summary>Answer</summary>Checking the seal. If it's wrong, throw the message away.</details>
3. From E15: how do you break a key that repeats, once you know its length?
   <details><summary>Answer</summary>Cut the message into one column for each key letter, and break each column like a key of one byte.</details>

## Why it matters
In the lessons, each page told you which tool you need. Here you have to choose. That's how it is at work, too: nobody gives you a message and says "this one is E15".

## You will be able to
- put several steps together into one program
- judge a message without knowing how it was made
- know which lessons to look at again

## How it works

There are three parts: two programs, and 18 questions: 16 about E12 to E20, and two about earlier lessons. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

**The rules**
* Everything in [`toolbox.py`](../toolbox.py) is allowed, and so are your own programs from the lessons.
* Try it without the lesson pages first. Looking something up is fine afterwards; that's what people do at work.

**Two versions.** Do the files that start with **`a`** and `quiz_a.txt`. If something doesn't work out, reread the lessons the grader names, and take the **`b`** version of that part, a day later if you can: another task, same ideas.
Each part counts as passed when either version is right, so you never have to do both.

```mermaid
flowchart LR
    A["version A"] --> Q{"right?"}
    Q -->|"yes"| D["part passed"]
    Q -->|"no"| R["reread the lessons<br>the grader names"] --> V["fix A, or do<br>version B"] --> Q
```

In words: do version A. If a part isn't right, reread the lessons that the grader names, then fix it or do version B of that part.

## Your turn

| | Version A | Version B (for a retake) |
|---|---|---|
| **1. Put it together** | [`a1_open_letter.py`](a1_open_letter.py): open a sealed letter | [`b1_lock_letter.py`](b1_lock_letter.py): lock and seal one |
| **2. Find the weak spot** | [`a2_judge.py`](a2_judge.py): which mistake did they make? | [`b2_known_start.py`](b2_known_start.py): every message starts the same |
| **3. The questions** | [`quiz_a.txt`](quiz_a.txt) | [`quiz_b.txt`](quiz_b.txt) |

The full task of each program is at the top of its file. Run it in this folder (`E21_assessment`): each one says what it should print. Then check from the main course folder: `py check.py E21`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "I don't know where to start" | that's normal with several steps | write the steps on paper, in order, with what goes in and what comes out. Then one line of code for each |
| the letter is opened, but a changed letter gives an error | the seal is checked too late, or not at all | first the seal, then the rest |
| `binascii.Error: Incorrect padding` | that's the padding of Base64, not of AES | did you decode the whole text? |
| the grader names lessons | that part isn't right yet | reread their "The idea", then try again |
| the `b` files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure. For everything else: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A friend wants to write a chat program that encrypts messages, and asks you for advice. What are your three most important sentences?

<details><summary>One good answer</summary>Don't write the cipher yourself: use a known library, with a mode that also seals, like AES-GCM. Use a new random start value for every message, and never the same key stream twice. And think about who is at the other end: a key exchange without checking the person is encrypted, but maybe with an attacker.</details>

## Stop point
🎉 **That's the whole crypto track.** You've counted on a clock, made RSA keys, broken ciphers, read a secret out of AES, and looked into a TLS connection. Show your mentor one of your attacks, and the thing that stops it.

## Optional challenge
Carry on with [cryptopals](https://cryptopals.com/): you've done the ideas of set 1 and most of set 2. Now try them with their own data and without help. (Not graded.)

---
← [E20: TLS: everything together](../E20_tls/README.md) · Back to **[trackE](../README.md)**
