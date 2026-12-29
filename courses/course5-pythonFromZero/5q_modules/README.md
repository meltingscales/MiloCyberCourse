# 5q: Imports and modules

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5q: imports and modules**

**Time:** 45–70 min · **Before you start:** [5p: Errors and exceptions](../5p_exceptions/README.md)

**Ready?** Can you write a function that gives a value back, and call it? If not, reread [5m](../5m_return_values/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5p: the line in a <code>try</code> block fails. What does Python do then?
   <details><summary>Answer</summary>It jumps to the matching <code>except</code> block at once, and goes on under it.</details>
2. From 5l: what does Python do when it comes to a <code>def</code>, and when does the function run?
   <details><summary>Answer</summary>It learns the function. The function runs when somebody calls it.</details>
3. From 0c: where is it safe to get software from?
   <details><summary>Answer</summary>From the maker's own site, or from a trusted store or package tool.</details>

## Why it matters
How many days are there between 28 February and 2 March? Somebody has already solved that, leap years included. Python comes with about 200 modules full of finished functions. You'll also want to use your *own* functions in more than one program, without copying them.

## You will be able to
- use functions from modules that come with Python
- make random numbers, and repeat them when you test
- use a file of your own as a module, and explain `if __name__ == "__main__":`

## New words
- **[module](../../course0-computerFoundations/GLOSSARY.md#module)**: a file with Python code that other programs can use.
- **[seed (random numbers)](../../course0-computerFoundations/GLOSSARY.md#seed-random-numbers)**: a start value. The same seed gives the same "random" numbers again.

## The idea
**1. `import` gets a module.** Then you reach its things with a dot, or you take one thing out by name:

```python
import math
print(math.sqrt(81))        # 9.0, the square root

from datetime import date
start = date.fromisoformat("2026-04-28")
end = date.fromisoformat("2026-05-03")
print((end - start).days)   # 5
```

`date.fromisoformat` makes a real date from a text that's written year-month-day. You can subtract two dates, and `.days` is the number of days between them. Imports stand at the top of a file.

What you import can be a type hint, too. In `def weekday(day: date) -> str:`, a date goes in, and not a text that looks like one. And `rng: random.Random` is a generator for random numbers: you'll meet it in part 2.

Where does Python look? First in the folder of the program that you started. Only then in its own collection. So never call a file of yours `random.py` or `datetime.py`: Python would take yours, and wonder why nothing is in it.

An import *runs* the file. That's why you only import what you trust. Python can also download packages that strangers wrote. The same question as in 0c applies: who made it, and is that really its name? In this course, you only need what comes with Python.

**2. Chance, with and without a seed.** The module `random` picks numbers:

```python
import random

rng = random.Random(99)          # a generator with the seed 99
print(rng.randint(1, 10))        # a whole number from 1 to 10
print(rng.choice(["a", "b"]))    # one thing from the list
```

A computer can't roll dice. It calculates numbers that only *look* random, from a start value, the seed. With the same seed, you get the same numbers each time. That's very useful for testing. `random.Random()` with empty brackets takes a new start value each time.

And that's exactly why `random` is wrong for passwords: somebody who can guess the seed knows all the numbers. For secrets, there's the module `secrets`, for example `secrets.choice(...)`. It uses chance from the operating system, which can't be repeated.

**3. Your own file is a module too.** Say `tools.py` and `report.py` are in the same folder:

```mermaid
flowchart LR
    R["<b>report.py</b><br>import tools<br>tools.clean(name)"] -->|"import: runs tools.py once,<br>from top to bottom"| T["<b>tools.py</b><br>def clean(text): ..."]
    T -->|"its functions"| R
```

In words: `import tools` (without `.py`) runs `tools.py` once, and then `report.py` can call its functions with `tools.` in front.

There's a catch. If `tools.py` also has a `print` at the bottom, for trying things out, that would run at each import. This line prevents it:

```python
if __name__ == "__main__":
    print(clean("  Test "))
```

Python gives each file a variable `__name__` (two underscores on each side). In the file that you **start**, it's `"__main__"`. In a file that is **imported**, it's the name of the module, here `"tools"`. So the block under this line only runs when you start the file yourself.

## Demo
Read [`demo.py`](demo.py) and the module that it uses, [`office.py`](office.py). Then run `py demo.py`:

```text
The ticket was open for 18 days
dice: 1 3 5
who makes the coffee: kim
Example Office
VISITOR Milo
My own name is __main__
```

Line by line:

* The two dates are subtracted, and `.days` is a number.
* The generator has the seed 2026. Your three dice are the same as here, and the same each time. Change the seed to see others.
* `office.COMPANY` is a variable in office.py, and `office.badge_text` a function in it.
* The last line shows the `__name__` of the file that you started.

Now start the module itself: `py office.py`. This time its last three lines run. When the demo imported it, they didn't.

## More examples

You can do the exercise without these. They show the modules in a few other situations.

**1. Is it still valid?** A certificate (you'll meet them again in course 7) has a last day. The order of the subtraction tells you if it's over:

```python
from datetime import date

today = date.fromisoformat("2026-09-20")
for text in ["2026-10-02", "2026-09-17"]:
    last_day = date.fromisoformat(text)
    print(text, "days left:", (last_day - today).days)
```

```text
2026-10-02 days left: 12
2026-09-17 days left: -3
```

A negative number means "in the past". Here the day is written in the program, so that the output is always the same. In a real tool, you'd use `date.today()`.

**2. The other way to write a date.** Many people write the day first:

```python
from datetime import date

date.fromisoformat("17.09.2026")
```

Python stops with `ValueError: Invalid isoformat string: '17.09.2026'`. `fromisoformat` only knows the order year, month, day. That's good, in a way: it doesn't guess. (For other forms there's a tool that you'll see in course 9.)

**3. Same seed, same choice.** Which computer gets checked by hand this week?

```python
import random

computers = ["pc-1", "pc-2", "pc-3", "pc-4"]
first = random.Random(7)
second = random.Random(7)
print(first.choice(computers), first.choice(computers))
print(second.choice(computers), second.choice(computers))
```

```text
pc-3 pc-2
pc-3 pc-2
```

Two generators with the seed 7 make the same choices, in the same order. Good for a test. But if a colleague knows the seed, they also know which computers *won't* be checked.

**4. A code that nobody can guess.** For anything secret, take `secrets`:

```python
import secrets

code = ""
for i in range(8):
    code += secrets.choice("ABCDEFGHJKMNPQRSTUVWXYZ23456789")
print(len(code), "characters")
```

```text
8 characters
```

There's no seed here, so I can't show you the code itself: yours will be another one each time. Add a `print(code)` and run it twice. (Look at the letters: O, 0, I, L and 1 are left out. People mix them up when they read a code on the phone.)

**5. Now you.** Next to this program is the `office.py` from the demo. How many lines does it print?

```python
import office
from office import badge_text

print(office.COMPANY)
```

<details><summary>Answer</summary>

```text
Example Office
```

One. The two imports make functions and variables available, and don't print anything. The lines at the bottom of `office.py` stand under `if __name__ == "__main__":`, so they only run when you start that file itself.

</details>

## Predict
Open [`quiz.txt`](quiz.txt). The questions q1 to q3 show short programs. Work out in your head what they print, and write it down. Only then type one of them into a file of your own, and run it. A wrong guess is useful: it shows you what to look at again.

## Guided practice
Open [`guided.py`](guided.py). You need the two dates, a generator, two seeds, and the module office. Fill one gap, save, and run it:

```
py guided.py
```

It says `[ok]` or `[not yet]` for each step, with a hint. At the end it says `All done.` It isn't graded.

## Your turn
Open [`exercise.py`](exercise.py). The first job is at the top: two imports are missing. Then: how old is a password, who gets a surprise check, and is an address in the set of the module [`blocklist.py`](blocklist.py)?

```
py exercise.py
```

Check it from the main course folder: `py check.py 5q`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'blocklst'` | the name is mistyped, or the file is in another folder | compare the names. No `.py` behind it |
| `NameError: name 'date' is not defined` | the import is missing | `from datetime import date` |
| `AttributeError: module 'random' has no attribute 'choice'` | Python found *your* random.py | give your file another name |
| `ValueError: Invalid isoformat string: '28.04.2026'` | the date isn't written year-month-day | `"2026-04-28"` |
| something prints although you only imported it | there are lines outside a function | put them under `if __name__ == "__main__":` |

If you've been at this for more than 140 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now the rest of [`quiz.txt`](quiz.txt), without looking back. Save, then check from the main course folder: `py check.py 5q`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What does <code>if __name__ == "__main__":</code> do?

<details><summary>One good answer</summary>The block under it only runs when I start this file myself. If another program imports the file, the block is skipped, and only the functions are there. So I can keep a few test lines in the file.</details>

## Stop point
✅ Good place to stop, or carry on with [5r: Reading and writing files](../5r_files/README.md).

## Optional challenge
`secrets.token_hex(8)` makes a random text. Run a program with it twice. Then do the same with `random.Random(1)`. Which one would you use for a password reset link? (Not graded.)

---
← [5p: Errors and exceptions](../5p_exceptions/README.md) · Next: **[5r: Reading and writing files →](../5r_files/README.md)**
