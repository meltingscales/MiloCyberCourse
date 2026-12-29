# E12: Bytes, hex and Base64 in Python

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E12: bytes, hex and Base64 in Python**

**Time:** 40–60 min · **Before you start:** all of the by-hand part ([E1](../E1_clock/README.md) to [E11](../E11_assessment/README.md)), and course5 up to [5t](../../course5-pythonFromZero/5t_debugging/README.md)

**Ready?** Can you write a function that gets a text and gives back a list? If not, reread [5m](../../course5-pythonFromZero/5m_return_values/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E9: why may everybody know how AES works?
   <details><summary>Answer</summary>Only the key is secret. A method that many people tried to break, and couldn't, is worth more than a secret one.</details>
2. From 3f: which of the three can be turned back by anybody: encoding, hashing or encryption?
   <details><summary>Answer</summary>Encoding. It's only another way of writing the same thing.</details>
3. From 5i: which index does the first entry of a list have?
   <details><summary>Answer</summary>0.</details>

## Why it matters
So far you did cryptography with paper. From here on, Python does the calculating, and you break real things. Ciphers don't work with letters, but with bytes. And encrypted data has to travel through emails and web pages, so it's written in hex or Base64. Attackers use the same trick to hide their commands, and part of the job is to open them.

## You will be able to
- turn a text into bytes, and back
- read and write hex and Base64 in Python
- take one byte or a piece out of a row of bytes

## New words
- **[byte](../../course0-computerFoundations/GLOSSARY.md#byte)**: eight bits, so a number from 0 to 255.
- **[hex](../../course0-computerFoundations/GLOSSARY.md#hexadecimal-hex)**: numbers with 16 digits: 0 to 9, then a to f. Two hex digits are exactly one byte.
- **[Base64](../../course0-computerFoundations/GLOSSARY.md#base64)**: writing any bytes with 64 harmless characters.

## The idea

**1. Letters and bytes are two things.** A string has letters. A file, a network and a cipher only know **[bytes](../../course0-computerFoundations/GLOSSARY.md#byte)**: numbers from 0 to 255. The rule that says which letter gets which bytes is called UTF-8. For normal English letters it's the numbers from E3 (A is 65). Letters like ü or é need two bytes.

```python
data = "Tür".encode("utf-8")     # text -> bytes
text = data.decode("utf-8")      # bytes -> text
```

| You write | You get | |
|---|---|---|
| `list(data)` | `[84, 195, 188, 114]` | all the numbers |
| `data[0]` | `84` | one place: a **number** |
| `data[0:2]` | `b'T\xc3'` | a piece from place 0 up to, but not including, place 2: **bytes** again |
| `len(data)` | `4` | bytes, not letters |
| `bytes([84, 114])` | `b'Tr'` | the other way: from a list of numbers to bytes |

A `b` in front of the quotes makes bytes directly: `b"Tr"`. When Python shows bytes, it writes a letter where it can, and `\x` with two hex digits where it can't. So `b'T\xc3'` is two bytes, not five.

`bytes` is a type hint, too. `def open_it(data: bytes) -> str:` wants bytes and gives back a text. From here on, look at the hints before you call a function: `str` is a text, `bytes` is a row of bytes, and `int` can be one single byte. If you have one and need another, the table shows how to change it.

**2. Hex: two digits for each byte.** In [hex](../../course0-computerFoundations/GLOSSARY.md#hexadecimal-hex), one digit goes up to 15: after 9 come a (10), b, c, d, e and f (15). The first digit counts 16 times, and the second one once: `54` is 5 × 16 + 4 = 84, the T. Every byte has exactly two digits, so nobody needs a comma in between.

```python
data.hex()                       # '54c3bc72'
bytes.fromhex("54c3bc72")        # and back. Spaces between the bytes are fine
```

**3. Base64: 3 bytes, 4 characters.** [Base64](../../course0-computerFoundations/GLOSSARY.md#base64) takes 3 bytes, which are 24 bits, and cuts them into 4 groups of 6 bits. Each group is a number from 0 to 63, and each number has its own character:

![The word Sun: the bytes 83, 117 and 110 are 24 bits. Cut into groups of six they are the numbers 20, 55, 21 and 46, which are written U, 3, V and u](base64.svg)

In words: `Sun` has the bytes 83, 117 and 110. Their 24 bits in groups of six give 20, 55, 21 and 46. In Base64's alphabet, these are `U`, `3`, `V` and `u`. So `Sun` becomes `U3Vu`.

If the last group has only 1 or 2 bytes, the result is filled up with `=`. So the length is always a multiple of 4.

```python
import base64
base64.b64encode(b"Sun")         # b'U3Vu'   (bytes in, bytes out)
base64.b64decode("U3Vu")         # b'Sun'
```

This is still 3f's encoding: no key, no secret. Anybody can turn it back.

## Demo
**Where:** this lesson's folder: `cd courses\trackE-crypto\E12_bytes`. **Goal:** see one word in four ways. Open [`demo.py`](demo.py), and run `py demo.py`. **You should see:**

```text
letters: 3  bytes: 4
numbers: [84, 195, 188, 114]
as Python shows them: b'T\xc3\xbcr'
hex:     54c3bc72
base64:  VMO8cg==
first byte: 84
first two:  b'T\xc3'
Tür
Tür
Tür
```

The last three lines come from hex, from Base64 and from a list of numbers. It's the same word each time. Change `word` to your own name, and guess the numbers first.

## More examples

Optional: four small programs to copy into a new file and play with.

**1. One place, or a piece of length one.** They look the same to you, but not to Python:

```python
data = b"Zip"

print(data[2])
print(data[2:3])
print(bytes([data[2]]))
```

```text
112
b'p'
b'p'
```

`data[2]` is a number, and `data[2:3]` is bytes. The third line shows how to make bytes out of the number again. You'll need that often in this track.

**2. Brackets that matter.** You want one byte with the value 5:

```python
print(bytes(5))
print(bytes([5]))
```

```text
b'\x00\x00\x00\x00\x00'
b'\x05'
```

`bytes(5)` means "five bytes, please", and they're all zero. Python gives no error, so this mistake is hard to see. For the *value* 5, the number stands in a list.

**3. What is this file really?** Somebody mails you `holiday.jpg`, and it doesn't open. You look at its first bytes in hex:

```python
start = bytes.fromhex("25 50 44 46 2d 31 2e 37")
print(start)
```

```text
b'%PDF-1.7'
```

It's a PDF with a wrong name (0b: the ending is only a part of the name). A real JPG starts with `ff d8 ff`. Analysts look at the first bytes all the time.

**4. Now you.** Two names of a holiday file, and a Base64 text from the cookie of a small web shop. What do the three lines print? And what would you tell the owner of the shop?

```python
import base64

print(len("Zoe"), len("Zoe".encode("utf-8")))
print(len("Zoë"), len("Zoë".encode("utf-8")))
print(base64.b64decode("cm9sZT1ndWVzdA=="))
```

<details><summary>Answer</summary>

```text
3 3
3 4
b'role=guest'
```

The ë is one letter and two bytes. The cookie says <code>role=guest</code>, and Base64 isn't a lock. Any visitor can read it, write another role in Base64, and put that into the cookie. The shop has to keep the role on its own side.

</details>

## Your turn
Fill in the three functions in [`exercise.py`](exercise.py):

1. `numbers_of(text)` gives the numbers of all bytes.
2. `hex_to_base64(hex_text)` writes the same bytes in Base64.
3. `open_base64(encoded)` gives the text back.

Try it with `py exercise.py`. When it works, the last line is a readable note. Then go to the main course folder, and check: `py check.py E12`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `TypeError: a bytes-like object is required, not 'str'` | you gave a text to something that wants bytes | `.encode("utf-8")` first |
| the result looks like `b'SGV5'`, with a `b` | it's still bytes | `.decode("ascii")` makes a text of it |
| `ValueError: non-hexadecimal number found` | there's a sign in the text that isn't 0–9 or a–f, or one digit is missing | look at the text: is it hex at all? |
| `UnicodeDecodeError` | these bytes aren't UTF-8 text | maybe they're still encrypted. Look at them with `.hex()` |
| `FileNotFoundError: 'note.txt'` | the terminal is in another folder | `cd` to this lesson's folder first |

If you've been at this for more than 120 minutes, stop and ask your mentor; that's information, not failure. For everything else: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. (The last one needs your own program.) Save, then check from the main course folder: `py check.py E12`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why isn't the encrypted message sent as it is, but in Base64?

<details><summary>One good answer</summary>Encrypted data is any bytes at all, also ones that aren't letters. Emails and web pages are made for text, and would damage them. Base64 writes the same bytes with harmless characters. It takes a third more room, and it hides nothing.</details>

## Stop point
✅ Good place to stop, or carry on with [E13: XOR in Python](../E13_xor_in_python/README.md).

## Optional challenge
* On Windows, `powershell -EncodedCommand` takes a command in Base64. Attackers like that, because nobody sees at a glance what it does. It uses two bytes for every letter, so you decode it with `.decode("utf-16-le")`. What does `dwBoAG8AYQBtAGkA` do?
* [cryptopals, challenge 1](https://cryptopals.com/sets/1/challenges/1) is about hex and Base64, too. Cryptopals is a well-known row of puzzles, made by security people. This part of the track follows its first steps, with other data and more explanation. (Not graded.)

---
← [E11: the assessment of the by-hand part](../E11_assessment/README.md) · Next: **[E13: XOR in Python →](../E13_xor_in_python/README.md)**
