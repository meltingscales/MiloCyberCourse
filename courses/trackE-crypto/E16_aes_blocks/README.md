# E16: AES, block by block

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E16: AES, block by block**

**Time:** 45–70 min · **Before you start:** [E15: break a key that repeats](../E15_break_repeating_key/README.md), and [E10](../E10_blocks_and_patterns/README.md) for the idea of ECB

**Ready?** Can you say what a slice like `data[16:32]` takes? If not, look at the table in [E12](../E12_bytes/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E15: how did you find the length of the key?
   <details><summary>Answer</summary>Move the message over itself, and count equal bytes. At the length of the key, there are clearly more.</details>
2. From E9: how many bits does the shortest key of AES have, and why is that enough?
   <details><summary>Answer</summary>128. Every bit doubles the work, so nobody can try them all.</details>
3. From 5o: what's special about a set?
   <details><summary>Answer</summary>It has everything only once.</details>

## Why it matters
AES itself has never been broken in practice. The mistakes happen around it. In 2020, researchers looked at the video calls of Zoom, and found AES in exactly the mode that E10 warned about. In this lesson you use AES, and write the small program that finds this mistake.

## You will be able to
- encrypt and decrypt one block with AES in Python
- decrypt a longer message block by block
- spot ECB in encrypted data, without the key

## New words
- **[block mode](../../course0-computerFoundations/GLOSSARY.md#block-mode-ecb-cbc)**: how a cipher goes from one block to the next. You know it from E10. New is that you program one.

## The idea

**1. AES is a box with two inputs.** 16 bytes go in, and with a key of 16 bytes, 16 other bytes come out. Inside are the steps from E8: replace with a box, shuffle, mix, XOR with a round key, ten times.

```mermaid
flowchart LR
    B["block<br>16 bytes"] --> A["AES<br>10 rounds"] --> C["encrypted block<br>16 bytes"]
    K["key<br>16 bytes"] --> A
```

In words: a block and a key go in, an encrypted block comes out. With the same key, the box also works backwards.

Python has no AES of its own. The track has a small one, [`aes_block.py`](../aes_block.py). Have a look: you'll recognize the steps.

```python
from aes_block import encrypt_block, decrypt_block
encrypt_block(b"gate 4 is open..", key)
```

> **For learning, never for real secrets.** `aes_block.py` is right (we compare it with the official examples), but slow, and it doesn't hide how long it takes. Real programs use a well-tested library, such as `cryptography` for Python.

**2. More than one block: ECB.** A message is longer than 16 bytes, so you cut it into pieces. `range(0, 48, 16)` gives 0, 16 and 32: the places where the blocks start. If you encrypt each piece by itself, that's **ECB**, and equal pieces give equal results:

![An umbrella, drawn with small squares. Encrypted with ECB, the colors are different, but the umbrella is still there. With CBC there's only noise](umbrella.svg)

In words: each small square is one block, and this time it's real AES. The picture has only two kinds of blocks, so ECB gives only two kinds of results, and you still see the umbrella. In CBC, all 384 blocks are different.

A longer key doesn't help. Same block, same key, same result.

**3. Spotting it.** That's bad for the owner, and handy for you. You don't need the key to see that blocks repeat. For a normal cipher mode, two equal blocks are practically impossible. So: cut the data into blocks, and count how many of them were there before. A **set** has everything only once ([5o](../../course5-pythonFromZero/5o_tuples_sets/README.md)), so *all blocks* minus *different blocks* is what you want.

It only works in one direction. Repeated blocks mean ECB. *No* repeated blocks can also mean that the text itself had none.

## Demo
**Where:** this lesson's folder (`E16_aes_blocks`). **Goal:** see that one letter changes a whole block, and that a picture stays a picture. Run `py demo.py`. **You should see:**

```text
key: 16 bytes
a817db981fd4093ad7698d6ebaedca39
db8054b691ce605ab1523e1f8000a29d
back: b'gate 4 is open..'
```

The two texts were `gate 4 is open..` and `gate 5 is open..`: one letter differs, and nothing in the result looks alike. After that comes a tree. Each letter that you see stands for one *encrypted* block. Change the key, and run it again: is the tree gone?

## More examples

Optional reading about blocks. The programs need nothing from the track's folder.

**1. When the message doesn't fit.** 40 bytes, cut into blocks:

```python
data = b"x" * 40
for start in range(0, len(data), 16):
    print("from", start, "->", len(data[start:start + 16]), "bytes")
```

```text
from 0 -> 16 bytes
from 16 -> 16 bytes
from 32 -> 8 bytes
```

A slice that goes past the end gives you what's there, without an error. But AES wants 16. `encrypt_block` would refuse the last piece with `a block has 16 bytes, but this one has 8`. E17 shows how to fill it up.

**2. Equal lines, and no equal blocks.** Three times the same line, with 17 characters each:

```python
data = b"pay 100 to Milo!\n" * 3
for start in range(0, len(data), 16):
    print(data[start:start + 16])
```

```text
b'pay 100 to Milo!'
b'\npay 100 to Milo'
b'!\npay 100 to Mil'
b'o!\n'
```

The text repeats every 17 bytes, and the blocks begin every 16 bytes. So each block starts at another place of the line, and no two are equal. ECB would show nothing here, although the message is full of repetition. One character less in the line, and all three blocks would be the same.

**3. Swapping blocks.** A payment consists of three blocks: who pays, who gets the money, how much. It's encrypted with ECB:

| | Block 1 | Block 2 | Block 3 |
|---|---|---|---|
| the message | `Ada` | `Ben` | `100 euros` |
| on the line | `81f3...` | `c02e...` | `5b77...` |
| changed on the way | `c02e...` | `81f3...` | `5b77...` |
| what the bank reads | `Ben` | `Ada` | `100 euros` |

(Made-up blocks.) Somebody swapped two blocks, without the key and without reading a word. Now Ben pays Ada. Every block is correct by itself, so the bank sees no error. ECB doesn't only show too much. It also doesn't notice when somebody plays with the pieces.

**4. Now you.** Your colleague uses a German sentence as a key, counts 16 letters, and gets `ValueError: this key has 17 bytes, but it needs 16`. Why? And is a sentence a good key at all?

```python
key = "Zürich in winter"
print(len(key), len(key.encode("utf-8")))
```

<details><summary>Answer</summary>

```text
16 17
```

The ü needs two bytes (E12). AES counts bytes, not letters. And no: a sentence is easier to guess than 16 random bytes. For a real key, <code>secrets.token_bytes(16)</code> is the right tool, and then nobody has to count letters either.

</details>

## Your turn
Fill in the three functions in [`exercise.py`](exercise.py):

1. `ecb_decrypt(data, key)`: block by block, with `decrypt_block`.
2. `count_repeats(data)`: how many blocks were there before?
3. `find_ecb(messages)`: which message was made with ECB?

You have the key for [`letter.hex`](letter.hex). For [`messages.txt`](messages.txt) you don't, and you don't need it. Run `py exercise.py`, and then check from the main course folder: `py check.py E16`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `ValueError: a block has 16 bytes, but this one has 1` | you gave one byte, or all the data | `data[start:start + 16]` |
| `ValueError: this key has 15 bytes, but it needs 16` | a letter of the key is missing | count the letters, spaces too |
| `TypeError: can only concatenate str (not "bytes") to str` | the result started as a text | start with `result = b""` |
| `TypeError: 'int' object is not iterable` | `set` got a number | `set(pieces)` wants the list of blocks |
| `ModuleNotFoundError: No module named 'aes_block'` | the `sys.path` line is gone, or the file was moved | put the line back (E15, part 4) |

If you've been at this for more than 140 minutes, stop and ask your mentor; that's information, not failure. For everything else: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. (The last one needs your own program.) Save, then check from the main course folder: `py check.py E16`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A company says: "Our app uses AES, the same encryption as the army." What do you ask?

<details><summary>One good answer</summary>Which mode do you use? With ECB, equal blocks stay equal, and patterns can be seen without the key. AES is only the box. What matters is how the blocks are put together, and where the key comes from.</details>

## Stop point
✅ Good place to stop, or carry on with [E17: padding and CBC](../E17_padding_and_cbc/README.md).

## Optional challenge
Read [what the researchers found at Zoom](https://citizenlab.ca/2020/04/move-fast-roll-your-own-crypto-a-quick-look-at-the-confidentiality-of-zoom-meetings/). (Zoom has changed it since.) The matching puzzles are cryptopals [7](https://cryptopals.com/sets/1/challenges/7) and [8](https://cryptopals.com/sets/1/challenges/8). (Not graded.)

---
← [E15: break a key that repeats](../E15_break_repeating_key/README.md) · Next: **[E17: padding and CBC →](../E17_padding_and_cbc/README.md)**
