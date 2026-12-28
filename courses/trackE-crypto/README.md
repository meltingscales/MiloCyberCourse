# trackE: Cryptography, by hand first

[README](../../README.md) › [Courses](../README.md) › **trackE: cryptography**

> **Later track (optional).** The by-hand part (E1–E11) opens right after [course3](../course3-securityFoundations/README.md). It needs no programming.

Every time you open a website, your computer agrees on a secret with a stranger, in public, in less than a second. In this track you do the same with a pencil, and tiny numbers: make a shared secret, make your own RSA keys, break somebody else's, and push a block through a real kind of cipher, bit by bit.

**Before you start:** [course3](../course3-securityFoundations/README.md), especially [3f (encoding, hashing and encryption)](../course3-securityFoundations/3f_encode_hash_encrypt/README.md).
The math is plus, minus, times and divide. You need paper (with squares is best) and a spreadsheet.
**Total time:** about 8–12 hours, over many sessions. Short ones work best here.

> ⚠️ **By hand is for learning, never for real secrets.** Everything here is tiny on purpose, so that you can also break it. Real data needs well-tested tools with big keys.

## The lessons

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

**Next part (🚧 being written):** the [cryptopals](https://cryptopals.com/) challenges and the basics of TLS, in Python. That part starts after course5.

## The workbench

[`by_hand.py`](by_hand.py) shows every step of every calculation in this track. Do it on paper first, and use the workbench to find the step that went wrong:

```powershell
cd courses\trackE-crypto
py by_hand.py                    # all its commands, with examples
py by_hand.py practice rsa       # a new question each time
```

Check a lesson from the main course folder: `py check.py E1`.

**Mentor checkpoint (suggested):** after E6, swap keys with your mentor and break each other's. After E8, explain one round out loud, with your worksheet next to you.

## Connects to

* **[course3](../course3-securityFoundations/README.md):** 3f shows *that* encryption works, and this track shows *how*. 3g's guessing is back in E2 and E9, and 3c's "switch off what you don't need" in E6.
* **[course2](../course2-networks/README.md):** 2g's HTTPS uses all of it: a key exchange (E4), signatures (E5, E6) and a block cipher (E7 to E10).
* **[trackA (architecture)](../trackA-architecture/README.md):** the bits and XOR of E3, as electronic gates.
* **[course6 (Git)](../course6-git/README.md):** 6k's SSH keys are a public and a private key, like in E5.
* **[trackB (C)](../trackB-C/README.md):** bytes and letters as numbers.
* **course5** (🚧): `%` in Python is E1's clock.
* **Want to watch the big attacks run?** [WhyIsMyCipherVulnerableBro.rs](https://github.com/meltingscales/WhyIsMyCipherVulnerableBro.rs) shows FREAK, Logjam and SWEET32 live in a terminal, on made-up traffic. Some pictures in this track are inspired by it.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
