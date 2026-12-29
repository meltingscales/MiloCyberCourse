# E14: Break a key of one byte

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E14: break a key of one byte**

**Time:** 45–70 min · **Before you start:** [E13: XOR in Python](../E13_xor_in_python/README.md)

**Ready?** Can you write a loop that remembers the biggest number of a list, and also its place? If not, look at [5j](../../course5-pythonFromZero/5j_for_loops/README.md) and [5n](../../course5-pythonFromZero/5n_dictionaries/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E13: message XOR key = encrypted. How do you get the key?
   <details><summary>Answer</summary>Message XOR encrypted. So a known piece of the message is enough.</details>
2. From E2: how can you break Caesar's cipher without any trick?
   <details><summary>Answer</summary>Try all the keys. There are only 25, and only one gives a readable text.</details>
3. From 5j: which three parts does collecting something in a loop have?
   <details><summary>Answer</summary>Before the loop: make the variable. During: change it in every round. After: use it.</details>

## Why it matters
In E13 you knew how the message started. Now you know nothing at all, and you still get in. The trick is to teach the program what a good result looks like. That's useful far beyond ciphers: a spam filter and a search engine give points in the same way.

## You will be able to
- try all 256 keys of one byte
- write a small function that judges if something looks like English
- find the one encrypted message between many random ones

## New words
- **[score](../../course0-computerFoundations/GLOSSARY.md#score)**: a number that says how well something fits, so that a program can pick the best one.

## The idea

**1. Only 256 keys.** If the key is one single byte, there are 256 possibilities, from 0 to 255. That's E2 again: try them all ([brute force](../../course0-computerFoundations/GLOSSARY.md#brute-force-attack)). In E2, *you* looked at 25 results and saw which one was right. You don't want to read 256 of them, and later many thousands.

**2. Points in place of eyes.** What's typical for an English text? The space, and the letters e, t, a, o, i, n, s, h, r, d, l, u. And what never happens? Bytes that nobody can type. So the program gives points, and the sum is the [score](../../course0-computerFoundations/GLOSSARY.md#score):

| The byte is | Points | Why |
|---|---|---|
| a space, or one of `etaoinshrdlu` | +1 | they make up most of any text |
| below 32 or above 126 (but not 10, the new line) | −10 | no letter, digit or sign that you can type: the key is wrong |
| anything else, like `K`, `7` or `!` | 0 | it's allowed, but says little |

`in` works with bytes too: `byte in b" etaoinshrdlu"` is `True` or `False`.

**3. The highest score wins.**

```mermaid
flowchart LR
    E["encrypted"] --> K["try key<br>0, 1, 2 ... 255"] --> S["give points<br>to each result"] --> B["remember<br>the best one"]
```

In words: decrypt with every key, give points to each result, and keep the one with the most points.

A score is a guess, not a proof. With a short text like `ok`, many keys give two letters that look fine. The longer the text, the clearer the winner. We tried it with 100 pieces of this course's own pages: with 5 letters, the right key won 51 times, and with 20 letters 96 times.

**4. The same trick finds the message.** Suppose you have 40 lines, and only one is a real message. Break all of them. The random ones never look like English, whatever the key is. So the line whose best result has the highest score is the message.

## Demo
**Where:** this lesson's folder (`E14_break_one_byte`). **Goal:** see the five best keys for a short message, and the worst one. Run `py demo.py`. **You should see:**

```text
   9 points   key  65   b'warm milk, 2 cups'
   8 points   key  68   b'rdwh%hlin)%7%fpuv'
   7 points   key  94   b'h~mr?rvst3?-?|jol'
   7 points   key  88   b'nxkt9tpur59+9zlij'
   7 points   key  69   b'sevi$imho($6$gqtw'
-170 points   key 128   b'\xb6\xa0\xb3\xac\xe1\xac\xa8\xad\xaa\xed\xe1\xf3\xe1\xa2\xb4\xb1\xb2'
```

Key 65 wins, but not by much: the nonsense behind it has 8 points. With a longer message, the distance grows.

The demo keeps all results in a list and sorts it. In the exercise you only need to remember the best one.

## More examples

Skip them if the points are clear. They show where the score is strong, and where it's weak.

**1. Points with a pencil.** The text is `Send 3 pens`:

| S | e | n | d | space | 3 | space | p | e | n | s | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | **8** |

The big S gets nothing: the list has only small letters. That's fine, because a normal text has few big ones.

**2. The key that's almost right.** A small letter and its big one differ by exactly 32. So a key that's wrong by 32 gives a text that you can still read:

```python
almost = []
for byte in b"meet me at six":
    almost.append(byte ^ 32)
print(bytes(almost))
```

```text
b'MEET\x00ME\x00AT\x00SIX'
```

For you, that looks nearly solved. For the score, it's a clear no. The big letters give no points, and each space became the byte 0, which costs 10. The space is the best friend of this attack.

**3. If you know a word, look for it.** Malware often hides the address of its server with one byte. An analyst doesn't need points here, because an address starts with `http`:

```python
hidden = bytes.fromhex("322e2e2a6075753c33363f29743f223b372a363f752f2a3e3b2e3f")

for key in range(256):
    text = []
    for byte in hidden:
        text.append(byte ^ key)
    if b"http" in bytes(text):
        print("key", key, "->", bytes(text))
```

```text
key 90 -> b'http://files.example/update'
```

Exactly one key gives a text with `http` in it. A known word is a better judge than a score. The score is for the case that you know nothing.

**4. Now you.** The hidden message is a list of numbers: `4711 0815 2291`. How many points does the *right* key get? Do you trust the attack from this lesson to find it?

<details><summary>Answer</summary>

Two points, one for each space. The digits are allowed, but they give nothing. A wrong key can turn many digits into common letters, and wins easily. We tried it: the winner is <code>ijll}melh}oodl</code>, with 10 points. The score was made for English <em>sentences</em>. For a list of numbers, you'd write another one that gives points for digits.

</details>

## Your turn
Fill in the three functions in [`exercise.py`](exercise.py), one after the other. `xor_one` is already there. The hint `-> tuple[int, bytes]` means that two values come back together: first an `int`, then `bytes`.

1. `score(data)`: the points from the table above.
2. `break_one_byte(data)`: try all keys, and give back the best key and its text.
3. `find_message(lines)`: which line is the message?

`py exercise.py` first breaks one line, and then looks through the 40 lines of [`lines.txt`](lines.txt). Then check from the main course folder: `py check.py E14`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `TypeError: a bytes-like object is required, not 'str'` | you look for a byte in a text | the `b` is missing: `byte in b" etaoin..."` |
| the key is always 255, or always 0 | the best one is replaced every time, or never | compare with `>`, and set the best *score* too, not only the key |
| the text is right, but in capitals and small letters mixed up | two keys that differ by 32 change the size of the letters | only small letters get a point |
| `ValueError: too many values to unpack` | the function gives back two values, and you catch another number | `key, text = break_one_byte(line)` |
| `find_message` is off by one | you counted from 0 | the first line is number 1 |

If you've been at this for more than 140 minutes, stop and ask your mentor; that's information, not failure. For everything else: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. (The last one needs your own program.) Save, then check from the main course folder: `py check.py E14`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How can a program know which of 256 results is the right one, without understanding English?

<details><summary>One good answer</summary>It doesn't know. It gives points for what's common in English, like spaces and the letter e, and takes many points away for bytes that are never in a text. The right result nearly always has the most points, if the text is long enough.</details>

## Stop point
✅ Good place to stop, or carry on with [E15: break a key that repeats](../E15_break_repeating_key/README.md).

## Optional challenge
Does your score work for another language? Write a sentence in German or Spanish, encrypt it with one byte, and break it. The matching puzzles are cryptopals [3](https://cryptopals.com/sets/1/challenges/3) and [4](https://cryptopals.com/sets/1/challenges/4). (Not graded.)

---
← [E13: XOR in Python](../E13_xor_in_python/README.md) · Next: **[E15: break a key that repeats →](../E15_break_repeating_key/README.md)**
