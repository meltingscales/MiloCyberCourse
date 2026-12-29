# 9e: Leaked passwords

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9e: leaked passwords**

**Time:** 75–120 min in two sittings · **Before you start:** [9d: the SSH break-in detector](../9d_auth_log/README.md)

**Ready?** Can you say what a set is good for? If not, reread [5o](../../course5-pythonFromZero/5o_tuples_sets/README.md) first.

> Everything in `breach.csv` is made up. Never download a real leaked list to practice with: those are the passwords of real people.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9d: why isn't the total number of failed logins enough to spot a break-in?
   <details><summary>Answer</summary>The order is missing. What counts is how many failures there were <em>before</em> the login that worked.</details>
2. From 7c: which makes a password stronger: a few more signs in length, or one symbol?
   <details><summary>Answer</summary>Length. Every extra sign multiplies the possibilities again.</details>
3. From 3g: what does a website store, if it does its job well: the password, or something else?
   <details><summary>Answer</summary>A slow, salted hash of it. So a stolen list doesn't show the passwords directly.</details>

## Why it matters
When a website is broken into, its passwords often end up in lists, and attackers try them everywhere else. Whoever has seen such a list from the inside never says again: "nobody will guess mine".

## You will be able to
- check a text for kinds of characters
- calculate the bits of a password, and say what that number leaves out
- run a dictionary attack on a made-up list, and explain why it works so well

## New words
- **[entropy (bits)](../../course0-computerFoundations/GLOSSARY.md#entropy)**: how many possibilities there are, counted in doublings.
- **[dictionary attack](../../course0-computerFoundations/GLOSSARY.md#dictionary-attack)**: trying a list of likely words, with small changes, instead of every possibility.

## The idea

Parts 1 and 2 are for the first sitting, and parts 3 and 4 for the second one.

**1. Is there at least one?** A password is a text, and you can walk through a text with `for c in password`. Strings can answer questions about themselves: `c.islower()`, `c.isupper()`, `c.isdigit()`, and `c.isalnum()` (letter or digit). `any(...)` asks if it's true for at least one:

```python
any(c.isdigit() for c in password)          # at least one digit?
any(not c.isalnum() for c in password)      # at least one symbol?
```

And `True` counts as 1, and `False` as 0. So "at least 3 of these 4 kinds" is `sum([...]) >= 3`, with the four answers in the list.

To keep only some characters, glue them together again: `"".join(c for c in text if c.isalpha())` makes `"tea1"` into `"tea"`.

**2. Possibilities, counted in bits.** In 7c you multiplied: 26 letters, 6 places, so 26 × 26 × 26 × 26 × 26 × 26 possibilities. These numbers get so long that people count the *doublings* instead: 1 [bit](../../course0-computerFoundations/GLOSSARY.md#bit) is 2 possibilities, 2 bits are 4, 10 bits are 1,024. One bit more means twice the work for the attacker. This is called [entropy](../../course0-computerFoundations/GLOSSARY.md#entropy):

```python
bits = len(password) * math.log2(pool)
```

`math.log2(26)` says how many doublings lead to 26: about 4.7. The `pool` is the number of different signs to choose from: 26 small letters, 26 capital ones, 10 digits, 32 symbols, added up for the kinds that are in the password.

☕ Good place for a break.

**3. But people don't choose at random.** They take a word, write it with a capital letter, and put a year or a `!` at the end. Attackers know that. A [dictionary attack](../../course0-computerFoundations/GLOSSARY.md#dictionary-attack) tries exactly those changes:

![The word coffee becomes coffee and Coffee. Each of them gets the endings nothing, 1, ! and 2024. That makes eight guesses](mutations.svg)

In words: one word, two ways to begin, four ways to end. That's 8 guesses, and not 26 × 26 × ... ones. `Coffee2024` has 59.5 bits on paper, and falls with one of the first guesses.

So the bits are true only for a password that a *machine* picked at random. For everything that a person makes up, they promise too much. This is 7c again, with a program as witness.

**4. A set makes it fast.** Each account's password has to be looked up among all guesses. In a list, Python would compare them one by one. In a [set](../../course5-pythonFromZero/5o_tuples_sets/README.md) it knows at once if something is in it, no matter how big the set is. `guesses |= more` puts everything from the set `more` into `guesses`.

At the end you want a share and not a number: `f"{found / total:.1%}"` multiplies by 100, rounds, and adds the percent sign: `39.4%`.

## Demo

**Where:** this lesson's folder. **Goal:** see `any`, bits and guesses on five made-up Wi-Fi passwords. Run `py demo.py`. **You should see:**

```text
each sign a digit? [False, False, False, False, False, False, True, True, True, True]
any digit? True
any symbol? False
True + True + False = 2
coffee: 6 signs from a pool of 26: 28.2 bits
Coffee2024: 10 signs from a pool of 62: 59.5 bits
k7#mQp: 6 signs from a pool of 94: 39.3 bits
guesses: 24
open: ['Cafe Nord', 'Cafe West', 'Bakery']
share: 60.0%
```

`Coffee2024` has the most bits of the three, and it's the one that falls. Add the word `wifi` to the list of words. How many guesses are there now?

## More examples

Optional: the four parts again, with other passwords. All of them are made up, so please don't use one.

**1. All, or at least one?** A whole text can answer too. But then it's about *every* letter:

```python
text = "WiFi"
print(text.isupper())
print(any(c.isupper() for c in text))
print([c.isupper() for c in text])
```

```text
False
True
[True, False, True, False]
```

`"WiFi".isupper()` asks if all the letters are capitals. For "is there a capital letter in it?", you have to go through it sign by sign, and use `any`.

**2. Longer, or more kinds of signs?** Both were picked by a machine:

```python
import math

print(f"{8 * math.log2(94):.1f} bits: 8 signs of all kinds")
print(f"{12 * math.log2(26):.1f} bits: 12 small letters")
print(f"{13 * math.log2(26):.1f} bits: 13 small letters")
```

```text
52.4 bits: 8 signs of all kinds
56.4 bits: 12 small letters
61.1 bits: 13 small letters
```

The 12 small letters win, and they're easier to type. One more letter gives 4.7 bits more. That sounds like little, but every bit is a doubling: it's 26 times the work.

**3. Four random words.** Here a machine picks whole words from a list with 2,048 of them:

```python
import math

words = 4
print(words * math.log2(2048), "bits")
print(2048 ** words, "possibilities")
```

```text
44.0 bits
17592186044416 possibilities
```

It's the same formula. A "sign" is now a whole word, and the pool is the list. It works only if chance picks the words. A sentence from a song isn't chance.

**4. A set drops the doubles.** Two words that make some of the same guesses:

```python
guesses = set()
for word in ["Summer", "summer"]:
    more = {word.lower(), word.upper(), word + "99"}
    guesses |= more
    print(len(more), "new,", len(guesses), "together")
print("SUMMER" in guesses)
```

```text
3 new, 3 together
3 new, 4 together
True
```

3 and 3 would be 6, but `summer` and `SUMMER` come up twice. If your number of guesses is smaller than the one that you calculated on paper, that can be the reason.

**5. Now you.** A list has 5,000 words. An attacker writes each one in 2 ways, and puts one of 100 endings behind it. How many guesses is that? And how long does it take with a million guesses per second?

<details><summary>Answer</summary>

5,000 × 2 × 100 = 1,000,000 guesses, so it takes one second. All passwords of the form "word plus two digits" from this list are gone after that, whatever the formula with the bits says about them.

</details>

## Guided practice

[`guided.py`](guided.py) has four short functions: two for the first sitting (`has_digit`, `letters_only`), and two more (`pin_bits`, `variants`).

## Your turn

[`breach.csv`](breach.csv) has 1,500 made-up accounts. Fill in [`passwords.py`](passwords.py):

* **First sitting:** `load_breach`, `most_common`, `length_counts`, `reuses_username`, `is_strong` and `entropy_bits`. An empty password has no pool, and gets `0.0`.
* **Second sitting:** `mutations` and `dictionary_attack`.

Run `py passwords.py`, and compare with the output at the top of the file. Then check: `py check.py 9e`.

Look at the last line of the output. With 25 words, more than a third of all accounts fall. Real lists have millions of words.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `TypeError: 'bool' object is not iterable` | `any(...)` got one answer instead of many | `any(c.isdigit() for c in password)`, with the `for` inside |
| `ValueError: math domain error` (newer Python: `expected a positive input`) | `log2(0)`: the pool is empty | return `0.0` for an empty password first |
| everybody "contains the username" | a username without letters gives `""`, and an empty text is in every text | check that there's something left |
| `Password` isn't found in the attack | the capital letter is missing | both `word` and `word.capitalize()` |
| `AttributeError: 'set' object has no attribute 'append'` | sets have another word for it | `guesses.add(...)`, or `|=` for a whole set |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py 9e`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Somebody shows you `Summer2026!` in a password meter: "72 bits, very strong". What do you say?

<details><summary>One good answer</summary>The meter counts as if a machine had picked each sign at random. But it's a word, a year and an exclamation mark, and attackers try exactly that first. It falls within the first few thousand guesses. A password manager picks at random, and then the number is true.</details>

## Stop point
✅ Good place to stop, or carry on with [9f: spot the fraud with Benford's law](../9f_benford/README.md).

## Optional challenge
Which rule helps most against your attack? Delete all passwords from the list that are shorter than 12 signs, and attack the rest. What share still falls? (Not graded.)

---
← [9d: the SSH break-in detector](../9d_auth_log/README.md) · Next: **[9f: spot the fraud with Benford's law →](../9f_benford/README.md)**
