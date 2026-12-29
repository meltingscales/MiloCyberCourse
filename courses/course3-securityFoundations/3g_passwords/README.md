# 3g: Passwords and MFA

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3g: passwords and MFA**

**Time:** 30–45 min · **Before you start:** [3f: encoding, hashing and encryption](../3f_encode_hash_encrypt/README.md)

**Ready?** Can you say what a hash is? If not, reread [3f](../3f_encode_hash_encrypt/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3f: what's the difference between a hash and encryption?
   <details><summary>Answer</summary>Encryption can be turned back with the key. A hash can't be turned back at all.</details>
2. From 3d: what does "defense in depth" mean?
   <details><summary>Answer</summary>Several different layers, so that one failure isn't a disaster.</details>
3. From 0e: what can somebody do who has the password of an administrator?
   <details><summary>Answer</summary>Everything the administrator can: install programs, change settings, read all files.</details>

## Why it matters
Stolen and guessed passwords are among the most common ways in. And it's the one part of security where you can protect yourself completely differently from tomorrow on.

## You will be able to
- explain how a website should store passwords, and why
- say what makes a password strong
- recognize real MFA

## New words
- **[salt](../../course0-computerFoundations/GLOSSARY.md#salt)**: a random text that's added to a password before hashing.
- **[multi-factor authentication](../../course0-computerFoundations/GLOSSARY.md#multi-factor-authentication-mfa)**: (MFA) proving who you are in two or more *different* ways.
- **[password manager](../../course0-computerFoundations/GLOSSARY.md#password-manager)**: a program that makes and remembers your passwords, behind one strong password.

## The idea

**1. How a website stores your password (when it does it right).** It doesn't store the password at all. It stores a **hash** (3f). When you log in, it hashes what you typed, and compares.

But a hash alone isn't enough. A thief who steals the list can't turn the hashes back, but the thief can *guess*: hash "123456", hash "football", and look for the same hash in the list. A normal PC tries millions of words per second. Two things help:

* A **salt**: a random text, different for each person, that is added to the password before hashing. Now two people with the same password have different hashes, and the thief has to start again for every single person.
* **Slowness, on purpose.** Special password hashes repeat the work hundreds of thousands of times. You don't notice a tenth of a second. Somebody who wants to make a billion guesses does.

```mermaid
flowchart LR
    P["the password"] --> M["mix"]
    S["a salt: random,<br>different per person"] --> M
    M --> H["hash it, very often<br>(slow on purpose)"] --> D["stored:<br>the salt and the hash"]
```

In words: the website mixes your password with a random salt, hashes that many times, and stores only the salt and the result. The salt isn't a secret.

**2. What makes a password good.** Guessers begin with known passwords, then words, then words with a `1` or `!` at the end. So:
* **long** beats complicated. Four random words are easy to remember and very hard to guess.
* **different for every site**. When one site leaks, attackers try the same email and password everywhere else.
* **in a password manager**, because nobody can remember a hundred of them. You only remember one really good one.

And changing a good password every month doesn't help: people just make `Winter1` into `Winter2`. Change it when you have a reason.

**3. MFA: something else than a password.** There are three kinds of proof:

| Kind | Examples |
|---|---|
| something you **know** | a password, a PIN |
| something you **have** | your phone, a security key |
| something you **are** | a fingerprint, your face |

**Multi-factor authentication** asks for two *different* kinds. A password and a PIN are both things you know, so that's not MFA. With MFA, a stolen password alone isn't enough.

It isn't magic. A code can be stolen by a fake website that asks for it. And some attackers send one login request after another, until somebody taps "approve" to make it stop. So: **never approve a login that you didn't start, and never read a code to anybody.** Security keys and **passkeys** are the strongest, because they only work on the real website.

## More examples

Some numbers and some choices. Optional.

**1. Count the guesses.** All of these are chosen at random. How long does it take to try *every* possibility?

| Password | Possibilities | A million guesses per second | Ten per second (a slow hash) |
|---|---|---|---|
| 4 digits | 10,000 | less than a second | 17 minutes |
| 8 small letters | about 209 billion | 2.4 days | about 660 years |
| 4 words, from a list of 7,776 | about 3,700 trillion | about 116 years | millions of years |

Look at both directions. Down the table, *you* made it harder, with length. To the right, the *website* did, with a slow hash. You only control the first one. (Attackers can have many fast computers, so real times are shorter. The differences stay.)

**2. One leak, four doors.** A small forum loses its passwords. Kim used the same one there, for her mail, for a webshop and for the forum of a club. Which does she change first? The **mail**: whoever can read it can click "forgot password" everywhere else. After that the others, each with a password of its own.

**3. Two proofs, or one proof twice?**

| You need | Kinds | MFA? |
|---|---|---|
| bank card and PIN, at the cash machine | have + know | yes |
| fingerprint and face | are + are | no |
| badge and fingerprint | have + are | yes |
| badge and door key | have + have | no: they're often in the same bag |

**4. Now you.** Which one does a guesser find first, and which one last? They're made up, so don't use them.

```text
Dolphin1!
q7#R
copper-violin-window-tent
```

<details><summary>Answer</summary>

First `Dolphin1!` or `q7#R`: both fall within minutes, for different reasons. The first is a known word with a well-known ending. The second is random but far too short: four characters give about 78 million possibilities, a bit more than a minute at a million per second. Last: the four random words, as long as somebody really chose them at random.

</details>

## Try it

Go to this course's folder and see what a careful website stores (use a made-up password, never your own):

```powershell
cd courses\course3-securityFoundations
py crypto_lab.py store "football"
```

Two people, one password, two different hashes. Now a careless website. It lost its password list, with plain hashes and no salt ([`stolen.txt`](stolen.txt), made up). See how long the passwords last against a short list of [common passwords](common.txt):

```powershell
py crypto_lab.py guess
cd ..\..
```

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 3g`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `P@ssw0rd!` feels strong | guessers know all these tricks | longer, and random: let a password manager make it |
| "password and PIN, so two factors" | both are things you know | add something you have |
| tapping "approve" because it keeps asking | somebody has your password, and is waiting for that tap | deny, change the password, report it |

## Explain it back
A website was hacked, and its passwords were "salted and hashed". Do you still have to change yours?

<details><summary>One good answer</summary>Yes. It buys you time, but a common or short password will still be guessed. And change it everywhere else where you used the same one.</details>

## Stop point
✅ Good place to stop, or carry on with [3h: phishing and social engineering](../3h_phishing/README.md).

## Optional challenge
Turn on MFA for your email account. It's the most important one: whoever has your email can reset nearly all your other passwords. (Not graded.)

---
← [3f: encoding, hashing and encryption](../3f_encode_hash_encrypt/README.md) · Next: **[3h: phishing and social engineering →](../3h_phishing/README.md)**
