# 5p: Errors and exceptions (milestones: data types, addition)

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5p: errors and exceptions**

**Time:** 90–150 min, in two sessions · **Before you start:** [5o: Tuples and sets](../5o_tuples_sets/README.md)

**Ready?** Can you turn a text into a number with `int()`? If not, reread 5f first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5o: how do you give back two values from a function?
   <details><summary>Answer</summary><code>return a, b</code>. They come back as a tuple, and you can unpack it.</details>
2. From 5f: why does <code>int("3 apples")</code> stop the program?
   <details><summary>Answer</summary>The text isn't a whole number, so it can't be converted.</details>
3. From 0f: which two things do you look for in an error message?
   <details><summary>Answer</summary>Where it happened, and what went wrong.</details>

## Why it matters
People type "ten" where a number belongs. Files are missing. Until now, every such thing ended your program. A program that others use has to say "that's no number", and go on. For an attacker, a server that stops at a strange input is a present.

## You will be able to
- catch an error, and decide what happens then
- say which errors to catch, and which ones not
- finish two old milestones: a file full of small functions, and a program that adds two numbers

## New words
- **[exception](../../course0-computerFoundations/GLOSSARY.md#exception)**: an error that happens while the program runs. If nobody catches it, the program stops with a traceback.

## The idea
**1. Exceptions have names.** You've met some of them in the last line of a traceback. The name says what kind of problem it is:

| Name | It happens when | Example |
|---|---|---|
| `ValueError` | the kind is right, but the content doesn't fit | `int("abc")` |
| `ZeroDivisionError` | you divide by 0 | `5 / 0` |
| `KeyError` | a dictionary doesn't have the key | `ports["toaster"]` |
| `TypeError` | the kinds don't fit together | `"a" + 1` |

Python says that an exception is **raised**. The line `raise NotImplementedError(...)` in the exercises does it on purpose.

**2. `try` and `except`.** Put the line that can fail under `try`, and what to do then under `except`:

```python
try:
    floor = int(text)
    print("thank you")
except ValueError:
    print("please type a number")
    floor = 0
print("next question")
```

```mermaid
flowchart TD
    T["<b>try:</b> floor = int(text)"] -->|"it works"| N["the rest of the try block:<br>thank you"] --> E["next question"]
    T -->|"ValueError"| X["<b>except ValueError:</b><br>please type a number, floor = 0"] --> E
```

In words: if `int` works, the `try` block goes on to its end, and the `except` block is skipped. If `int` fails, Python jumps *at once* to the `except` block. "thank you" is never printed. Either way, the program then goes on below.

If something should only happen when it worked, you can also put it under `else:`, after the `except` block.

**3. Catch only what you expect.** Write the name of the exception, and keep the `try` block short: only the line that can fail.

`except:` without a name catches *everything*. That sounds safe, and it isn't. If you mistype a variable's name, that's an exception too, and you'd never hear about it. An exception that you didn't expect should stop the program: then you see it, and can repair it.

**4. Two things that the milestones need.** Every value has a type, and the type has a name. `type(2.5).__name__` is the text `float` (there are two underscores on each side).

And you can put any value behind an `if`, not only True and False. Python counts these as false: `0`, `0.0`, an empty text, an empty list, dictionary, tuple or set, and `None`. Everything else is true. So `if names:` means "if there's something in the list". Careful: the text `"no"` is true, because it isn't empty. `bool(value)` tells you what Python thinks.

Two new type hints: `value: object` means that any kind of value may go in. And `|` means *or*, not only in front of `None`: `int | str` is a whole number or a text.

## Demo
Read [`demo.py`](demo.py), and then run it with `py demo.py`:

```text
text: 12
   int() worked
   seats: 12
text: twelve
   int() failed, so we land here
   seats: 0
text:  7 
   int() worked
   seats: 7
lab has 12 seats
attic isn't in the list
The program is still running.
```

Line by line:

* For `12`, both lines of the `try` block run, and the `except` block is skipped.
* For `twelve`, `int` fails. "int() worked" doesn't appear: Python has already jumped.
* ` 7 ` has spaces around it. `int` doesn't mind those.
* In the second loop, the attic isn't in the dictionary. The `KeyError` is caught, and the loop goes on.
* The last line proves it: the program got to its end.

Now take the `try` and `except` out of a copy of the file, and run that. The traceback is the one that you know from 4g.

## More examples

Optional reading, and good if you aren't sure yet where the `try` belongs.

**1. Inside or outside the loop?** Three temperatures from a server room, and the sensor failed once. Here the whole loop is in the `try` block:

```python
readings = ["21", "error", "24"]
try:
    for text in readings:
        print(int(text), "degrees")
except ValueError:
    print("one reading is broken")
```

```text
21 degrees
one reading is broken
```

After the exception, Python doesn't go back into the loop. The 24 is lost. If one bad entry shouldn't stop the others, put the `try` *into* the loop:

```python
readings = ["21", "error", "24"]
for text in readings:
    try:
        print(int(text), "degrees")
    except ValueError:
        print("one reading is broken")
```

```text
21 degrees
one reading is broken
24 degrees
```

**2. Two things can go wrong.** Then you can write two `except` blocks. Only the one that fits is run:

```python
def share(files: str, people: str) -> int | str:
    try:
        return int(files) // int(people)
    except ValueError:
        return "please use digits"
    except ZeroDivisionError:
        return "nobody is there"

print(share("30", "4"))
print(share("30", "four"))
print(share("30", "0"))
```

```text
7
please use digits
nobody is there
```

**3. Ask until it fits.** With `while True` and `break` (5k), a person gets another chance:

```python
while True:
    try:
        copies = int(input("How many copies? "))
        break
    except ValueError:
        print("Only digits, please.")
print(f"Printing {copies}.")
```

<!-- typed: two | 2 pages | 2 -->
```text
How many copies? two
Only digits, please.
How many copies? 2 pages
Only digits, please.
How many copies? 2
Printing 2.
```

`break` is only reached if `int` worked. Otherwise Python has jumped to the `except` block, and the loop starts again.

**4. An `except` that hides a bug.** This one catches everything. Can you see what's wrong?

```python
speed = 100
try:
    print(700 / sped)
except:
    print("The network is down.")
```

```text
The network is down.
```

The network is fine. There's a typo, `sped`, and the program tells you a wrong story about it. With `except ZeroDivisionError:`, it would have stopped with a `NameError`, and you'd have found the typo in a minute.

**5. Now you.** Which of these lists count as true behind an `if`?

```python
for value in [[], [0], ["", ""]]:
    if value:
        print(value, "is true")
    else:
        print(value, "is false")
```

<details><summary>Answer</summary>

```text
[] is false
[0] is true
['', ''] is true
```

Python only asks whether there's something in the list. A 0 or an empty text is something, too. Only the empty list is false.

</details>

## Predict
Open [`quiz.txt`](quiz.txt). The questions q1 to q3 show short programs. Work out in your head what they print, and write it down. Only then type one of them into a file of your own, and run it. A wrong guess is useful: it shows you what to look at again.

## Guided practice
Open [`guided.py`](guided.py). There are three functions, and each one catches another exception. Fill one gap, save, and run it:

```
py guided.py
```

It says `[ok]` or `[not yet]` for each step, with a hint. At the end it says `All done.` It isn't graded.

## Your turn
**First** the small functions in [`exercise.py`](exercise.py): a port number that may be nonsense, a percentage of nothing, and a list with some bad numbers in it.

```
py exercise.py
```

This is a good place for a break: the milestones can wait until tomorrow.

### Milestones

These two are older than this course. They're the first ones where you put everything together, without a guided part.

* [`datatypes.py`](datatypes.py) has six small functions. You need lists, dictionaries, tuples, and part 4 from above. For `to_number`: try `int` first. If that fails, `float` might still work.
* [`add.py`](add.py) starts nearly empty: you write the whole program. It asks for two numbers, and prints their sum. Run it with good numbers, and then with nonsense.

At the bottom of `datatypes.py` there's the line `if __name__ == "__main__":`. The lines below it run when you start the file with `py datatypes.py`. They don't run when the grader only wants to use your functions. Leave it as it is: 5q explains it.

Check everything from the main course folder: `py check.py 5p`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the program still stops, with another name in the last line | you caught a different exception | write the name from the traceback behind `except` |
| `SyntaxError: expected 'except' or 'finally' block` | there's a `try` without an `except` | add it, at the same indentation as `try` |
| after one bad value, the rest of the list is missing | the `try` stands around the whole loop | put it *into* the loop |
| `UnboundLocalError: cannot access local variable 'n'` | the line in the `try` failed, so `n` never got a value | give it one in the `except` block |
| `Sum: 240` for 2 and 40 | you added texts | convert both with `int` first |

If you've been at this for more than 300 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now the rest of [`quiz.txt`](quiz.txt), without looking back. Save, then check from the main course folder: `py check.py 5p`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why is it a bad idea to write <code>except:</code> without a name?

<details><summary>One good answer</summary>It catches every problem, also the ones that I didn't think of, like a typo in my own code. Then the program goes on with wrong values, and nobody sees a message. So I name what I expect, and let the rest stop the program.</details>

## Stop point
✅ Good place to stop, or carry on with [5q: Imports and modules](../5q_modules/README.md).

## Optional challenge
Write a function `ask_number(question)` that keeps on asking until somebody types a whole number, and gives that back. You need a `while` loop, a `try` and a `return`. It's useful for many programs. (Not graded.)

---
← [5o: Tuples and sets](../5o_tuples_sets/README.md) · Next: **[5q: Imports and modules →](../5q_modules/README.md)**
