# 5a: print

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5a: print**

**Time:** 25–40 min · **Before you start:** [course4](../../course4-devEnvironment/README.md): you can open the course folder in VS Code, and run a `.py` file.

**Ready?** Can you make a new file `try.py` in VS Code, save it, and run it with ▶? If not, go back to [4d](../../course4-devEnvironment/4d_run_a_program/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 4g: Python stops with a <code>SyntaxError</code>. How many lines of the program have already run?
   <details><summary>Answer</summary>None. Python reads the whole text first, and if it can't understand it, it doesn't start.</details>
2. From 4a: why don't you write code in Word?
   <details><summary>Answer</summary>A <code>.docx</code> holds much more than the text, and Word changes the quotes. Code is plain text.</details>
3. From 1e: what does <code>py hello.py</code> do?
   <details><summary>Answer</summary>It starts Python, and Python runs the code in <code>hello.py</code>.</details>

## Why it matters
Every program has to tell you something: "backup finished", "3 failed logins", "this link looks wrong". In Python, `print` does that. It's also how you look inside a program later, when it doesn't do what you want.

## You will be able to
- write a program that puts lines on the screen
- say what the quotes are for
- leave notes for people in your code

## New words
- **[Python](../../course0-computerFoundations/GLOSSARY.md#python)**: the programming language of this course.
- **[string](../../course0-computerFoundations/GLOSSARY.md#string)**: a programmer's word for a piece of text. In Python it stands in quotes.
- **[comment](../../course0-computerFoundations/GLOSSARY.md#comment)**: a note in the code for people. The computer skips it.

## The idea

**1. A program is a list of instructions.** Python starts at the top, does one line, and goes to the next one. In [4a](../../course4-devEnvironment/4a_source_code/README.md) you read programs like that. Now you write them. `print` is an instruction: "put this on the screen".

![The line print("Backup finished") in parts: the name of the instruction, the brackets, and the text in quotes](print.svg)

In words: first the name, `print`, in small letters. Then brackets, and between them what you want to see. The text is in quotes. Two `print` lines give two lines on the screen:

```python
print("Backup started")
print("Backup finished")
```
```text
Backup started
Backup finished
```

**2. Quotes say: this is text.** Python puts exactly what's between them on the screen, and doesn't think about it. The quotes themselves don't appear. Such a text is called a **string**.
You can use `"double"` or `'single'` quotes, as long as both ends are the same. That's handy when there's an apostrophe in your text:

```python
print("Don't open it")
```
```text
Don't open it
```

Without quotes, Python thinks that a word is the *name* of something it should know. It doesn't know it, and stops with a `NameError`.

**3. Several things in one line.** Put commas between them, outside the quotes. Python prints them next to each other, with one space in between. A number doesn't need quotes. And `print()` with nothing in it gives an empty line:

```python
print("Open tickets:", 7)
print()
print("Room", 12, "is free")
```
```text
Open tickets: 7

Room 12 is free
```

**4. Notes for people.** Everything after a `#` is a **comment**. Python skips it, as you saw in 4a. Use it to say *why* you do something. You can also put a `#` in front of a line to switch it off for a while.

```python
# The night shift reads this at 22:00
print("Lights off")
# print("Lights on")
```
```text
Lights off
```

## Demo

**Where:** this lesson's folder. **Goal:** see every part of "The idea" in one small program. Open [`demo.py`](demo.py) in VS Code and run it with ▶, or type this in the terminal, from the main course folder:

```powershell
cd courses\course5-pythonFromZero\5a_print
py demo.py
```

```python
# A note for the night shift
print("Night shift, 14 May")
print()
print("Backups checked:", 3)
print("Doors locked:", 5, "of", 5)
print('The alarm says "ready"')
# print("Coffee machine broken")
```

**You should see:**

```text
Night shift, 14 May

Backups checked: 3
Doors locked: 5 of 5
The alarm says "ready"
```

Line by line:
* The first line is a comment, so nothing happens.
* `print()` makes the empty line.
* `"Backups checked:", 3` is a text and a number. The space between them comes from the comma.
* The next one has four things, so there are three commas.
* The text with `"ready"` has double quotes inside. That's why it stands in single ones.
* The last line starts with `#`. It's switched off.

**To start over:** change what you like, and run it again. In GitHub Desktop, *Discard changes* brings the old file back.

## More examples

You can skip these if the demo was clear. If you're not sure yet, take them one by one: look at the program, guess, and only then look at the output.

**1. Commas or your own spaces?** A comma gives you one space. If you want more, or none, write the text yourself: every space between the quotes stays.

```python
print("Mouse:", 12)
print("Mouse:     12")
print("Keyboard:  3")
```

```text
Mouse: 12
Mouse:     12
Keyboard:  3
```

The first line has a text and a number. The other two are one text each, with the spaces typed in.

**2. One space too many.** This happens to everybody:

```python
print("Price: ", 5)
print("Price:", 5)
print("You have", 3, "messages", ".")
print("You have", 3, "messages.")
```

```text
Price:  5
Price: 5
You have 3 messages .
You have 3 messages.
```

In the first line there's a space in the text, *and* one from the comma. In the third one, the comma puts a space in front of the dot. The repair is the same both times: let the comma make the space, and put the dot into the text.

**3. The text that ends too early.** This program doesn't run:

```python
print('It's closed today')
```

Python stops with `SyntaxError: unterminated string literal (detected at line 1)`. For Python, the text is over at the second `'`, so it's only `It`. The rest makes no sense to it. Take the other kind of quotes around it:

```python
print("It's closed today")
```

```text
It's closed today
```

**4. A message for the office.** Work texts often mix all of it: an empty line, numbers, and a note for whoever changes the program next.

```python
# Send this when the Wi-Fi in the meeting room is down
print("To everybody on floor", 2)
print()
print("The Wi-Fi is down until", 11, "o'clock.")
print("Please use the cable at your desk.")
```

```text
To everybody on floor 2

The Wi-Fi is down until 11 o'clock.
Please use the cable at your desk.
```

**5. Now you.** What does this print? Watch the `#` signs.

```python
# print("one")
print("two")  # print("three")
print("# four")
```

<details><summary>Answer</summary>

```text
two
# four
```

The first line is switched off. In the second one, only the part behind the `#` is. And in the last one, the `#` stands between quotes, so it's text like any other.

</details>

## Predict

Open [`quiz.txt`](quiz.txt). Its first 3 questions show a short program. Write down what it prints **before** you run anything. A wrong guess is useful: it shows you what to look at again.
When you've written your guess, make a file `try.py`, type the program into it, and run it. Did it do what you thought?

## Guided practice

Open [`guided.py`](guided.py) and run it (`py guided.py`). It's a sign for the door of the server room, with four things to do.

The bottom of the file checks your work: `[ok]` means that a step is right, and `[not yet]` comes with a hint. Fill in one gap, save, run it, and look again. You're finished when it says `All done.` It isn't graded, and you don't have to understand the checking part.

## Your turn

Finish [`exercise.py`](exercise.py). It's a notice for the wall of the help desk, and it should print exactly these five lines:

```
HELP DESK
Open tickets: 14

Don't share your password.
Your password is yours, "just this once" too.
```

* The third line is empty.
* The last line has quotes in it.

The grader compares every letter, space and dot. That's not to annoy you: a computer doesn't guess what you mean, and that's a good thing to get used to now.

Check it from the main course folder (`cd ..\..\..` takes you there):

```powershell
py check.py 5a
```

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `NameError: name 'Hello' is not defined` | the quotes are missing, so Python looks for something called Hello | `print("Hello")` |
| `NameError: name 'Print' is not defined` | capitals count | `print`, in small letters |
| `SyntaxError: unterminated string literal` | a text starts with a quote, and the second one is missing or of the other kind | the same quote at both ends |
| `SyntaxError: invalid syntax`, and then `Perhaps you forgot a comma?` or `Is this intended to be part of the string?` | there's no comma between two things, or a quote inside the text ended it too early | a comma, or the other kind of quotes around the text |
| `can't open file ... No such file or directory` | the terminal is in another folder | `cd` to the lesson's folder. `ls` should show `exercise.py` |

Something else? See [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md). If you've been at this for more than 80 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now answer the other questions in [`quiz.txt`](quiz.txt), without looking back. Save, then check: `py check.py 5a`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What's the difference between `print(5 + 5)` and `print("5 + 5")`?

<details><summary>One good answer</summary>In quotes, it's text. Python shows it as it is: 5 + 5. Without quotes, Python calculates first, and shows 10.</details>

## Stop point
✅ Good place to stop, or carry on with [5b: numbers and text](../5b_numbers_and_text/README.md).

## Optional challenge
Draw something with several `print` lines: a house, a lock, or your name in big letters. (Not graded.)

---
← [course4's assessment](../../course4-devEnvironment/4i_assessment/README.md) · Next: **[5b: numbers and text →](../5b_numbers_and_text/README.md)**
