# 5f: Text into numbers

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5f: text into numbers**

**Time:** 35–55 min · **Before you start:** [5e: input](../5e_input/README.md)

**Ready?** Can you ask for a name, and take away the spaces around it? If not, reread [5e](../5e_input/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5e: somebody types 5 at an <code>input</code>. Is that a number or a text?
   <details><summary>Answer</summary>A text. <code>input</code> always gives a text.</details>
2. From 5e: what does <code>.strip()</code> do?
   <details><summary>Answer</summary>It gives you the text without the spaces at both ends.</details>
3. From 5c: what does the <code>f</code> in front of a text do?
   <details><summary>Answer</summary>Python replaces everything in <code>{ }</code> by its value.</details>
4. From 3f: is a text in Base64 a secret?
   <details><summary>Answer</summary>No. It's only written in another way (encoded), and anybody can turn it back. Only encryption needs a key.</details>

## Why it matters
"How many failed logins until we lock the account?" Somebody types 5, and you get the text "5". You can't calculate with that. One small word turns it into a number. It's the most common mistake of the first weeks, so you'll fix it here once and for all.

## You will be able to
- turn a text into a whole number or a decimal number
- read a line with brackets inside brackets
- say why a `ValueError` happens

## New words
- **[cast](../../course0-computerFoundations/GLOSSARY.md#cast)**: turning a value into another type, like the text "10" into the number 10.
- **[ValueError](../../course0-computerFoundations/GLOSSARY.md#valueerror)**: Python's message for "the type is right, but I can't do it with this value".

## The idea

**1. `int` and `float` make numbers.** You know the names from 5b. With brackets, they turn a text into that type. This is called **converting**, or a cast:

```python
print("8" + "8")
print(int("8") + int("8"))
print(float("2.5") * 2)
```
```text
88
16
5.0
```

Take `int` for things you count, and `float` for things you measure or pay. Spaces around the number don't matter: `int(" 8 ")` is 8.

**2. Brackets inside brackets.** Usually you convert right where you ask:

![int(input("Rooms? ")) is read from the inside out: input gives the text "12", int makes the number 12](inside-out.svg)

In words: Python starts with the innermost brackets. `input` asks, and gives the text `"12"`. `int` gets this text, and gives the number 12. That's stored under `rooms`. Count the brackets at the end: every one that opens has to close, so there are two.

If that's too much for one line, do it in two. It's exactly the same:

<!-- typed: 12 -->
```python
answer = input("Rooms? ")
rooms = int(answer)
print(rooms + 1)
```
```text
Rooms? 12
13
```

**3. When it can't.** `int("twelve")` makes no sense for Python, and it stops with a **ValueError**. The message shows what it got:

```python
>>> int("twelve")
Traceback (most recent call last):
  ...
ValueError: invalid literal for int() with base 10: 'twelve'
```

"Invalid literal" is a complicated way of saying "this doesn't look like a number". The same happens with `int("2.5")`, because that isn't a whole number, with an empty answer, and with a decimal comma. Later (5p), your program will catch this and ask again. For now, it may stop.

**4. The other way.** `str(12)` makes the text `"12"`. You rarely need it, because `print` and f-strings do it for you.

## Demo

**Where:** this lesson's folder. **Goal:** calculate with what somebody types. Open [`demo.py`](demo.py) in VS Code and run it with ▶, or type this in the terminal, from the main course folder:

```powershell
cd courses\course5-pythonFromZero\5f_converting
py demo.py
```

```python
seats = int(input("How many people need a licence? "))
price = float(input("Price for one, per month? "))

per_month = seats * price
print(f"That's {per_month:.2f} per month, and {per_month * 12:.2f} per year.")
print(f"One more person makes {seats + 1}.")
```

Type `25` and then `4.8`. **You should see:**

<!-- typed: 25 | 4.8 -->
```text
How many people need a licence? 25
Price for one, per month? 4.8
That's 120.00 per month, and 1440.00 per year.
One more person makes 26.
```

* People are counted: `int`. A price has decimals: `float`.
* The number is made once, at the top. After that, you calculate with `seats` and `price` as if you'd written them yourself.

Then try to break it: type `many`, or `4,8` with a comma. Read the last line of the error. Which text did Python get?

**To start over:** change what you like, and run it again. In GitHub Desktop, *Discard changes* brings the old file back.

## More examples

More practice with texts and numbers, for whenever you want it.

**1. Convert first, then add.** It makes a difference where the brackets are:

```python
morning = "7"
evening = "5"
print(int(morning + evening))
print(int(morning) + int(evening))
```

```text
75
12
```

In the first line, `+` glues two texts together, and `int` makes a number of `"75"`. That's no error, and it's still wrong. In the second line there are two numbers before the `+` does anything.

**2. From a float to an int.** `int` also takes a number. Then it cuts off everything behind the point:

```python
print(int(7.2))
print(int(7.9))
print(int(float("7.9")))
```

```text
7
7
7
```

It doesn't round: 7.9 becomes 7. The last line shows the way from a text with a point to a whole number. `float` reads the text, and `int` cuts.

**3. People add units.** You ask for the size of a disk, and somebody types `500 GB`:

```python
size = int("500 GB")
```

Python stops with `ValueError: invalid literal for int() with base 10: '500 GB'`. A letter isn't a digit. For now, the best repair is a better question, so that nobody has to guess: `input("Size in GB (only the number)? ")`.

**4. A calculator for the help desk.** How long does it take to copy the files to a new computer?

```python
gigabytes = float(input("How many GB? "))
speed = int(input("MB per second? "))
minutes = gigabytes * 1000 / speed / 60
print(f"About {minutes:.0f} minutes.")
```

<!-- typed: 37.2 | 50 -->
```text
How many GB? 37.2
MB per second? 50
About 12 minutes.
```

The size can have a point, so it's a `float`. `:.0f` shows no digits behind the point: nobody needs to know it better than that.

**5. Now you.** Which of the two prints 42, and what does the other one print?

```python
print(str(4) + "2")
print(4 + int("2"))
```

<details><summary>Answer</summary>

```text
42
6
```

In the first line, the 4 becomes a text, so `+` glues. In the second line, the `"2"` becomes a number, so `+` calculates. It's always the types that decide.

</details>

## Predict

Open [`quiz.txt`](quiz.txt). Its first 2 questions show a short program. Write down what it prints **before** you run anything. A wrong guess is useful: it shows you what to look at again.
When you've written your guess, make a file `try.py`, type the program into it, and run it. Did it do what you thought?

## Guided practice

Open [`guided.py`](guided.py) and run it (`py guided.py`). Backups fill up a disk. It asks you two questions first. Answer with numbers, for example `500` and `12.5`. The checks then try their own answers.

The bottom of the file checks your work: `[ok]` means that a step is right, and `[not yet]` comes with a hint. Fill in one gap, save, run it, and look again. You're finished when it says `All done.` It isn't graded, and you don't have to understand the checking part.

## Your turn

There are two programs.

**Part 1.** Finish [`greet.py`](greet.py). It asks for a name, and then for an age. The last line that it prints is:

```
Hello, Ada! Next year you will be 37.
```

Here the person typed `Ada` and `36`. It also has to work with spaces around both answers. Delete the two lines with `FILLMEIN`, and write your own ones there. (The word `raise` in the second one just stops the program on purpose.)

**Part 2.** Finish [`exercise.py`](exercise.py). It writes the total of an invoice. Ask for the number of hours (like `7.5`), then for the price of one hour (a whole number, like `80`), and then for the number of the invoice (like `41`). Print two lines:

```
Invoice 41: 600.00
Next invoice: 42
```

You can choose the words of the questions. Put them inside `input(...)`.

Check it from the main course folder (`cd ..\..\..` takes you there):

```powershell
py check.py 5f
```

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `TypeError: can only concatenate str (not "int") to str` | you calculate with a text | `int(...)` around the `input(...)` |
| `ValueError: invalid literal for int() with base 10: '7.5'` | `int` only takes whole numbers | `float(...)` |
| `ValueError: could not convert string to float: '7,5'` | a decimal comma | type a point |
| `SyntaxError: '(' was never closed` | two brackets open, one closes | `int(input("..."))`, with two at the end |
| `NotImplementedError: FILLMEIN` | the last line of the skeleton of `greet.py` is still there | delete it |

Something else? See [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md). If you've been at this for more than 110 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now answer the other questions in [`quiz.txt`](quiz.txt), without looking back. Save, then check: `py check.py 5f`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Somebody's program asks for two prices, 10 and 20, and says that the sum is 1020. What happened?

<details><summary>One good answer</summary>Both answers are still texts, so <code>+</code> glued them together. They need <code>float(...)</code> or <code>int(...)</code> around the <code>input(...)</code>.</details>

## Stop point
✅ Good place to stop, or carry on with [5g: comparisons, True and False](../5g_comparisons/README.md).

## Optional challenge
Write a converter: ask for a temperature in Celsius and show it in Fahrenheit (times 9, divided by 5, plus 32). (Not graded.)

---
← [5e: input](../5e_input/README.md) · Next: **[5g: comparisons, True and False →](../5g_comparisons/README.md)**
