# E13: XOR in Python

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E13: XOR in Python**

**Time:** 40–60 min · **Before you start:** [E12: bytes, hex and Base64 in Python](../E12_bytes/README.md)

**Ready?** What does `b"AB"[1]` give you, and what does `bytes([66])` give? If you're not sure, reread [E12](../E12_bytes/README.md).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E12: what do you get from one place of a row of bytes, like <code>data[0]</code>?
   <details><summary>Answer</summary>A number from 0 to 255.</details>
2. From E3: what happens if you XOR twice with the same key?
   <details><summary>Answer</summary>You get the original back. The same step encrypts and decrypts.</details>
3. From 5d: what does <code>%</code> give you?
   <details><summary>Answer</summary>What's left after dividing: 17 % 5 is 2.</details>

## Why it matters
XOR with a short key is the cipher that people make when they make one themselves. A lot of malware hides its texts that way, too, because it's one line of code. You'll write it, and then see how little it takes to get the key back.

## You will be able to
- XOR numbers and bytes in Python
- use a short key for a long message
- get the key back when you know how the message starts

## New words
- **[repeating key](../../course0-computerFoundations/GLOSSARY.md#repeating-key)**: a key that's shorter than the message, and starts again when it's used up.
- **[known plaintext](../../course0-computerFoundations/GLOSSARY.md#known-plaintext)**: a piece of the message that the attacker already knows, or can guess.

## The idea

**1. XOR is one sign: `^`.** In E3 you compared eight bits by hand. Python does all eight at once:

```python
72 ^ 53        # 125: the H from E3, with its key
125 ^ 53       # 72: and back
```

0 differs from a bit only when that bit is 1. So XOR with 0 changes nothing, and a number XOR itself is 0.

**2. Many bytes: a loop.** `^` works on numbers, not on whole rows of bytes. So you go through them one by one, collect the results in a list (that's "before, during, after" from [5j](../../course5-pythonFromZero/5j_for_loops/README.md)), and make bytes of it at the end:

```python
result = []
for i in range(len(a)):
    result.append(a[i] ^ b[i])
encrypted = bytes(result)
```

**3. The key is too short: start again.** A one-time pad has a key as long as the message. That's a nuisance, so people take a short word and repeat it. Which letter of the key belongs to place `i`? It's E1's clock: the remainder. `i % len(key)` goes 0, 1, 2, 0, 1, 2 ...

![The message MEET AT 9 with its places 0 to 8. Below it the remainders 0 1 2 0 1 2 0 1 2, and the key letters f o x f o x f o x](repeat.svg)

In words: the message has 9 places, and the key `fox` has 3. The remainders run in circles, 0, 1, 2, and so do the letters of the key.

**4. Three things, and two of them give the third.**

```mermaid
flowchart LR
    M["message"] --> X(("XOR"))
    K["key"] --> X
    X --> E["encrypted"]
    E --> Y(("XOR"))
    M2["message<br>(a known piece)"] --> Y
    Y --> K2["the key!"]
```

In words: message XOR key gives the encrypted text. Message XOR encrypted gives the key. So whoever knows a piece of the message gets that piece of the key.

And people know a lot. Letters start with "Dear", web pages with `<!DOCTYPE html>`, and many files with the same few bytes. This is called [known plaintext](../../course0-computerFoundations/GLOSSARY.md#known-plaintext). In E3 it was a danger when a key was used for two messages. A key that repeats is used many times in *one* message: if you know as many letters as the key is long, you can read everything.

## Demo
**Where:** this lesson's folder (`E13_xor_in_python`). **Goal:** see the key run in circles, and come back out. Run `py demo.py`. **You should see:**

```text
one byte: 125  and back: 72
T  84  XOR  s 115  =   39
E  69  XOR  u 117  =   48
A  65  XOR  n 110  =   47
```

... and so on, and at the end:

```text
encrypted: 27302f53343a5341
a letter of the key: s
a letter of the key: u
a letter of the key: n
```

Open [`demo.py`](demo.py) and find the two places with `^`. `ord` and `chr` are helpers: `ord("H")` is 72, and `chr(72)` is `"H"`.

## More examples

More to try out, if you like. The last one is a real surprise for many people.

**1. The sign `^` isn't "to the power of".** In a spreadsheet, and in E1, `5^2` means 5 × 5. Not in Python:

```python
print(5 ^ 2)
print(5 ** 2)
```

```text
7
25
```

5 is 101 and 2 is 010. They differ in all three places, so XOR gives 111, which is 7. You get no error, only a strange number.

**2. Which letters share a key letter?** The key is `ink`, and the message is long:

```python
key = "ink"
for place in (0, 1, 2, 3, 30, 31, 299):
    print(place, "->", key[place % len(key)])
```

```text
0 -> i
1 -> n
2 -> k
3 -> i
30 -> i
31 -> n
299 -> k
```

Places 0, 3 and 30 all use the `i`. If the message has an `e` at each of them, all three encrypted bytes are equal. You'll use that in E15.

**3. A file full of zeros.** Many files have long rows of bytes with the value 0: empty space at the end, for example. A cheap piece of malware hides its files with XOR and the key `otter`:

```python
result = []
for letter in b"otterotterotter":       # the key, again and again
    result.append(0 ^ letter)           # the file has only zeros here
print(bytes(result))
```

```text
b'otterotterotter'
```

XOR with 0 changes nothing, so the key itself stands in the encrypted file, for everybody to read. Analysts look for such repeated words first.

**4. Now you.** "One lock is good, two are better." Somebody encrypts each byte with the key 20, and then the result again with the key 9. Is that harder to break? Guess, and then compare the two numbers:

```python
letter = 65
twice = (letter ^ 20) ^ 9
once = letter ^ 29
print(twice, once)
```

<details><summary>Answer</summary>

```text
92 92
```

It's the same. 20 XOR 9 is 29, so the two keys work like <em>one</em> key: 29. An attacker who tries all keys of one byte finds it just as fast as before. Two locks only help when they don't melt together into one.

</details>

## Your turn
Fill in the three functions in [`exercise.py`](exercise.py):

1. `xor_bytes(a, b)`: two rows of bytes with the same length.
2. `repeat_key(data, key)`: the key starts again when it's used up.
3. `find_key(encrypted, known_start, key_length)`: get the key from a message whose start you know.

[`letter.hex`](letter.hex) is an encrypted letter. We only know that it starts with "Dear colleague", and that the key has 6 letters. When your functions work, `py exercise.py` prints the key and the letter. Then check from the main course folder: `py check.py E13`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `TypeError: unsupported operand type(s) for ^: 'bytes' and 'bytes'` | `^` got two rows of bytes | take one place of each: `a[i] ^ b[i]` |
| `IndexError: index out of range` | the key is used up | `key[i % len(key)]` |
| `TypeError: 'str' object cannot be interpreted as an integer` | there are letters in your list, and `bytes()` wants numbers | leave the numbers as they are, without `chr` |
| a gigantic number | `**` is "to the power of" | XOR is `^` |
| the first letters are right, and then it's garbage | the length of the key is wrong, or it doesn't start again | count the letters of the key |

If you've been at this for more than 120 minutes, stop and ask your mentor; that's information, not failure. For everything else: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. (The last one needs your own program.) Save, then check from the main course folder: `py check.py E13`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A colleague encrypts files with XOR and the name of the company, again and again. What do you say?

<details><summary>One good answer</summary>Many files start with the same known bytes. Somebody XORs those with the encrypted file, and sees the key. Then all files are open. For real files, use a known tool with AES.</details>

## Stop point
✅ Good place to stop, or carry on with [E14: break a key of one byte](../E14_break_one_byte/README.md).

## Optional challenge
Encrypt your `demo.py` with your own function, and write the result in Base64 (E12). Can you get the file back? The matching puzzles are cryptopals [2](https://cryptopals.com/sets/1/challenges/2) and [5](https://cryptopals.com/sets/1/challenges/5). (Not graded.)

---
← [E12: bytes, hex and Base64 in Python](../E12_bytes/README.md) · Next: **[E14: break a key of one byte →](../E14_break_one_byte/README.md)**
