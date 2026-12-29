# 3f: Encoding, hashing and encryption

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3f: encoding, hashing and encryption**

**Time:** 40–60 min · **Before you start:** [3e: who are you, and what may you do?](../3e_who_are_you/README.md)

**Ready?** Can you tell authentication from authorization? If not, reread [3e](../3e_who_are_you/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3e: which question comes first, "who are you?" or "what may you do?"
   <details><summary>Answer</summary>Who are you (authentication). The answer to the second one depends on it.</details>
2. From 2g: what does HTTPS do with the data on its way?
   <details><summary>Answer</summary>It encrypts it, so nobody in between can read or change it.</details>
3. From 0b: does the name of a file prove what's inside it?
   <details><summary>Answer</summary>No. Anybody can give a file any name.</details>

## Why it matters
"The passwords were encrypted", says the news, and often that's wrong. If you can keep these three apart, you understand passwords, HTTPS, downloads and half of all data leaks.

## You will be able to
- say which of the three something is, and what it's good for
- check with a hash that a file wasn't changed
- explain why encoding doesn't protect anything

## New words
- **[encoding](../../course0-computerFoundations/GLOSSARY.md#encoding)**: writing data in another form. Anybody can turn it back.
- **[hash](../../course0-computerFoundations/GLOSSARY.md#hash)**: a short fingerprint of data. It can't be turned back.
- **[key](../../course0-computerFoundations/GLOSSARY.md#key-encryption)**: the secret that locks and unlocks encrypted data.

## The idea

Three ways to turn a text into something unreadable. They look alike, and they do completely different things:

| | Can it be turned back? | What it's for | In real life |
|---|---|---|---|
| **encoding** | yes, by *anybody* | sending or storing data in another form | writing a word in Morse code |
| **hashing** | *no*, by nobody | checking that something is the same | a fingerprint |
| **encryption** | yes, *with the key* | keeping something secret | a letter in a locked box |

```mermaid
flowchart LR
    T1["hello"] -->|"encode"| E["aGVsbG8="] -->|"decode:<br>anybody can"| T2["hello"]
    T3["hello"] -->|"hash"| H["2cf24dba..."]
    H -.-x|"no way back"| T3
    T4["hello"] -->|"encrypt<br>with a key"| C["scrambled"] -->|"decrypt:<br>only with the key"| T5["hello"]
```

In words: encoded text can be turned back by anybody. A hash can't be turned back at all. Encrypted text can be turned back, but only with the right key.

**1. Encoding is a different alphabet, not a secret.** **Base64** writes any data with only letters, digits, `+` and `/` (and sometimes `=` at the end). Email uses it for attachments. If you see a long text that ends in `=`, it's often Base64. It looks secret, and it isn't.

**2. A hash is a fingerprint.** A hash function like **SHA-256** turns any amount of data, one word or a whole film, into a code of 64 characters.
* The same data always gives the same hash.
* The smallest change gives a *completely* different hash.
* You can't get the data back from the hash: a film doesn't fit in 64 characters.

So if two files have the same hash, they are the same. That's how you check a download: the website shows the hash, and you calculate it yourself. This protects **integrity** (3a).
(One warning: if an attacker controls the website, they can change the hash as well. It proves that the file is the published one, not that the file is good.)

**3. Encryption needs a key.** With the key, you get everything back. Without it, you get nothing. This protects **confidentiality**. HTTPS (2g) does it with everything your browser sends.
And it moves the problem: whoever has the key has the data. Lose the key, and the data is gone. That's how ransomware works: it encrypts *your* files with *its* key.

## More examples

Four more codes to look at. Optional. You can repeat them with `crypto_lab.py`, as shown in "Try it" below.

**1. Three times the same text.** This is `meet at noon`, treated in three ways:

```text
encode     bWVldCBhdCBub29u
hash       50a8d1d0939b05a7fb60b34d4fb18805a1ced867736de235c7095a03bd7d1c25
encrypt    c074860c0df9920c769e7ee39206372e        (with the key  pepper)
```

You can't be sure from the look alone. But a code of exactly 64 characters, with only 0-9 and a-f, is often a SHA-256 hash. The better question is always: *who can turn this back?* Everybody, nobody, or whoever has `pepper`.

**2. The change that you can't see.** Two texts look equal on the screen, and have different hashes:

```text
"pay 100"      00ee27a7cebbb049a3bb5d56a1812eb859fc1a239e35dd583dde3485e0a7ac30
"pay 100 "     37ffe591a232e44003486f1b1506e75e258edfe630d387ba148a5a8e2a52c023
```

The second one has a space at the end. For a hash, that's a change like any other. So "the hash is different" means *something* is different. It doesn't say what, or how much, or whether it was on purpose.

**3. The key in the same envelope.** A colleague sends an encrypted file, and writes in the same mail: "the key is `pepper`". Is it encrypted? Yes. Is it still secret? Not for anybody who can read that mail. Send the key another way, by phone for example. And `Pepper` with a capital wouldn't work: the lab then says *Wrong key*.

**4. Now you.** After you pay, a shop's website shows you the page `/receipt?id=aW52b2ljZT0yMDQx`. The shop says: "Customers can't do anything with that, it's encrypted." What do you think? Decode it in the lab.

<details><summary>Answer</summary>

`py crypto_lab.py decode aW52b2ljZT0yMDQx` prints `invoice=2041`. No key was needed, so it's Base64: encoding, not encryption. Anybody could write `invoice=2042` and encode that. So the shop has to check whether the invoice is *yours* (3e). (In the lab, this is fine. Don't try it on a real shop.)

</details>

## Try it

This course has a small lab to play with all three. In the terminal, go to this course's folder first:

```powershell
cd courses\course3-securityFoundations
py crypto_lab.py encode "hello"
py crypto_lab.py decode aGVsbG8=
py crypto_lab.py hash "hello"
py crypto_lab.py hash "Hello"
py crypto_lab.py encrypt "hello" bluebird
```

Compare the two hashes: one capital letter, and nothing is the same. Then copy the encrypted text, and decrypt it, first with the wrong key and then with the right one:

```powershell
py crypto_lab.py decrypt PASTE-THE-CODE-HERE redbird
py crypto_lab.py decrypt PASTE-THE-CODE-HERE bluebird
```

Windows can calculate the hash of a file by itself:

```powershell
Get-FileHash 3f_encode_hash_encrypt\report-a.txt
```

(On a Mac: `shasum -a 256`, on Linux: `sha256sum`, then the file.) The lab's encryption is a toy to show the idea, so don't use it for real secrets.

## Your turn

1. Use the lab on the two codes in [`codes.txt`](codes.txt).
2. Three reports were published with their hashes: [`published.txt`](published.txt). Calculate the hash of [`report-a.txt`](report-a.txt), [`report-b.txt`](report-b.txt) and [`report-c.txt`](report-c.txt), and find the one that was changed. Only open the files, don't save them: every change gives a new hash.
3. Answer the questions in [`answers.txt`](answers.txt), and save. Then go back to the main course folder and check:

```powershell
cd ..\..
py check.py 3f
```

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "it's encrypted with Base64" | Base64 is encoding: there's no key | ask: which key? If there's none, it isn't encryption |
| "we'll decrypt the hash" | that's impossible | you can only guess the text, and compare the hashes (3g) |
| `can't open file ... crypto_lab.py` | your terminal is in another folder | `cd` to the course3 folder first (1b) |
| a different hash for a report you didn't change | you opened *and saved* it | in GitHub Desktop, right-click the file and choose **Discard changes** |

## Explain it back
A friend wants to store passwords. Why is hashing better than encrypting them?

<details><summary>One good answer</summary>Encrypted passwords can all be read by whoever finds the key. A hash has no key and no way back, and the website can still check a login: hash what was typed, and compare.</details>

## Stop point
✅ Good place to stop, or carry on with [3g: passwords and MFA](../3g_passwords/README.md).

## Optional challenge
Some websites show a SHA-256 next to a download (the Python website and most Linux systems do). Download one small file, and check it with `Get-FileHash`. (Not graded.)

---
← [3e: who are you, and what may you do?](../3e_who_are_you/README.md) · Next: **[3g: passwords and MFA →](../3g_passwords/README.md)**
