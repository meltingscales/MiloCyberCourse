# 5l: Functions

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5l: functions**

**Time:** 35–55 min · **Before you start:** [5k: while loops](../5k_while_loops/README.md)

**Ready?** Can you write a loop that prints each text of a list? If not, reread 5j first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5k: what does <code>break</code> do?
   <details><summary>Answer</summary>It ends the loop at once. The program goes on under the loop.</details>
2. From 5j: what does a <code>for</code> loop do with a list?
   <details><summary>Answer</summary>It runs its indented block once for each thing in the list.</details>
3. From 1a: what's the difference between a command and its arguments?
   <details><summary>Answer</summary>The command says what to run. The arguments say what it should work on.</details>

## Why it matters
Up to now, you copied lines when you needed them twice. Then a phone number changes, and you have to find every copy. A function has a name, and is written once. Every bigger program is made of them, and so is every tool that you'll use in this course.

## You will be able to
- write a function, and call it
- say in which order the lines of a program run
- find out why a function does nothing

## New words
- **[function](../../course0-computerFoundations/GLOSSARY.md#function)**: some lines of code with a name.
- **[call (function)](../../course0-computerFoundations/GLOSSARY.md#call-function)**: use a function. You write its name with `()` behind it, and its lines run.
- **[docstring](../../course0-computerFoundations/GLOSSARY.md#docstring)**: a text in the first line of a function that says what it's for.

## The idea
**1. A function is a block with a name.** You've used functions all along: `print`, `input`, `len`. Now you make your own:

```python
def greet():
    print("Good morning!")
    print("How can I help?")
```

`def` is short for *define*. Then come the name, the brackets and a colon. The lines of the function are **indented**, like the block of an `if`. The first line that isn't indented any more doesn't belong to it.

**2. `def` only teaches. A call does it.** When Python comes to `def`, it learns the function, and prints nothing. The lines run when you **call** it: `greet()`. Without the brackets, `greet` alone does nothing.

![A program with the function greet at the top, and three lines below. An arrow goes from the call up into the function, and a second one back to the line under the call](call.svg)

In words: Python runs the lines from top to bottom. At `greet()` it jumps to the function, runs its two lines, and comes back. Then it goes on with the line *under* the call. A second `greet()` would do all that again.

Because Python reads from the top, the `def` has to stand above the call.

**3. Functions can call functions.** A small one does one thing, and a bigger one puts small ones together. Change the small one, and everybody who uses it gets the change.

Two things that you'll see in the exercises from now on:

* The text in """three quotes""" under a `def` is a [docstring](../../course0-computerFoundations/GLOSSARY.md#docstring). It's for people. Python doesn't do anything with it.
* `raise NotImplementedError("FILLMEIN")` means "nobody has written this function yet", and stops the program. Delete that line, and the comment with the hint, and write your own lines there. What `raise` is, you learn in 5p.

## Demo
[`demo.py`](demo.py) prints the same notice twice. Read it first. Then open a terminal in this folder, and run it:

```
py demo.py
```

You should see:

```text
The program starts here.
------------------------------
Something strange? Tell the help desk.
Phone 4711, or help@example.com
------------------------------
Some other work ...
------------------------------
Something strange? Tell the help desk.
Phone 4711, or help@example.com
------------------------------
The end.
```

Line by line:

* Python learns three functions, and prints nothing.
* `print("The program starts here.")` is the first line that isn't indented. So it's the first one that prints.
* `print_notice()` jumps up. This function calls two others: the line, the help text, the line again. `"-" * 30` is a text of 30 dashes.
* Then it goes on under the call. The second `print_notice()` prints the same four lines again.

If the phone number changes, you change **one** line. Try it: change it, save, and run it again. Both notices have the new number.

## More examples

Optional. Put a finger on the line that Python is at, and follow the jumps.

**1. Learned, but never called.** Two functions, one call:

```python
def lock_up():
    print("Lock the door.")

def lights_off():
    print("Switch off the lights.")

lights_off()
```

```text
Switch off the lights.
```

`lock_up` is a perfectly good function. But nobody called it, so the door stays open. If a function "does nothing", look for its call first.

**2. One line too far left.** The last line should belong to the function:

```python
def closing():
    print("Save your work.")
print("Log out.")

closing()
closing()
```

```text
Log out.
Save your work.
Save your work.
```

`print("Log out.")` isn't indented, so it isn't part of `closing`. It runs once, on the way down, and even before the first call. Move it to the right, and each call prints both lines:

```python
def closing():
    print("Save your work.")
    print("Log out.")

closing()
closing()
```

```text
Save your work.
Log out.
Save your work.
Log out.
```

**3. The call comes too early.** Python reads from the top, and at the first line it hasn't seen the `def` yet:

```python
say_hello()

def say_hello():
    print("Hello!")
```

It stops with `NameError: name 'say_hello' is not defined`. The repair: the `def` goes up, and the call goes under it.

**4. Call it from a loop.** A small office has three meeting rooms, and the same things have to be done in each one:

```python
def check_room():
    print("  - windows closed?")
    print("  - screen locked?")

for room in ["blue", "green", "attic"]:
    print("Room:", room)
    check_room()
```

```text
Room: blue
  - windows closed?
  - screen locked?
Room: green
  - windows closed?
  - screen locked?
Room: attic
  - windows closed?
  - screen locked?
```

The loop decides *how often*, and the function knows *what*. A third question for every room is now one more line.

**5. Now you.** In which order do the letters come?

```python
def one():
    print("B")

def two():
    print("A")
    one()
    print("C")

one()
two()
```

<details><summary>Answer</summary>

```text
B
A
B
C
```

The first call at the bottom is `one()`, so B comes first. Then `two` prints A, jumps into `one` for the B, comes back, and goes on with C.

</details>

## Predict
Open [`quiz.txt`](quiz.txt). The questions q1 to q3 show short programs. Work out in your head what they print, and write it down. Only then type one of them into a file of your own, and run it. A wrong guess is useful: it shows you what to look at again.

## Guided practice
Open [`guided.py`](guided.py). It has three functions that print a visitor badge, with four gaps. Fill one gap, save, and run it:

```
py guided.py
```

It says `[ok]` or `[not yet]` for each step, with a hint. At the end it says `All done.` It isn't graded.

## Your turn
Open [`exercise.py`](exercise.py). A shift starts and ends with the same checklist. Write the three functions: the title, the numbered items, and the one that puts them together. The text at the top shows what the program has to print.

```
py exercise.py
```

Check it from the main course folder: `py check.py 5l`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| nothing appears, and no error | the functions are there, but nobody calls them | write the name with `()`, not indented |
| `NameError: name 'greet' is not defined` | the call stands above the `def`, or the names differ | put the functions first, and compare the names |
| `IndentationError: expected an indented block` | the lines under `def` aren't indented | four spaces in front of each |
| `NotImplementedError: FILLMEIN` | you called a function that isn't written yet | delete the `raise` line, and write your own |
| the text appears once, at a strange place | a line that should be in the function isn't indented | indent it |

If you've been at this for more than 110 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now the rest of [`quiz.txt`](quiz.txt), without looking back. Save, then check from the main course folder: `py check.py 5l`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What's the difference between writing a function and calling it?

<details><summary>One good answer</summary>Writing it with <code>def</code> gives some lines a name. Python only remembers them. Calling it, with the name and the brackets, runs those lines. Then the program goes on under the call. You write it once, and call it as often as you like.</details>

## Stop point
✅ Good place to stop, or carry on with [5m: Parameters and return values](../5m_return_values/README.md).

## Optional challenge
Look at a program that you wrote in 5h or 5k. Are there lines in it that belong together? Give them a name. (Not graded.)

---
← [5k: while loops](../5k_while_loops/README.md) · Next: **[5m: Parameters and return values →](../5m_return_values/README.md)**
