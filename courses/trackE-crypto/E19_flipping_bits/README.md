# E19: Change a message without the key

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E19: change a message without the key**

**Time:** 50–80 min · **Before you start:** [E18: read a secret without the key](../E18_ecb_byte_by_byte/README.md)

**Ready?** Can you draw how CBC decrypts two blocks? If not, look at the picture in part 2 of [E17](../E17_padding_and_cbc/README.md).

> **Only your own programs.** You attack a small program on your own computer, which was written for this. Trying the same on somebody else's system is a crime in most countries, even if nothing breaks ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E18: what stopped the attack on the badge printer?
   <details><summary>Answer</summary>CBC with a random start value: the same name then gives another result every time, so there's nothing to compare.</details>
2. From E17: what do you do with a block after decrypting it, in CBC?
   <details><summary>Answer</summary>XOR it with the encrypted block before it.</details>
3. From 3f: what does a hash tell you about a file?
   <details><summary>Answer</summary>If it's still the same. The smallest change gives a completely different hash.</details>

## Why it matters
Most people think: if it's encrypted, nobody can change it. That's wrong. In this lesson, a guest makes their card into an admin card, without the key and without reading it. In 2018, the attack **EFAIL** changed encrypted emails in this way, so that the mail program sent the readable text to the attacker.

## You will be able to
- change one letter inside an encrypted message, on purpose
- explain why encrypted doesn't mean unchanged
- put a seal on a message, and check it

## New words
- **[HMAC](../../course0-computerFoundations/GLOSSARY.md#hmac)**: a hash that's made with a key. Only somebody with the key can make it, or check it.
- **[authenticated encryption](../../course0-computerFoundations/GLOSSARY.md#authenticated-encryption)**: encryption and a seal in one step.

## The idea

**1. One byte, two effects.** In CBC, each encrypted block is used twice: it goes through "decrypt" and becomes its own text, and it's mixed into the *next* block with XOR. What if somebody changes one byte of it?

![Four boxes in a row: the start value and three encrypted blocks. One byte of block 1 is changed. Below, the text of block 1 is garbage. In block 2 only one letter is new, so 20 chairs became 90 chairs. Block 3 is unchanged](flip.svg)

In words: the text of the *same* block turns into garbage, because AES turns a small change into a big one. But in the *next* block only one letter changes, at the same place, because XOR changes bit by bit. And the attacker decides which letter comes out.

How? It's E13's "two of them give the third". If you know the old letter, then

*new byte = old byte XOR old letter XOR new letter*

The old letter cancels out, and the new one stays.

**2. The start value makes no garbage.** The first block of the text is mixed with the start value. That one is never decrypted, only mixed in. So if you change a byte *there*, one letter of the first block changes, and there's no garbage at all. Nobody notices anything.

The message has the start value in front (16 bytes), and then the blocks. So the byte to change is always one block earlier than the letter, and this makes the counting easy: for the letter at place `p` of the text, change the byte at place `p` of the *message*.

**3. The answer is a seal.** Can't we put a hash behind it (3f)? The attacker changes the message, and simply calculates a new hash. Everybody can. So we need a hash that takes a key: an [HMAC](../../course0-computerFoundations/GLOSSARY.md#hmac). (The letters stand for "hash-based message authentication code".)

![A sealed message: the start value, the encrypted blocks, and a seal of 32 bytes behind them. The seal covers the first two parts](seal.svg)

In words: the seal is calculated from the start value and all the blocks, with a second key. If anything changes, the seal doesn't fit any more. And without the seal key, nobody can make a new one.

```python
import hashlib, hmac
hmac.new(seal_key, message, hashlib.sha256).digest()     # 32 bytes
hmac.compare_digest(a, b)                                # like a == b, but it always takes the same time
```

Why not `==`? It stops at the first difference, and somebody with a good stopwatch could learn how many bytes were right.

The order matters. **First check the seal, then decrypt.** If the seal is wrong, throw the message away, and don't even look inside.

**4. In real life: both at once.** Doing it yourself, it's easy to forget the seal, or to do it in the wrong order. Modern modes do both in one step. That's called [authenticated encryption](../../course0-computerFoundations/GLOSSARY.md#authenticated-encryption), and the one you'll meet most is **AES-GCM** (E10 named it). You'll see it in the next lesson, in a real connection.

## Demo
**Where:** this lesson's folder (`E19_flipping_bits`). **Goal:** make 90 chairs out of 20. Run `py demo.py`. **You should see:**

```text
b'order from Milo:'
b'20 chairs, pleas'
b'to room 4 today.'

b'\x832\xdf^%8f$\xe0\x92"\x8c\x9f\x01b\xe4'
b'90 chairs, pleas'
b'to room 4 today.'
```

First the three blocks of the original, and then those of the changed message. Then come the two seals. They have nothing in common, so the change would be noticed.

Change the `"9"` in [`demo.py`](demo.py), and then the place 16. Which place makes `room 4` into `room 7`?

## More examples

Three small programs about changing and sealing, and one question for a pencil. Only if you want them.

**1. Why the old letter cancels out.** Inside CBC, a byte of the text is "what comes out of AES" XOR "the encrypted byte before". Let's take one letter, and pretend that we can see everything:

```python
before = 200                          # the encrypted byte: the attacker sees it, and can change it
from_aes = before ^ ord("n")          # the attacker never sees this one
print("the text was:", chr(from_aes ^ before))

changed = before ^ ord("n") ^ ord("y")
print("and now it's:", chr(from_aes ^ changed))
```

```text
the text was: n
and now it's: y
```

The attacker used only `before`, the old letter and the new one. They never needed `from_aes`, and never the key.

**2. The attacker has to know the old letter.** They believe that there's a `5`, and want a `9`. But there's a `6`:

```python
real, believed, wanted = "6", "5", "9"
print(chr(ord(real) ^ ord(believed) ^ ord(wanted)))
```

```text
:
```

Not a 9, but a sign that makes no sense there. So the attack lives from known text: forms, headers, and cards that always start in the same way. But don't rely on it. A seal stops both, the good guess and the bad one.

**3. A hash isn't a seal.** The attacker changes a payment, and puts the right hash behind it:

```python
import hashlib
import hmac

changed = b"pay 90 to Mallory"
hash_from_attacker = hashlib.sha256(changed).digest()
print("hash fits:", hash_from_attacker == hashlib.sha256(changed).digest())

seal_from_attacker = hmac.new(b"a guess", changed, hashlib.sha256).digest()
right = hmac.new(b"the real seal key", changed, hashlib.sha256).digest()
print("seal fits:", hmac.compare_digest(seal_from_attacker, right))
```

```text
hash fits: True
seal fits: False
```

Anybody can calculate a hash. For the seal, you need the key.

**4. Now you.** An encrypted order has the start value in front, and its text has 64 letters. The number of the room starts at place 52 of the *text*. Which byte of the message does an attacker change? And which letters of the order become garbage?

<details><summary>Answer</summary>

Byte <strong>52</strong> of the message: the start value moves everything by one block, and the change works one block later. The two cancel out. Bytes 48 to 63 of the message are the third encrypted block, and that one holds the text from place 32 to 47. So these 16 letters turn into garbage. If a person reads the order, they'd notice. A program that only looks for the room number wouldn't.

</details>

## Your turn
[`door.py`](door.py) makes cards for guests, and reads them. Every card has the text `level=guest;name=...;`, encrypted with CBC. Fill in the four functions in [`exercise.py`](exercise.py):

1. `change(message, place, old, new)`: change some letters inside.
2. `upgrade(card)`: make a guest card into an admin card.
3. `seal(message, seal_key)`: put an HMAC behind the message.
4. `open_sealed(sealed, seal_key)`: check it, and give back the message, or raise an error.

With all four, `py exercise.py` first gets through the door as admin, and then the seal stops the same trick. Check from the main course folder: `py check.py E19`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `TypeError: 'bytes' object does not support item assignment` | bytes can't be changed | make a list, change the list, and make bytes again |
| the door reads a word that's neither guest nor admin | the place is off by one, or only some letters were changed | count from 0: `l` is place 0 |
| the level turns into garbage | you changed the *encrypted* block, not the start value | the place in the text is the place in the message |
| the changed card still gets through | the seal is made, but not compared | `hmac.compare_digest(sealed[-32:], right)` |
| `ValueError` also for good messages | the seal was calculated from too much | only from the message, without the last 32 bytes |

If you've been at this for more than 160 minutes, stop and ask your mentor; that's information, not failure. For everything else: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. (The last one needs your own program.) Save, then check from the main course folder: `py check.py E19`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

"The cookie is encrypted, so the user can't change their role in it." What's wrong with this?

<details><summary>One good answer</summary>Encryption stops people from reading it, not from changing it. With CBC you can even choose which letter comes out. The cookie needs a seal, for example an HMAC, or a mode like AES-GCM that has one built in. And the server checks it before anything else.</details>

## Stop point
✅ Good place to stop, or carry on with [E20: TLS: everything together](../E20_tls/README.md).

## Optional challenge
Read about [EFAIL](https://efail.de/), and find the word "malleability": it's what you did here. The matching puzzles are cryptopals [13](https://cryptopals.com/sets/2/challenges/13) and [16](https://cryptopals.com/sets/2/challenges/16). (Not graded.)

---
← [E18: read a secret without the key](../E18_ecb_byte_by_byte/README.md) · Next: **[E20: TLS: everything together →](../E20_tls/README.md)**
