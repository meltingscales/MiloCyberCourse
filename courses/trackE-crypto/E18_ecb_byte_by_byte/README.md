# E18: Read a secret without the key

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E18: read a secret without the key**

**Time:** 50–80 min · **Before you start:** [E17: padding and CBC](../E17_padding_and_cbc/README.md)

**Ready?** Can you say what ECB does with two equal blocks? If not, reread part 2 of [E16](../E16_aes_blocks/README.md).

> **Only your own programs.** You attack a small program on your own computer, which was written for this. Trying the same on somebody else's system is a crime in most countries, even if nothing breaks ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E17: how many bytes of padding does a message get when its length is already a multiple of 16?
   <details><summary>Answer</summary>16, a whole block. There must always be something to take away.</details>
2. From E16: what happens to an encrypted block when one letter of its text changes?
   <details><summary>Answer</summary>Nothing looks alike any more. But the same text gives exactly the same block again.</details>
3. From 5k: how do you leave a <code>while True</code> loop?
   <details><summary>Answer</summary>With break, when the thing you're waiting for has happened. (In a function, return leaves it, too.)</details>

## Why it matters
You now read a text that's encrypted with real AES, and you never find the key. You only need a program that's too helpful: it encrypts *your* text together with *its* secret. Web pages do that all the time. In 2012, the attack CRIME used the same idea against HTTPS: put your own text next to the secret cookie, and watch what comes out.

## You will be able to
- explain why AES doesn't help when the attacker may add text
- get a secret out, one byte after the other
- say what would have stopped it

## New words
- **[oracle](../../course0-computerFoundations/GLOSSARY.md#oracle)**: a program that answers every question you send it, and gives away a little bit about a secret with each answer.

## The idea

**1. A printer that talks too much.** A company prints badges for visitors. The printer puts your name in front of a secret code, encrypts both together with ECB, and prints the result:

```mermaid
flowchart LR
    Y["you:<br>any name"] --> G["name + secret code"] --> E["AES, ECB"] --> B["the badge"]
    B --> Y2["you see it"]
```

In words: you choose the name, and you see the encrypted badge. The code is in there, but you can't read it. A program like this is called an [oracle](../../course0-computerFoundations/GLOSSARY.md#oracle): you may ask it as often as you like.

You know one thing about ECB: the same block gives the same result. So you can *compare*. That's all you need.

**2. Leave one place free.** Choose a name with exactly 15 letters. Then the first block has one free place, and the first letter of the secret falls into it:

![Four rows. Fifteen letters A, and the K of the secret in the last place of the first block. Below it, fifteen letters A and our own guess K: the same block. Then the same with fourteen letters A, for the second letter](window.svg)

In words: remember what the first block looks like now. Then fill the free place yourself: 15 letters A and an A, 15 letters A and a B, and so on. When you get the same block as before, your last letter is the first letter of the secret.

For the second letter, use only 14 letters A. Now the first *two* letters of the secret fall into the block. You already know the first one, so again there's only one to guess.

**3. Letter by letter.** For each letter:

1. Take as many letters A as you need, so that *filler + what you know + one more letter* fill up whole blocks. (`15 - len(known) % 16`. The remainder starts from the beginning when a block is full, as on E1's clock.)
2. Ask for the badge with only the filler. That's the target.
3. Ask for *filler + what you know + guess*, for every guess. Compare the first blocks, up to the end of the guess.

There are 95 readable characters. So a secret with 20 letters needs at most 20 × 95 = 1,900 questions. Guessing it as a whole would take 95^20. It's E15 again: cut the problem into pieces, and the tries are *added*, not multiplied.

**4. What stops it?** Not a longer key. With CBC and a random start value, the same name gives another badge every time, and there's nothing left to compare. Even better: don't put a secret and somebody else's text into the same message at all.

**5. A function as a value.** One new thing in Python: the exercise gives your functions the printer itself, as a parameter.

```python
def next_byte(make_badge: Callable[[bytes], bytes], known: bytes) -> bytes:
    target = make_badge(b"AAA")
```

A function without brackets is a value, like a number or a list. You can hand it over, and the other function calls it. So the grader can give your functions another printer, with another secret.

The type hint for a function is `Callable`. In its brackets stands first what goes in, and then what comes out: `Callable[[bytes], bytes]` is a function that gets bytes and gives back bytes.

## Demo
**Where:** this lesson's folder (`E18_ecb_byte_by_byte`). **Goal:** find the first letter of KIWI-77 without reading it. Run `py demo.py`. **You should see** something like this. The key is new every time, so your blocks look different:

```text
AAAAAAAAAAAAAAA    first block: f004be699411...
Now we fill the free place ourselves:
AAAAAAAAAAAAAAAH   first block: 0ccb19753571...
AAAAAAAAAAAAAAAI   first block: d6db0208bdc4...
AAAAAAAAAAAAAAAJ   first block: e16284b88bba...
AAAAAAAAAAAAAAAK   first block: f004be699411...
the same block! So the secret starts with K
```

## More examples

The attack once more in small, with blocks of 4 letters that you can follow by eye. Skip it if the demo was enough.

**1. A codebook in place of AES.** What does the attack know about AES? Only this: the same block gives the same result. So we can play it with a book that gives every new block the next number:

```python
book = {}


def encrypt(text: str) -> list[int]:
    numbers = []
    for start in range(0, len(text), 4):
        block = text[start:start + 4]
        if block not in book:
            book[block] = len(book) + 1
        numbers.append(book[block])
    return numbers


secret = "owl"
print("xxx + secret: ", encrypt("xxx" + secret))
print("xxxn + secret:", encrypt("xxxn" + secret))
print("xxxo + secret:", encrypt("xxxo" + secret))
print("xx + secret:  ", encrypt("xx" + secret))
print("xxou + secret:", encrypt("xxou" + secret))
print("xxow + secret:", encrypt("xxow" + secret))
```

```text
xxx + secret:  [1, 2]
xxxn + secret: [3, 4]
xxxo + secret: [1, 4]
xx + secret:   [5, 6]
xxou + secret: [7, 4]
xxow + secret: [5, 4]
```

Look only at the first number of each line. The first line gives 1, and so does the guess `xxxo`: the secret starts with `o`. Then `xx` gives 5, and so does `xxow`: the second letter is `w`. Nobody opened the book.

**2. When you know more than a block.** The secret of the demo is short. If it had 30 letters and you know 18 of them, `15 - 18 % 16` is 13:

```python
known = "KIWI-77-blue-door-"
row = "A" * 13 + known + "?"
print(row[0:16])
print(row[16:32])
```

```text
AAAAAAAAAAAAAKIW
I-77-blue-door-?
```

The free place is now at the end of the *second* block. So you compare 32 bytes, and not only the first 16. That's a typical mistake: everything works for 16 letters, and then it stops.

**3. Is this one in danger?** The attack needs three things: your text and the secret in one message, a comparison that shows equal blocks, and as many questions as you like.

| A program | In danger? |
|---|---|
| encrypts *your comment + a password*, with ECB | yes |
| encrypts *only* the password, with ECB | no: you have nothing to push it with |
| encrypts *your comment + a password*, with ECB, but blocks you after 5 tries | hardly: you need up to 95 questions for each letter |

**4. Now you.** Another printer puts the code *first*, and your name behind it: *secret code + name*. Does the attack still work the way you learned it?

<details><summary>Answer</summary>

No. The first block always begins with the secret, whatever your name is, so you can't push its letters over the edge of a block one by one. (It's still a bad idea to use ECB. Equal names give equal blocks, for example.) The order of two pieces of text can decide about safe or broken. That's why you shouldn't invent such formats yourself.

</details>

## Your turn
The printer is [`badge.py`](badge.py). You may read it: it makes a new key each time, and nobody sees it. Fill in the three functions in [`exercise.py`](exercise.py):

1. `filler(known)`: how many letters A?
2. `next_byte(make_badge, known)`: find one more byte.
3. `find_secret(make_badge)`: until nothing more is found.

`py exercise.py` should print the secret code after a second or so. Then check from the main course folder: `py check.py E18`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| only the first letter is found | you compare too much or too little | compare `[:size]`, where `size` is the length of filler + known + one |
| it stops after 16 letters | the filler gets shorter and shorter, and never starts again | `% 16` |
| every guess fits | you compare the names, not the badges, or `[:0]` | print `size` and the target |
| it never ends | `find_secret` doesn't stop | when `next_byte` gives `b""`, return what you have |
| `TypeError: can't concat int to bytes` | the guess is a number | `bytes([number])` |

If you've been at this for more than 160 minutes, stop and ask your mentor; that's information, not failure. For everything else: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. (The last one needs your own program.) Save, then check from the main course folder: `py check.py E18`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You read the code without ever finding the key. How is that possible?

<details><summary>One good answer</summary>I could make the printer encrypt my own text, and compare the results. I put everything except one letter in place, and tried all letters until the block looked the same. The key did its work correctly all the time. The mistake was ECB, together with my text and the secret in one message.</details>

## Stop point
✅ That's a real attack on real AES. Good place to stop, or carry on with [E19: change a message without the key](../E19_flipping_bits/README.md).

## Optional challenge
Change a copy of `badge.py` so that it uses `cbc_encrypt` with a random start value, and run your attack again. What happens? The matching puzzles are cryptopals [11](https://cryptopals.com/sets/2/challenges/11), [12](https://cryptopals.com/sets/2/challenges/12) and, harder, [14](https://cryptopals.com/sets/2/challenges/14). (Not graded.)

---
← [E17: padding and CBC](../E17_padding_and_cbc/README.md) · Next: **[E19: change a message without the key →](../E19_flipping_bits/README.md)**
