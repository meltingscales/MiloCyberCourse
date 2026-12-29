# 4g: Reading Python's error messages

[README](../../../README.md) › [Courses](../../README.md) › [course4](../README.md) › **4g: reading Python's error messages**

**Time:** 50–80 min · **Before you start:** [4f: is everything set up?](../4f_setup_check/README.md)

**Ready?** Can you run a program from its own folder, change one line and run it again? If not, reread [4d](../4d_run_a_program/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 4f: a package is installed, but the program says that it isn't there. How can that be?
   <details><summary>Answer</summary>It's installed for another Python than the one that runs the program. Each Python has its own packages.</details>
2. From 4d: you see <code>KeyboardInterrupt</code> at the end of a program. Is there a mistake in it?
   <details><summary>Answer</summary>No. Somebody stopped it with Ctrl+C.</details>
3. From 0f: what are the four kinds of problem?
   <details><summary>Answer</summary>Setup, folder, typo, permission.</details>

## Why it matters
Everybody who works with programs sees errors all day. The difference between a beginner and a professional isn't fewer errors. It's thirty seconds of reading in place of thirty minutes of guessing.

## You will be able to
- find the kind, the file and the line in a Python error
- say what six common errors want from you
- repair a program with several mistakes, one at a time

## New words
- **[traceback](../../course0-computerFoundations/GLOSSARY.md#traceback)**: Python's report about an error: where it was, and what went wrong.

## The idea

**1. Read it from the bottom.** You did this in 0f. Now look closer:

![A traceback, with the last line marked as the first thing to read, then the file and line, then what was printed before](traceback.svg)

In words:
1. **What.** The last line: first the *kind* of error (`NameError`), then a sentence about it. Read it word by word.
2. **Where.** Above it: the file, the line number, and the line itself. The `^` signs point at the part that Python stopped at. In VS Code, hold **Ctrl** and click on the file's path in the terminal to go there, or press **Ctrl+G** and type the number.
3. **Until when.** Above the word "Traceback" stands what the program printed before it stopped.

Sometimes there's a guess at the end: `Did you mean: 'printer'?`. It's often right, but it's a guess.

**2. Two moments.** Before Python does anything, it reads the *whole* text once. If it can't understand the text, you get a `SyntaxError` or an `IndentationError`, and **not one line runs**. All other errors come up *while* it runs: the lines before have been done, and the program stops in the middle. That's why some errors come with output above them, and others don't.

**3. Six errors, and what they want.**

| Kind | It means | Example | What you do |
|---|---|---|---|
| `SyntaxError` | the text isn't valid Python | `print("Hi)`: `unterminated string literal`. `print("Hi"`: `'(' was never closed` | look for a missing `"` or `)`, on that line or just before it |
| `IndentationError` | there are spaces at the start of a line that shouldn't have any | `unexpected indent` | let the line begin at the very left. (Later you'll use such spaces on purpose) |
| `NameError` | Python doesn't know this name | `name 'flor' is not defined` | compare the spelling with the line that gave it a value. Capitals count. Or: a text without quotes |
| `TypeError` | the thing is there, but it's the wrong kind for this | `can only concatenate str (not "int") to str`: a text `+` a number | in `print`, use a comma in place of the `+`: `print("Floor:", floor)` |
| `FileNotFoundError` | there's no file with that name where Python looks | `No such file or directory: 'list.txt'` | compare the name with the explorer. Then ask: which folder is the terminal in? (4d) |
| `ModuleNotFoundError` | a line `import ...` asks for a toolbox that isn't there | `No module named 'pandas'` | is the name spelled right? Then it's a package: install it (4f) |

"Concatenate" means "join together". `str` (string) is a text, `int` (integer) is a whole number.

**4. One at a time.** Python stops at the *first* error, so it can't tell you about the others. Repair that one, save, run it again. A *new* message, further down, is **progress**. And change only one thing at a time. If you change three, you don't know which one helped (2j).

## Demo

**Where:** the terminal, in this lesson's folder: `cd courses\course4-devEnvironment\4g_error_messages`. **Goal:** read an error, and repair it.

[`demo.py`](demo.py):

```python
# This program stops with an error, on purpose. Read the message from the bottom.
floor = 3
print("Floor:", floor)
print("Seats:", seats)
print("This line is never reached.")
```

Run it with `py demo.py`. **You should see** this:

```
Floor: 3
Traceback (most recent call last):
  File "C:\...\4g_error_messages\demo.py", line 4, in <module>
    print("Seats:", seats)
                    ^^^^^
NameError: name 'seats' is not defined
```

From the bottom: there's no name `seats`. It's in line 4 of `demo.py`. And right: no line ever gave `seats` a value. The line above it worked (`Floor: 3`), and the one below was never reached.

Repair it: add a line `seats = 20` below `floor = 3`, save, and run it again.

## More examples

Read these if you'd like to see a few more errors before you repair some yourself. All messages are real ones.

**1. A text without quotes.** Line 2 of `desk.py` is `print(Lobby)`:

```
Desks:
Traceback (most recent call last):
  File "C:\work\desk.py", line 2, in <module>
    print(Lobby)
          ^^^^^
NameError: name 'Lobby' is not defined
```

There's no spelling mistake to find. Python thinks that `Lobby` is a name, because it has no quotes. `print("Lobby")` is right.

**2. Something is missing between two things.**

```
  File "C:\work\comma.py", line 3
    print("Where:" printer)
          ^^^^^^^^^^^^^^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
```

The guess is right: `print("Where:", printer)`. Lines 1 and 2 printed nothing, although they're fine. That's normal for a `SyntaxError`: Python hasn't started yet.

**3. An error that isn't in the table.** You'll meet new ones all the time, and you read them in the same way:

```
Pages: 90
Traceback (most recent call last):
  File "C:\work\pages.py", line 4, in <module>
    print("Each:", pages / people)
                   ~~~~~~^~~~~~~~
ZeroDivisionError: division by zero
```

*What:* something was divided by zero. *Where:* line 4, and the `^` points at the `/`. So `people` must be 0. *Until when:* the first output came. Now look for the line that gives `people` its value. The mistake can be there, and not in line 4.

**4. Now you.** What, where, and until when? And what would you ask first?

```
Reading the visitor list...
Traceback (most recent call last):
  File "C:\work\visitors.py", line 6, in <module>
    names = open("visitors.txt", encoding="utf-8").read()
            ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
PermissionError: [Errno 13] Permission denied: 'visitors.txt'
```

<details><summary>Answer</summary>

*What:* permission denied for `visitors.txt`. *Where:* line 6 of `visitors.py`. *Until when:* it printed its first line. The program and the file's name are fine: Python found the file, or it would say `FileNotFoundError`. So the question isn't "what's wrong with the program?", but "may I read this file?" You'd ask the person who owns it, and not start the program as administrator to get around it.

</details>

## Your turn

Seven programs are broken. At the top of each stands what it should print.

| | |
|---|---|
| [`r1_welcome.py`](r1_welcome.py) | one mistake |
| [`r2_printer.py`](r2_printer.py) | one mistake |
| [`r3_chairs.py`](r3_chairs.py) | one mistake |
| [`r4_room.py`](r4_room.py) | one mistake |
| [`r5_soup.py`](r5_soup.py) | one mistake |
| [`r6_tables.py`](r6_tables.py) | one mistake |
| [`r7_shift.py`](r7_shift.py) | three mistakes, one after the other |

For each one: **run it, read the last line, go to the line, repair one thing, save, run it again.** Don't delete lines of the program: they all have a job. When it prints the right thing, delete the line with `FILLMEIN`.

Then do the [quick quiz](quiz.txt), and check everything from the main course folder: `py check.py 4g`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the same error after your repair | not saved, or you repaired another file | look for the dot on the tab (4c), and at the file's name in the error |
| the line in the message looks fine | the mistake is just *before* it | look at the end of the line above |
| `FileNotFoundError: 'soup.txt'`, but the name is right | the terminal is in the wrong folder | go to this lesson's folder (4d) |
| `SYNTAX:` in the grader's table | Python can't read the file at all | run the program itself, and read its error |
| you're completely lost in a file | too many changes | GitHub Desktop: right-click the file, **Discard changes**, and start that one again |

If you've been at this for more than 160 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py 4g`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A program with ten lines has a missing `)` in line 9. Why don't you see the output of the first eight lines?

<details><summary>One good answer</summary>Python reads the whole text before it does anything. It can't understand line 9, so it doesn't start at all.</details>

## Stop point
✅ Good place to stop, or carry on with [4h: the debugger](../4h_debugger/README.md).

## Optional challenge
Break `demo.py` yourself in three new ways, and say before each run which kind of error will come. (Not graded.)

---
← [4f: is everything set up?](../4f_setup_check/README.md) · Next: **[4h: the debugger →](../4h_debugger/README.md)**
