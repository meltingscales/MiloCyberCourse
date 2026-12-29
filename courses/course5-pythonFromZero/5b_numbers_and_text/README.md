# 5b: Numbers and text

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5b: numbers and text**

**Time:** 35–60 min · **Before you start:** [5a: print](../5a_print/README.md)

**Ready?** Can you print a text and a number in one line, with a comma between them? If not, reread [5a](../5a_print/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5a: what are the quotes in <code>print("hello")</code> for?
   <details><summary>Answer</summary>They say that it's text. Python shows it as it is, without the quotes.</details>
2. From 5a: what does Python do with a line that starts with <code>#</code>?
   <details><summary>Answer</summary>Nothing. It's a comment, a note for people.</details>
3. From 1a: in the terminal, what is the prompt?
   <details><summary>Answer</summary>The text that shows that it's waiting for you to type something, like <code>PS C:\Users\milo&gt;</code>.</details>

## Why it matters
A spreadsheet that thinks your phone number is a number throws away the 0 in front. Programs have the same problem: 0042 as a number is 42, and as a text it's a badge number. So you have to know which one you have.

## You will be able to
- say whether a value is a number or a text
- try one line of Python and see the answer at once
- join texts, and count their characters

## New words
- **[REPL](../../course0-computerFoundations/GLOSSARY.md#repl)**: Python as a conversation: you type a line, and see the answer.
- **[data type](../../course0-computerFoundations/GLOSSARY.md#data-type)**: what kind of value something is: a number, a text, ...
- **[integer and float](../../course0-computerFoundations/GLOSSARY.md#integer-and-float)**: a whole number, and a number with a decimal point.

## The idea

**1. Two kinds of values.** `42` is a number. `"42"` is a text with two characters. The quotes make the difference, and Python treats them differently:

![42 without quotes is a number, and 42 + 1 is 43. "42" in quotes is text, and "42" + "1" is "421"](number-or-text.svg)

In words: with numbers, `+` calculates. With texts, `+` glues them together. Mixing them, like `"42" + 1`, is an error: Python doesn't guess which of the two you want.

Kinds of values are called **data types**. Python has short names for them:

| Name | What it is | Examples |
|---|---|---|
| `int` | a whole number (integer) | `42`, `0`, `-7` |
| `float` | a number with a decimal point | `3.5`, `42.0` |
| `str` | a text (string) | `"42"`, `"Kim"`, `""` |

Write a decimal *point*, never a comma: `3.5`. And no dots or spaces in big numbers: `1000000`.

**2. What you can do with text.** `+` joins, `*` repeats, and `len(...)` counts the characters, spaces included:

```python
print("USB-" + "07")
print("-" * 12)
print(len("two words"))
```
```text
USB-07
------------
9
```

`+` puts nothing in between, so if you want a space, write one: `"Kim" + " " + "Moreno"`.

**3. Numbers.** `+` and `-` are what you think. `*` is times, and `/` is divided by. `/` always gives a float, even if it fits exactly:

```python
print(6 * 7)
print(10 / 2)
```
```text
42
5.0
```

Floats have one surprise. The computer stores them in ones and zeros, and some decimals don't fit exactly, just like 1/3 doesn't fit in 0.3333. So sometimes you see a tiny error at the very end, like `0.30000000000000004`. It's normal, and it has the name *floating point error*. For money, you round what you show (5d).

**4. The REPL: ask Python directly.** Type only `py` in the terminal. You get another prompt, `>>>`. Now you're talking to Python, not to PowerShell. Type something, press Enter, and Python shows its value, without any `print`:

```python
>>> 8 + 5
13
>>> "fire" + "wall"
'firewall'
```

The answer to a text comes *with* quotes, so that you can see that it's a text. To leave, type `exit()`. The REPL forgets everything, so it's for trying things. What you want to keep goes into a file.

**5. A few signs to look at.** In the exercise you type some lines that you'll only need in later lessons. You don't have to remember them now. Just look at what they do:

| You type | You get | What it does | More in |
|---|---|---|---|
| `9 // 4` | `2` | divides, and keeps only the whole part | 5d |
| `9 % 4` | `1` | what is left over from that | 5d |
| `3 ** 2` | `9` | "to the power of": 3 × 3 | 5d |
| `type(5)` | `<class 'int'>` | asks which type a value has | |
| `4 == 5` | `False` | asks if two values are equal: `True` or `False` | 5g |
| `"Rome"[0]` | `'R'` | the first character: Python counts from 0 | 5i |
| `"Rome"[-1]` | `'e'` | the last character | 5i |
| `int("5")` | `5` | makes a number from a text | 5f |

## Demo

**Where:** this lesson's folder. **Goal:** see numbers and texts next to each other. Open [`demo.py`](demo.py) in VS Code and run it with ▶, or type this in the terminal, from the main course folder:

```powershell
cd courses\course5-pythonFromZero\5b_numbers_and_text
py demo.py
```

```python
print(20 + 22)
print("20" + "22")
print(9 / 2)
print("=" * 20)
print("Badge " + "0042")
print(len("0042"))
```

**You should see:**

```text
42
2022
4.5
====================
Badge 0042
4
```

* The first two lines look alike. With quotes, `+` glues the texts together.
* `"=" * 20` makes a line of 20 characters. You don't have to count while you type.
* `"0042"` is a text, so it keeps its zeros, and has 4 characters.

Then try the REPL. Type `py`, and at `>>>`:

```python
>>> 9 / 2
4.5
>>> "7" * 2
'77'
```

Leave it with `exit()`. If you see `>>>` when you wanted to type a command like `cd`, you're still inside.

**To start over:** change what you like, and run it again. In GitHub Desktop, *Discard changes* brings the old file back.

## More examples

These are extra. Read as many as you need. You can type each line into the REPL, too.

**1. Repeat and join in one line.** `*` is done first, and then `+` puts the pieces together:

```python
print("#" * 4 + " STOP " + "#" * 4)
print("+" + "-" * 12 + "+")
```

```text
#### STOP ####
+------------+
```

The spaces around `STOP` are there because they stand in the quotes. `+` adds none.

**2. What `len` counts.** Everything between the quotes: letters, dashes, spaces.

```python
print(len("QX4-77P-20B"))
print(len(" "))
print(len(""))
```

```text
11
1
0
```

The licence key has 9 letters and digits, and two dashes. A space is a character as well. And `""` is a text, but there's nothing in it.

**3. Text plus number.** You want to see `Desk 14`:

```python
print("Desk " + 14)
```

Python stops with `TypeError: can only concatenate str (not "int") to str`. "Concatenate" means "glue together", and `int` is the number. There are two repairs. Make a text of the 14, or use a comma:

```python
print("Desk " + "14")
print("Desk", 14)
```

```text
Desk 14
Desk 14
```

With `+` you need the space in `"Desk "`. With the comma, you don't.

**4. How long does the update take?** Updates of 250 MB for 6 computers, and the line makes 100 MB per minute:

```python
print("Megabytes:", 6 * 250)
print("Minutes:", 6 * 250 / 100)
```

```text
Megabytes: 1500
Minutes: 15.0
```

The first one is an `int`. The second one is a float, because `/` always gives one.

**5. Now you.** Three lines that look alike. What does each of them print?

```python
print(8 * 2)
print("8" * 2)
print("8 * 2")
```

<details><summary>Answer</summary>

```text
16
88
8 * 2
```

First a calculation with two numbers. Then a text that's repeated twice. Then one text, and Python doesn't look into it at all.

</details>

## Predict

Open [`quiz.txt`](quiz.txt). Its first 3 questions show a short program. Write down what it prints **before** you run anything. A wrong guess is useful: it shows you what to look at again.
When you've written your guess, make a file `try.py`, type the program into it, and run it. Did it do what you thought?

## Guided practice

Open [`guided.py`](guided.py) and run it (`py guided.py`). It's a label for a box of cables.

The bottom of the file checks your work: `[ok]` means that a step is right, and `[not yet]` comes with a hint. Fill in one gap, save, run it, and look again. You're finished when it says `All done.` It isn't graded, and you don't have to understand the checking part.

## Your turn

There are two parts.

**Part 1: the REPL.** Open [`repl_answers.py`](repl_answers.py). It has twelve lines like `A1 = FILLMEIN   # >>> 7 // 2`. Start the REPL with `py`, type what's behind `>>>`, and write what you see in the place of `FILLMEIN`:
* Guess first, then press Enter. That's the interesting part.
* Numbers without quotes, texts with quotes, just like the REPL shows them. `True` and `False` without quotes.
* When all twelve are done, delete the line `FILLMEIN = None`.

**Part 2: a label for a laptop.** Finish [`exercise.py`](exercise.py). It should print these four lines:

```
------------------------------
LAPTOP-0093
Characters in the passphrase: 33
Price of 8 chargers: 159.6
```

Let Python do the work:
* Line 1 has 30 dashes. Make them with `*`.
* Line 2 is `"LAPTOP-"` and `"0093"`, joined with `+`.
* Line 3 counts the characters of `purple tractor sings after dinner` with `len`. (A passphrase in a program is a bad idea, of course. This one is only an example.)
* Line 4 is 8 times 19.95.

Check it from the main course folder (`cd ..\..\..` takes you there):

```powershell
py check.py 5b
```

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `TypeError: can only concatenate str (not "int") to str` | `+` between a text and a number | make both a text, or use a comma: `print("Room", 12)` |
| `NameError: name 'M' is not defined` in `repl_answers.py` | a text without quotes | write it like the REPL: `'M'` |
| `SyntaxError` when you type `cd ..` | you're still in the REPL: there's a `>>>` | `exit()` |
| `py : The term 'py' is not recognized` | a setup problem, or you typed it inside the REPL | look at the prompt. If it's PowerShell, see [Setup](../../../guide/SETUP.md) |
| `3,5` prints `3 5` | a comma separates two things | a decimal point: `3.5` |

Something else? See [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md). If you've been at this for more than 120 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now answer the other questions in [`quiz.txt`](quiz.txt), without looking back. Save, then check: `py check.py 5b`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why is a phone number better stored as a text than as a number?

<details><summary>One good answer</summary>You never calculate with it, and it may start with 0 or +. A number would lose the 0. The same is true for badge numbers and postcodes.</details>

## Stop point
✅ Good place to stop, or carry on with [5c: variables](../5c_variables/README.md).

## Optional challenge
Ask the REPL for `2 ** 100`, and then for `2 ** 1000`. Python's whole numbers can be as long as you like. (In C, they can't: that's a famous kind of bug.) (Not graded.)

---
← [5a: print](../5a_print/README.md) · Next: **[5c: variables →](../5c_variables/README.md)**
