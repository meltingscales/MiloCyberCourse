# 5o: Tuples and sets

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5o: tuples and sets**

**Time:** 40–60 min · **Before you start:** [5n: Dictionaries](../5n_dictionaries/README.md)

**Ready?** Can you count things with a dictionary? If not, reread [5n](../5n_dictionaries/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5n: what does <code>stock.get("pens", 0)</code> give?
   <details><summary>Answer</summary>The value for the key pens, or 0 if there's no such key.</details>
2. From 5j: what does <code>"a b c".split()</code> give?
   <details><summary>Answer</summary>A list with the three texts a, b and c.</details>
3. From 2h: the last rule of a firewall is often "block everything else". What's the idea?
   <details><summary>Answer</summary>What isn't allowed on purpose, is forbidden: default deny.</details>

## Why it matters
"How many *different* addresses visited us?" "Which of them are on our blocklist?" You could answer that with lists and loops. With a set, each of them is one short line. And sometimes a function has two answers: that's what tuples are for.

## You will be able to
- keep values together in a tuple, and take them apart
- give back two values from a function
- remove duplicates with a set, and compare two sets

## New words
- **[tuple](../../course0-computerFoundations/GLOSSARY.md#tuple)**: a few values that belong together, in a fixed order. It can't be changed.
- **[set](../../course0-computerFoundations/GLOSSARY.md#set)**: a collection in which everything is there only once, without an order.

## The idea
**1. A tuple keeps things together.** You write it with round brackets:

```python
desk = ("floor 3", 12)
floor, number = desk       # unpack it: two names, two values
print(desk[0])             # floor 3. This works too, as with a list
```

`floor, number = desk` is called **unpacking**. There have to be as many names on the left as values on the right.

You can't change a tuple: `desk[1] = 13` stops with a `TypeError`. That's on purpose. Use a list for many things of the same kind, which may grow. Use a tuple for a few things that make *one* thing together, like a place and a number.

**2. Two answers from one function.** Write them with a comma. They come back as a tuple, and you unpack it:

```python
def split_name(full: str) -> tuple[str, str]:
    first, last = full.split()
    return first, last

first, last = split_name("Ada Example")
```

The type hint lists what's in the tuple, in its order: `tuple[str, str]` is two texts, and `desk` is a `tuple[str, int]`. Hints can also stand in each other: `list[tuple[str, int]]` is a list of tuples like `desk`.

A `for` line can unpack too: `for name, port in services:`.

A few functions come in handy with lists of numbers: `min(...)` gives the smallest, `max(...)` the largest, and `sum(...)` adds them up. `round(3.14159, 1)` rounds to one digit after the point: 3.1.

**3. A set has everything only once.**

```python
colors = {"red", "blue"}
colors.add("red")                    # already there: nothing happens
colors.add("green")
print(len(colors))                   # 3
print("blue" in colors)              # True
print(len(set(["a", "b", "a"])))     # 2: a list becomes a set, and the double is gone
```

A set has no order, so there's no first one, and `colors[0]` doesn't work. It may even print in another order each time. An empty set is `set()`, because `{}` is already the empty dictionary. The type hint for a set of texts is `set[str]`.

A set is made for the question "is it in there?". It finds the answer at once, even with a million entries. A list has to look through them one by one.

**4. Compare two sets.** Say `staff` is `{"ada", "ben", "kim"}`, and `here` is `{"ben", "kim", "zoe"}`:

![Three pairs of circles that overlap. staff and here with & marks the overlap, with ben and kim. With - it marks only ada. With | it marks everybody](sets.svg)

In words: `staff & here` is what's in both. `staff - here` is what's in the first, but not in the second. `staff | here` is everything together. The answer is a set again. `sorted(...)` makes a list in alphabetical order from it, which you can print.

## Demo
Read [`demo.py`](demo.py), and then run it with `py demo.py`:

```text
web-01 listens on port 443
between 7 and 45 minutes
6 logins, 3 people
True
logged in on holiday: ['ben']
logged in, not on holiday: ['ada', 'kim']
everybody: ['ada', 'ben', 'kim', 'zoe']
```

Line by line:

* `name, port = server` unpacks the tuple into two variables.
* `shortest_and_longest` gives back two values with a comma between them. They land in `low` and `high`.
* `set(logins)` turns six logins into three people.
* Then two sets are compared. Ben logged in *and* is on holiday. That's worth a phone call: is it really Ben?
* `sorted(...)` is there so that the output is the same each time.

## More examples

These are optional. For the ones with sets, two overlapping circles on paper help.

**1. A list of tuples.** Each device has a name and a year. The `for` line unpacks them:

```python
devices = [("router", 2016), ("camera", 2024), ("switch", 2019)]
for name, year in devices:
    if year < 2020:
        print(f"{name} is from {year}: any updates left?")
```

```text
router is from 2016: any updates left?
switch is from 2019: any updates left?
```

Without the unpacking, you'd have to write `device[0]` and `device[1]`. It does the same, but nobody can read what it means.

**2. Too few names.** There are three values in the tuple, and only two names:

```python
name, year = ("printer", 2018, "floor 1")
```

Python stops with a `ValueError`. It says that there are too many values to unpack. Give the third value a name as well: `name, year, place = ...`.

**3. The direction of `-`.** The company allows some programs. Others are really on the computer:

```python
allowed = {"browser", "mail", "office"}
found = {"browser", "mail", "miner"}
print("on the computer, not allowed:", found - allowed)
print("allowed, not on the computer:", allowed - found)
```

```text
on the computer, not allowed: {'miner'}
allowed, not on the computer: {'office'}
```

Same two sets, two very different answers. The first one is for security: what is this `miner` doing here? The second one only says that somebody could still install something. Read `found - allowed` as "found, *without* the allowed ones".

**4. Is anything there twice?** Every computer in a network needs an address of its own:

```python
addresses = ["192.0.2.10", "192.0.2.11", "192.0.2.12", "192.0.2.11"]
if len(set(addresses)) < len(addresses):
    print("One address is used twice!")
```

```text
One address is used twice!
```

The set drops the double, so it's shorter than the list. That tells you *that* there's one. To find out *which*, you'd count them with a dictionary (5n).

**5. Now you.** What does each line print?

```python
print(len(set("banana")))
print(sorted(set("banana")))
```

<details><summary>Answer</summary>

```text
3
['a', 'b', 'n']
```

`set` goes over a text letter by letter. There's a b, an a and an n, and each of them is kept once. `sorted` turns that into a list with a fixed order.

</details>

## Predict
Open [`quiz.txt`](quiz.txt). The questions q1 to q4 show short programs. Work out in your head what they print, and write it down. Only then type one of them into a file of your own, and run it. A wrong guess is useful: it shows you what to look at again.

## Guided practice
Open [`guided.py`](guided.py). There are four short functions: two with tuples, two with sets. Fill one gap, save, and run it:

```
py guided.py
```

It says `[ok]` or `[not yet]` for each step, with a hint. At the end it says `All done.` It isn't graded.

## Your turn
Open [`exercise.py`](exercise.py). You have a list of visitors' addresses. How many different ones are there, and which are on the blocklist? The third function sorts services into open and closed ones, and gives back both lists.

```
py exercise.py
```

Check it from the main course folder: `py check.py 5o`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `ValueError: not enough values to unpack (expected 2, got 1)` | there are more names on the left than values on the right | count both sides |
| `TypeError: 'tuple' object does not support item assignment` | you tried to change a tuple | make a new one, or use a list |
| `TypeError: 'set' object is not subscriptable` | a set has no places like `[0]` | `sorted(...)` makes a list from it |
| the order changes from run to run | sets have no order | `sorted(...)` before you print |
| `AttributeError: 'dict' object has no attribute 'add'` | `{}` is an empty dictionary | start with `set()` |

If you've been at this for more than 120 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now the rest of [`quiz.txt`](quiz.txt), without looking back. Save, then check from the main course folder: `py check.py 5o`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You have the list of today's visitors, and a list of blocked addresses. How do you find out which blocked ones were here?

<details><summary>One good answer</summary>Turn both into sets, and take what's in both, with &. Each address is in the result only once, even if it came a hundred times. sorted makes a list from it that I can print.</details>

## Stop point
✅ Good place to stop, or carry on with [5p: Errors and exceptions](../5p_exceptions/README.md).

## Optional challenge
Write down the apps on your phone and on your computer as two sets. Which are on both? Which only on the phone? (Not graded.)

---
← [5n: Dictionaries](../5n_dictionaries/README.md) · Next: **[5p: Errors and exceptions →](../5p_exceptions/README.md)**
