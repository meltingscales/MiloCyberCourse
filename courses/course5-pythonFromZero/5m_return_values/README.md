# 5m: Parameters and return values

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5m: parameters and return values**

**Time:** 45–70 min · **Before you start:** [5l: Functions](../5l_functions/README.md)

**Ready?** Can you write a function, and call it? If not, reread [5l](../5l_functions/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5l: what happens when Python comes to a <code>def</code>?
   <details><summary>Answer</summary>It learns the function. The lines in it only run when somebody calls it.</details>
2. From 5h: when does the <code>else</code> block run?
   <details><summary>Answer</summary>When the condition of the <code>if</code>, and those of all the <code>elif</code>, are false.</details>
3. From 1a: you give a command an argument, like a folder's name. What is that good for?
   <details><summary>Answer</summary>The same command can work on different things.</details>

## Why it matters
A function that always does the same is of little use. "Is this port well known?" is a question about *some* port. So values have to go in, and an answer has to come out. Then you can test a function by itself, and that's how you find most mistakes.

## You will be able to
- give a function values to work with
- get an answer back, and use it
- explain the difference between `return` and `print`
- read the type hints in the first line of a function

## New words
- **[parameter](../../course0-computerFoundations/GLOSSARY.md#parameter)**: a name in the brackets of a `def`. It stands for a value that the caller gives.
- **[return value](../../course0-computerFoundations/GLOSSARY.md#return-value)**: what a function gives back.
- **[None](../../course0-computerFoundations/GLOSSARY.md#none)**: Python's word for "no value here".
- **[type hint](../../course0-computerFoundations/GLOSSARY.md#type-hint)**: a note in the code that says what kind of value something should be.

## The idea
**1. Values go in through the brackets.** The names in the `def` line are the parameters. The call gives them their values, in the same order:

```python
def left_over(minutes, size):
    rest = minutes % size
    return rest

rest_today = left_over(95, 60)
```

Here `minutes` is 95 and `size` is 60. These names, and `rest` too, exist only in the function, and only while it runs. That's good: two functions can both have a `name` without getting in each other's way.

**2. `return` gives an answer back.** The call then *turns into* that value. You can keep it in a variable, print it, or calculate with it:

![The values 95 and 60 go into the function left_over as minutes and size. return gives back 35, which takes the place of the call](machine.svg)

In words: the function gets 95 and 60, and calculates 35. In the program, 35 takes the place of `left_over(95, 60)`, so it ends up in `rest_today`.

That's different from `print`. `print` shows a text to a *person*, and the program can't do anything with it any more. `return` gives a value to the *program*, and shows nothing.

A function without a `return` gives back `None`. If you see `None` where your answer should be, you probably printed instead of returning. To ask for it, write `if answer is None:`.

**3. `return` ends the function at once.** The lines under it don't run any more. So you can deal with a special case first:

```python
def ticket_price(age):
    if age < 6:
        return 0
    return 8
```

For a child of 4, the function ends at the first `return`. Everybody else gets to the second one. You don't need an `else`.

**4. Type hints: what goes in, and what comes out?** `left_over(minutes, size)` doesn't tell you what it wants. Whole numbers? Texts? So most functions in this course say it in their first line, from here on:

```python
def left_over(minutes: int, size: int) -> int:
    return minutes % size
```

Read it like this: `minutes` should be an `int`, `size` too, and after the arrow `->` stands what comes back: an `int`. These notes are called [type hints](../../course0-computerFoundations/GLOSSARY.md#type-hint). You know most of the words from 5f:

| Hint | It means |
|---|---|
| `name: str` | a text |
| `seconds: float` | a number with decimals. A whole number is fine, too |
| `stopped: bool` | `True` or `False` |
| `sizes: list[int]` | a list with whole numbers in it |
| `-> None` | nothing comes back. The function only does something, like printing |
| `-> int \| None` | a whole number, or `None` if there's no answer |

They help you in three ways. You see what a function wants before you write it. You see what you must `return`. And VS Code reads them, too: rest the mouse on the name of a function, and it shows you this line.

Python itself **doesn't check them**. `left_over("a", 5)` still starts, and stops with an error in the middle. They're promises, not guards. Your own functions work without them, but writing them is a good habit: before you write the lines, you have to know what goes in and what comes out.

## Demo
Read [`demo.py`](demo.py), and then run it with `py demo.py`:

```text
Today's shift: 7 h 45 min
The meeting: 1 h 35 min
22 is a well-known port
8080 can be anything
showing: hello
show gave back: None
```

Line by line:

* `def to_hours(minutes: int) -> str:` says: a whole number goes in, and a text comes back. `show` has `-> None`, because it only prints.
* `shift = to_hours(465)` calls the function with 465. `//` and `%` are from 5d: 465 minutes are 7 times 60, and 45 are left. The text comes back, and lands in `shift`. Nothing has been printed yet.
* `print("The meeting:", to_hours(95))` puts the call directly into a `print`. The function runs first, and its answer is what `print` gets.
* `is_well_known(port)` gives back True or False, so it can stand behind an `if`. For 22, the function ends at `return True`. For 8080, it goes on to `return False`.
* `show` only prints. So its line appears, but `result` is `None`.

## More examples

Read these if parameters or `return` are still a bit foggy. If not, go on.

**1. The order matters.** The first value goes to the first parameter, whatever your variables are called:

```python
def minutes_for(megabytes, speed):
    return megabytes / speed / 60

print(minutes_for(6000, 50))
print(minutes_for(50, 6000))
```

```text
2.0
0.0001388888888888889
```

The second call is the wrong way round. Python can't know that, so there's no error, only a strange number. When a result looks odd, compare the call with the `def` line.

**2. Printed instead of returned.** This function should add a note to a name:

```python
def tag(name):
    print(name + " (guest)")

label = tag("Lea")
print("Badge:", label)
```

```text
Lea (guest)
Badge: None
```

You see the right text, so it looks as if it worked. But the program itself got nothing: `label` is `None`. With `return`, the text goes to the program, and it lands where you want it:

```python
def tag(name):
    return name + " (guest)"

label = tag("Lea")
print("Badge:", label)
```

```text
Badge: Lea (guest)
```

**3. `return` too early.** Is there a very big file in the list? Look at where the `return` lines stand:

```python
def has_big_file(sizes):
    for size in sizes:
        if size > 1000:
            return True
        else:
            return False

print(has_big_file([5, 4000, 12]))
```

```text
False
```

In the first round, 5 isn't big, so the function says `False` and is over. It never sees the 4000. You may only say "no" when you've seen all of them, so that's *after* the loop:

```python
def has_big_file(sizes):
    for size in sizes:
        if size > 1000:
            return True
    return False

print(has_big_file([5, 4000, 12]))
```

```text
True
```

**4. One function uses the answer of another.** Names of computers come from many people, in many forms:

```python
def clean(name):
    return name.strip().lower()

def same_computer(a, b):
    return clean(a) == clean(b)

print(same_computer(" PC-Sales ", "pc-sales"))
print(same_computer("PC-Sales", "PC-Store"))
```

```text
True
False
```

`same_computer` doesn't need an `if`. The comparison is `True` or `False` already.

**5. Now you.** What's printed, and what does `answer` contain at the end?

```python
def add_two(n):
    n = n + 2
    return n

n = 5
answer = add_two(n)
print(n, answer)
```

<details><summary>Answer</summary>

```text
5 7
```

The `n` in the function is a variable of its own. It gets the *value* 5, and becomes 7. The `n` outside doesn't notice. The 7 only comes out because of `return`.

</details>

## Predict
Open [`quiz.txt`](quiz.txt). The questions q1 to q3 show short programs. Work out in your head what they print, and write it down. Only then type one of them into a file of your own, and run it. A wrong guess is useful: it shows you what to look at again.

## Guided practice
Open [`guided.py`](guided.py). There are three functions to finish, and one to call. Fill one gap, save, and run it:

```
py guided.py
```

It says `[ok]` or `[not yet]` for each step, with a hint. At the end it says `All done.` It isn't graded.

## Your turn
Open [`exercise.py`](exercise.py). The help desk needs three functions: one makes a mail address, one says how urgent a ticket is, and one calculates an average. Each one gives its answer back. The type hints tell you what kind of answer. The lines at the bottom do the printing.

```
py exercise.py
```

Check it from the main course folder: `py check.py 5m`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `None` appears, or an answer is `None` | the function prints instead of returning, or it has a way through without a `return` | write `return`, and check each `if` |
| `TypeError: left_over() missing 1 required positional argument: 'size'` | the call gives too few values | one value for each parameter |
| `NameError: name 'rest' is not defined` | you use a name of the function outside it | use the value that comes back |
| the average is far too small | the `return` is in the loop, so it ends in the first round | move it to the left, under the loop |
| `ZeroDivisionError: division by zero` | an empty list has no average | deal with it first, in an `if` with its own `return` |

If you've been at this for more than 140 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now the rest of [`quiz.txt`](quiz.txt), without looking back. Save, then check from the main course folder: `py check.py 5m`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What's the difference between <code>print</code> and <code>return</code>?

<details><summary>One good answer</summary>print shows something on the screen, for a person. return gives a value back to the place where the function was called, and the program can go on working with it. A function that only prints gives back None.</details>

## Stop point
✅ Good place to stop, or carry on with [5n: Dictionaries](../5n_dictionaries/README.md).

## Optional challenge
Write a function `fahrenheit(celsius)`. The formula is `celsius * 9 / 5 + 32`. Then print a small table for 0, 10, 20 and 30 with a loop. (Not graded.)

---
← [5l: Functions](../5l_functions/README.md) · Next: **[5n: Dictionaries →](../5n_dictionaries/README.md)**
