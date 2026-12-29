# trackE: Cryptography, by hand first, then in Python

[README](../../README.md) › [Courses](../README.md) › **trackE: cryptography**

> **Later track (optional), in two parts.** Part 1, by hand (E1–E11), opens right after [course3](../course3-securityFoundations/README.md) and needs no programming. Part 2, in Python (E12–E21), opens after [course5](../course5-pythonFromZero/README.md).

Every time you open a website, your computer agrees on a secret with a stranger, in public, in less than a second. In this track you first do the same with a pencil, and tiny numbers: make a shared secret, make your own RSA keys, break somebody else's, and push a block through a real kind of cipher, bit by bit. Then you do it in Python: break weak ciphers, read a secret that's encrypted with real AES, and look inside a TLS connection.

**Before you start:** [course3](../course3-securityFoundations/README.md), especially [3f (encoding, hashing and encryption)](../course3-securityFoundations/3f_encode_hash_encrypt/README.md).
For part 2, you also need course5 (Python), but no extra packages and no internet.
The math is plus, minus, times and divide. You need paper (with squares is best) and a spreadsheet.
**Total time:** about 8–12 hours for each part, over many sessions. Short ones work best here.

> ⚠️ **Everything here is for learning, never for real secrets.** By hand, it's tiny on purpose, so that you can also break it. In Python, it's slow, and made to be read. Real data needs well-tested tools with big keys.

## Part 1: by hand (E1–E11)

```mermaid
flowchart LR
    A["E1, E2, E3<br>clocks, letters,<br>bits"] --> B["E4<br>a secret<br>in public"] --> C["E5, E6<br>RSA: make,<br>use, break"] --> D["E7, E8<br>simplified DES<br>by hand"] --> E["E9, E10<br>why good ciphers<br>still fail"] --> F["E11<br>assessment"]
```

In words: do them in order. First the three tools you need (remainders, shifts, bits), then making a shared secret, then RSA, then a block cipher, then what goes wrong in real life. E11 checks what stuck.

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| E1 | [Counting on a clock](E1_clock/README.md) | remainders, and powers in small steps | 30–45 min |
| E2 | [Caesar's cipher, and how it breaks](E2_caesar/README.md) | trying all keys, and counting letters | 30–45 min |
| E3 | [Bits and XOR](E3_xor/README.md) | letters as bits, one-time pads, and why a key is used only once | 40–60 min |
| E4 | [Agreeing on a secret in public](E4_diffie_hellman/README.md) | Diffie–Hellman with small numbers, Logjam | 40–60 min |
| E5 | [RSA: make your own keys](E5_rsa_keys/README.md) | public and private keys, from two tiny primes | 40–60 min |
| E6 | [RSA: use it, then break it](E6_rsa_use_and_break/README.md) | encrypting, factoring, FREAK | 45–70 min |
| E7 | [Simplified DES: shuffles and round keys](E7_shuffles_and_keys/README.md) | blocks, rounds, and two round keys from one key | 35–50 min |
| E8 | [Simplified DES: two rounds by hand](E8_two_rounds/README.md) | every step of a real kind of cipher, on paper | 60–90 min |
| E9 | [Why DES died, and what came after](E9_why_des_died/README.md) | 56 bits, trying every key, AES | 30–45 min |
| E10 | [Blocks and patterns](E10_blocks_and_patterns/README.md) | ECB and CBC, the birthday problem, SWEET32 | 35–50 min |
| E11 | [The assessment](E11_assessment/README.md) | 15 calculations and 15 questions, in two versions | 60–100 min |

## Part 2: in Python (E12–E21)

```mermaid
flowchart LR
    A["E12, E13<br>bytes and XOR<br>in Python"] --> B["E14, E15<br>break XOR,<br>without the key"] --> C["E16, E17<br>AES: ECB, CBC,<br>padding"] --> D["E18, E19<br>read and change<br>without the key"] --> E["E20<br>TLS"] --> F["E21<br>assessment"]
```

In words: first you learn how Python handles bytes, then you break two weak ciphers. After that comes real AES, and two attacks on people who use it badly. TLS shows how all the pieces fit together in real life, and E21 checks what stuck.

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| E12 | [Bytes, hex and Base64 in Python](E12_bytes/README.md) | how a text becomes bytes, and how bytes travel | 40–60 min |
| E13 | [XOR in Python](E13_xor_in_python/README.md) | a short key that repeats, and how to get it back | 40–60 min |
| E14 | [Break a key of one byte](E14_break_one_byte/README.md) | trying 256 keys, and points for good English | 45–70 min |
| E15 | [Break a key that repeats](E15_break_repeating_key/README.md) | finding the length of a key, and cutting a problem into columns | 50–80 min |
| E16 | [AES, block by block](E16_aes_blocks/README.md) | real AES, ECB, and how to spot it without the key | 45–70 min |
| E17 | [Padding and CBC](E17_padding_and_cbc/README.md) | whole blocks, and the start value | 50–80 min |
| E18 | [Read a secret without the key](E18_ecb_byte_by_byte/README.md) | a printer that says too much | 50–80 min |
| E19 | [Change a message without the key](E19_flipping_bits/README.md) | why encrypted isn't unchanged, and what a seal (HMAC) does | 50–80 min |
| E20 | [TLS: everything together](E20_tls/README.md) | the handshake, and four certificates that are refused | 50–80 min |
| E21 | [The assessment of the Python part](E21_assessment/README.md) | two programs and 18 questions, in two versions | 75–120 min |

This part follows the first steps of [cryptopals](https://cryptopals.com/), a well-known row of puzzles for programmers. Our lessons explain the idea first and have their own data. Each page links to the matching puzzle, for whoever wants more.

**The attacks are only for the small programs in these folders.** Trying them on somebody else's system is a crime in most countries ([3l](../course3-securityFoundations/3l_law_and_ethics/README.md)).

**How to work.** Open the lesson folder in the terminal, run the demo, fill in `exercise.py`, run that, and then check from the main course folder:

```powershell
cd courses\trackE-crypto\E12_bytes
py demo.py
py exercise.py
cd ..\..\..
py check.py E12
```

Two files in this folder are shared by the lessons: [`aes_block.py`](aes_block.py) is a small AES that you can read, and [`toolbox.py`](toolbox.py) has the tools that you make yourself in E13 to E17, for use in later lessons.

## The workbench for part 1

[`by_hand.py`](by_hand.py) shows every step of every calculation in part 1. Do it on paper first, and use the workbench to find the step that went wrong:

```powershell
cd courses\trackE-crypto
py by_hand.py                    # all its commands, with examples
py by_hand.py practice rsa       # a new question each time
```

Check a lesson from the main course folder: `py check.py E1`.

**Mentor checkpoint (suggested):** after E6, swap keys with your mentor and break each other's. After E8, explain one round out loud, with your worksheet next to you. After E19, show how you got through the door, and what stops it.

## Connects to

* **[course3](../course3-securityFoundations/README.md):** 3f shows *that* encryption works, and this track shows *how*. 3g's guessing is back in E2 and E9, and 3c's "switch off what you don't need" in E6.
* **[course2](../course2-networks/README.md):** 2g's HTTPS uses all of it: a key exchange (E4), signatures (E5, E6) and a block cipher (E7 to E10). E20 opens such a connection in Python.
* **[trackA (architecture)](../trackA-architecture/README.md):** the bits and XOR of E3, as electronic gates.
* **[course6 (Git)](../course6-git/README.md):** 6k's SSH keys are a public and a private key, like in E5.
* **[trackB (C)](../trackB-C/README.md):** bytes and letters as numbers.
* **course5**: `%` in Python is E1's clock, and its functions, loops and dictionaries do all the work in part 2.
* **Want to watch the big attacks run?** [WhyIsMyCipherVulnerableBro.rs](https://github.com/meltingscales/WhyIsMyCipherVulnerableBro.rs) shows FREAK, Logjam and SWEET32 live in a terminal, on made-up traffic. Some pictures in this track are inspired by it.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
