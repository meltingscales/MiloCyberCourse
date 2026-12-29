# E17: Padding and CBC

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E17: padding and CBC**

**Time:** 50–80 min · **Before you start:** [E16: AES, block by block](../E16_aes_blocks/README.md)

**Ready?** Can you write the loop that cuts data into blocks of 16 bytes? If not, look at [E16](../E16_aes_blocks/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E16: how can you spot ECB without the key?
   <details><summary>Answer</summary>Cut the data into blocks. If some are equal, it's ECB.</details>
2. From E10: what does CBC do with a block before encrypting it?
   <details><summary>Answer</summary>XOR it with the encrypted block before it. So equal blocks give different results.</details>
3. From 5p: what do <code>try</code> and <code>except</code> do?
   <details><summary>Answer</summary>Python tries the lines under try. If there's an error, it goes on under except, and the program doesn't stop.</details>

## Why it matters
Two things were missing in E16. Real messages don't have exactly 16, 32 or 48 bytes. And equal blocks must not look equal. With padding and CBC you have a complete cipher, the way millions of programs used it for many years.

## You will be able to
- fill up a message to whole blocks, and take the filling away
- decrypt CBC in Python
- say what the start value is for

## New words
- **[padding](../../course0-computerFoundations/GLOSSARY.md#padding)**: extra bytes behind a message. In E6 they made RSA unpredictable. Here they fill the last block.
- **[start value (IV)](../../course0-computerFoundations/GLOSSARY.md#start-value-iv)**: 16 random bytes that CBC mixes into the first block. In English texts it's mostly called IV, *initialization vector*.

## The idea

**1. Padding: fill it up, and say how much.** AES wants 16 bytes, always. If the last block has only 12, you add 4. But how does the reader know what to throw away? Easy: every added byte has the *number* of added bytes as its value.

![GREEN BOTTLE has 12 letters, so four bytes with the value 4 are added. TWO GREEN BOTTLE has 16 letters, so a whole block of sixteen bytes with the value 16 is added](padding.svg)

In words: 4 bytes are missing, so add 4, 4, 4, 4. If nothing is missing, add a whole block of sixteens. That looks wasteful, but the reader always looks at the last byte. There must always be something to throw away.

This makes it possible to check the padding, too: if the last byte is 4, then the last *four* bytes must all be 4. If not, something is wrong with the message, or with the key.

When a function gets something it can't work with, it can raise an error itself, instead of giving back nonsense:

```python
raise ValueError("wrong padding")
```

The program then stops there, just as with `int("twelve")`, unless somebody catches the error with `try` and `except`.

**2. CBC backwards.** In E10 you saw how CBC encrypts: XOR the block with the encrypted one before it, then encrypt. The way back is the same in the opposite order: first decrypt, then XOR.

```mermaid
flowchart LR
    C1["encrypted<br>block 1"] --> D1["decrypt"] --> X1(("XOR")) --> P1["text 1"]
    S["start value"] --> X1
    C2["encrypted<br>block 2"] --> D2["decrypt"] --> X2(("XOR")) --> P2["text 2"]
    C1 --> X2
```

In words: decrypt block 1, and XOR it with the start value. Decrypt block 2, and XOR it with the *encrypted* block 1. And so on. The padding goes away at the very end, when all blocks are together.

In a loop, you need one variable that remembers "the block before". It starts with the start value, and gets a new value at the end of each round.

**3. The start value.** The first block has nothing before it, so it gets a [start value](../../course0-computerFoundations/GLOSSARY.md#start-value-iv). It has to be new and unpredictable for every message: `secrets.token_bytes(16)` gives 16 good random bytes. (`random` is fine for games, but its numbers can be predicted.) Then the same message looks different every time you send it.

It isn't secret. The reader needs it, so it's sent along, usually in front: the first 16 bytes are the start value, and the rest is the message. `message[:16]` and `message[16:]` take them apart. Without a number on the left, a slice starts at the beginning. Without one on the right, it goes to the end. `data[-1]` is the last byte, and `data[-4:]` are the last four.

## Demo
**Where:** this lesson's folder (`E17_padding_and_cbc`). **Goal:** see the padding, and three equal blocks that don't look equal. Run `py demo.py`. **You should see:**

```text
26 bytes, so we add 6
b' at eight.\x06\x06\x06\x06\x06\x06'
block: de11c511d6c62a6f0014e7497a2e8731
block: aee60da983bca547c53b411f16bd0f5e
block: a143d459d284ebbd14f7f3067b5bc406
```

`\x06` is one byte with the value 6. The three blocks have the same text. The last two lines of the output are different every time: the same message with two random start values.

Read `cbc_encrypt` in [`demo.py`](demo.py) line by line. Your exercise is the way back.

## More examples

For a second look at padding, and at the direction of the arrows in CBC. Not needed if both are clear.

**1. How many bytes are missing?**

```python
for size in (1, 13, 15, 20):
    print(size, "bytes, add", 16 - size % 16)
```

```text
1 bytes, add 15
13 bytes, add 3
15 bytes, add 1
20 bytes, add 12
```

20 is one full block and 4 bytes of the next, so 12 are missing. The remainder looks only at the last block.

**2. Why not simply fill up with zeros?** A program pads with the digit `0`, and later takes away all zeros at the end. `rstrip` does that:

```python
text = b"Total: 500"
padded = text + b"0" * 6
print(padded)
print(padded.rstrip(b"0"))
```

```text
b'Total: 500000000'
b'Total: 5'
```

500 became 5. The reader can't know which zeros were yours. With real padding, the last byte says exactly how many to take away, and nothing is guessed.

**3. CBC with small numbers.** To see the way back, we take blocks of one number, and a toy cipher: "encrypt" adds 5, "decrypt" takes 5 away. The start value is 9, and the message is 12, 12, 7:

| | Block 1 | Block 2 | Block 3 |
|---|---|---|---|
| XOR with the one before | 12 XOR 9 = 5 | 12 XOR 10 = 6 | 7 XOR 11 = 12 |
| encrypt (+5) | **10** | **11** | **17** |
| *back:* decrypt (−5) | 5 | 6 | 12 |
| XOR with the *encrypted* one before | 5 XOR 9 = 12 | 6 XOR 10 = 12 | 12 XOR 11 = 7 |

12 comes twice, and the results differ. On the way back, you use 9, 10 and 11 again: the start value and the *encrypted* blocks. A typical mistake is to use the decrypted ones.

**4. Now you.** The same encrypted message arrives: 10, 11, 17. But the reader has a wrong start value: 8 in place of 9. Which numbers do they read? Is the whole message lost?

<details><summary>Answer</summary>

5 XOR 8 = 13, so the first number is wrong. The others don't use the start value at all: 6 XOR 10 = 12 and 12 XOR 11 = 7 are still right. So they read <strong>13, 12, 7</strong>. When only the beginning of a message is garbage, look at the start value first.

</details>

## Your turn
Fill in the three functions in [`exercise.py`](exercise.py):

1. `pad(data)`: fill it up.
2. `unpad(data)`: take it away again, and raise a `ValueError` if it's wrong.
3. `cbc_decrypt(data, key, start)`: the whole way back.

`py exercise.py` decrypts [`report.hex`](report.hex). Then check from the main course folder: `py check.py E17`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| a message of 16 bytes gets no padding | you treat "nothing is missing" as a special case | leave it out: `16 - 16 % 16` is 16, and that's right |
| `bytes(5)` gives five zeros | a number in brackets means "that many zeros" | `bytes([5])` is one byte with the value 5 |
| the first block is right, the others are garbage | the "block before" is never changed, or it's the *decrypted* one | at the end of the round: `before = block` |
| only the first block is garbage | the start value is wrong | the first 16 bytes of the message, not the key |
| `ValueError: wrong padding` for a good message | a wrong key, or you took the padding away in every round | only once, after the loop |

If you've been at this for more than 160 minutes, stop and ask your mentor; that's information, not failure. For everything else: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. (The last one needs your own program.) Save, then check from the main course folder: `py check.py E17`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does CBC need a new random start value for every message, if it isn't even secret?

<details><summary>One good answer</summary>Without it, the same message with the same key would give the same result every time. Somebody who listens would see "that's the same message as yesterday". The random start changes the first block, and through the chain all the others.</details>

## Stop point
✅ Good place to stop, or carry on with [E18: read a secret without the key](../E18_ecb_byte_by_byte/README.md).

## Optional challenge
A server that tells everybody "wrong padding" gives away a little bit about the text, each time. In 2014, the attack **POODLE** used something like that to read a cookie out of old HTTPS connections, one byte after the other. Look it up. The matching puzzles are cryptopals [9](https://cryptopals.com/sets/2/challenges/9), [10](https://cryptopals.com/sets/2/challenges/10) and [15](https://cryptopals.com/sets/2/challenges/15). (Not graded.)

---
← [E16: AES, block by block](../E16_aes_blocks/README.md) · Next: **[E18: read a secret without the key →](../E18_ecb_byte_by_byte/README.md)**
