# E15: Break a key that repeats

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E15: break a key that repeats**

**Time:** 50–80 min · **Before you start:** [E14: break a key of one byte](../E14_break_one_byte/README.md)

**Ready?** Can you say in one sentence how your program from E14 finds the right key? If not, look at [E14](../E14_break_one_byte/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E14: why does a short text make it hard to find the right key with points?
   <details><summary>Answer</summary>With only a few letters, many wrong keys give something that looks fine.</details>
2. From E13: which letter of the key belongs to place i of the message?
   <details><summary>Answer</summary>The one at place i % len(key).</details>
3. From E3: what are the rules for a one-time pad?
   <details><summary>Answer</summary>The key is random, as long as the message, secret, and used only once.</details>

## Why it matters
For about 300 years, a cipher with a repeating key word was called "the cipher that can't be broken" (it's the Vigenère cipher, on paper). You're going to break its modern brother in a second. The way you do it is the way most attacks work: cut a big problem into small ones that you've already solved.

## You will be able to
- find out how long a repeating key is
- take every n-th byte out of a message
- break a long message without knowing anything about it

## New words
- **[slice](../../course0-computerFoundations/GLOSSARY.md#slice)**: a piece of a row in Python, like `data[0:16]`. With a second colon it jumps: `data[0::4]`.

## The idea

**1. Move the message over itself.** Copy the encrypted message, move the copy by a few places, and count where both have the same byte. If you moved it by exactly the length of the key, then two bytes that meet were made with the *same key letter*. Equal letters then give equal bytes, and English is full of equal letters. With any other distance, the key letters differ, and matches are only luck.

This is what the demo finds for a key of 5 letters:

```text
moved by 4:  6 of 213 are equal  ######
moved by 5: 15 of 212 are equal  ###############
moved by 6:  0 of 211 are equal  
```

So the pattern shines through again, just as in E2 and E10. (Twice the length fits as well: after 10 places, the key is at the same letter again. That's why you say how long the key can be at most.)

The distances have different numbers of pairs, so compare the *share*: 15 of 212 is about 7 percent.

**2. Cut it into columns.** Now you know that the key has, say, 4 letters. Write the message in rows of 4:

![The message THE BOAT IS LATE with the key moss below it. Cut into rows of four, the first column is T, B, a space and L. All of them were made with the key letter m](columns.svg)

In words: all letters in the first column were encrypted with the same key letter. So a column is a message with a key of one byte.

A [slice](../../course0-computerFoundations/GLOSSARY.md#slice) with a jump takes out a column. `data[0::4]` means: start at place 0, and then take every fourth byte. `data[1::4]` is the second column.

**3. Solve each column with E14.** Each column gives you one letter of the key. Put them next to each other, and you have the whole key:

```mermaid
flowchart LR
    D["encrypted"] --> L["1. how long<br>is the key?"] --> C["2. one column for<br>each key letter"] --> B["3. break each<br>column (E14)"] --> K["the key,<br>and the text"]
```

In words: find the length, cut into columns, break each column, and put the key together.

A key of 8 letters has 256^8 possibilities, a number with 20 digits. You needed 8 × 256 tries. That's what "cut it into small problems" gives you.

When does it fail? When the columns are too short to judge. If the key is as long as the message, each column has one letter, and you're back at the one-time pad: nothing to compare.

**4. A tool from the folder above.** You've made `break_one_byte` yourself, so from now on you may use a finished one. [`toolbox.py`](../toolbox.py) in the track's folder has the tools from all lessons. Python looks for modules in the folder of your program ([5q](../../course5-pythonFromZero/5q_modules/README.md)), and `toolbox.py` is one folder higher. That's why the exercise has this line at the top:

```python
sys.path.append(str(Path(__file__).resolve().parents[1]))
```

`sys.path` is the list of folders where Python looks. The line adds the folder above this one. You can leave it as it is.

## Demo
**Where:** this lesson's folder (`E15_break_repeating_key`). **Goal:** see the length stand out. Run `py demo.py`. **You should see** eight lines with bars. The one for 5 is the longest. Then:

```text
first letter of the key: t
the first column: b'tels o ps, ew.yrtahaolto swbhigbyf tivhtstep'
```

The first column isn't a sentence, because it's every fifth letter. But it has the right *mix* of letters, and that's all your score looks at.

## More examples

A bit more about distances and columns, before you program them. Leave it out if you feel ready.

**1. A slice with a jump.**

```python
data = b"PIN CODE"

print(data[0::2])
print(data[1::2])
```

```text
b'PNCD'
b'I OE'
```

The first one takes the places 0, 2, 4, 6, and the second one 1, 3, 5, 7. Together they have every byte exactly once. With a key of 2 letters, these are your two columns.

**2. What if the length is wrong?** The key is `fox`. These are the key letters that end up in the *first* column, for three guesses:

```python
key = "fox"
for length in (3, 4, 6):
    letters = ""
    for place in range(0, 24, length):
        letters = letters + key[place % 3]
    print(length, letters)
```

```text
3 ffffffff
4 foxfox
6 ffff
```

With 3, the whole column has one key letter, so E14 can solve it. With 4, the key letters are mixed, and no single key fits: the scores stay low. With 6 it works again, only with shorter columns than necessary, and you'd find the key `foxfox`.

**3. How long does the message have to be?** You found a note with 60 letters. Is that enough? Each column has 60 ÷ (length of the key) letters. In E14, the right key won 96 of 100 times with 20 letters, and 51 of 100 times with 5 letters:

```python
print("key of 3: ", 60 // 3, "letters, chance", round(0.96 ** 3, 2))
print("key of 12:", 60 // 12, "letters, chance", round(0.51 ** 12, 4))
```

```text
key of 3:  20 letters, chance 0.88
key of 12: 5 letters, chance 0.0003
```

*All* columns have to be right, so the chances are multiplied. (That's only a rough estimate.) With a short key, you'll most likely read the note. With a long one, most of the key letters are right and some are wrong, and you repair those by eye.

**4. Now you, with a pencil.** Move `MISSISSIPPI` over itself by 3 places, and count the equal letters. Then do the same with 2 places. Which one has the bigger share?

```
MISSISSIPPI
   MISSISSIPPI
```

<details><summary>Answer</summary>

By 3: 8 pairs, and 5 of them are equal, so about 63 percent. By 2: 9 pairs, and only 1 is equal, about 11 percent. "ISS" comes back after 3 places, and the count shows it. Your program finds the length of a key in the same way.

</details>

## Your turn
Fill in the three functions in [`exercise.py`](exercise.py):

1. `count_equal(a, b)`: at how many places are they the same?
2. `guess_length(data, longest)`: which distance has the biggest share?
3. `break_repeating_key(data, longest)`: the key and the text.

[`secret.txt`](secret.txt) is an encrypted note in Base64. When all three work, `py exercise.py` prints its key and its text. Then check from the main course folder: `py check.py E15`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `IndexError: index out of range` in `count_equal` | the two pieces don't have the same length | `data[n:]` is shorter than `data`: cut the other one with `data[:len(data) - n]` |
| the length is always 2 | you compare the wrong way round, or never set the best share | the *biggest* share wins |
| the key is there twice, like `b'mossmoss'` | twice the length fits, too | harmless: the text is still right. A smaller `longest` helps |
| only some letters of the text are wrong | one letter of the key is wrong | which column is it? Look at its text |
| `ModuleNotFoundError: No module named 'toolbox'` | the `sys.path` line is gone, or the file was moved | put the line back, above `from toolbox import` |

If you've been at this for more than 160 minutes, stop and ask your mentor; that's information, not failure. For everything else: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. (The last one needs your own program.) Save, then check from the main course folder: `py check.py E15`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why is a key of 8 letters so weak here, when 8 letters have so many possibilities?

<details><summary>One good answer</summary>You never guess the whole key. The length shows itself, because equal letters meet. Then each letter of the key can be broken alone, with 256 tries. So the tries are added up, and not multiplied.</details>

## Stop point
✅ That was the hardest puzzle of the first half. Good place to stop, or carry on with [E16: AES, block by block](../E16_aes_blocks/README.md).

## Optional challenge
Cryptopals [6](https://cryptopals.com/sets/1/challenges/6) is the famous version of this puzzle. It finds the length in another way: it counts how many *bits* differ. Try both on the same message. Which one still works when the message gets shorter? (Not graded.)

---
← [E14: break a key of one byte](../E14_break_one_byte/README.md) · Next: **[E16: AES, block by block →](../E16_aes_blocks/README.md)**
