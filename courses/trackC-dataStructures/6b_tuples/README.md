# C6b: Tuples

[README](../../../README.md) › [Courses](../../README.md) › [trackC](../README.md) › **C6b: tuples**

**Time:** 35–55 min · **Before you start:** [C6a: the dynamic array](../6a_dynamic_array/README.md), and [5n: dictionaries](../../course5-pythonFromZero/5n_dictionaries/README.md)

**Ready?** Can you count how often each word is in a list, with a dictionary? If not, reread [5n](../../course5-pythonFromZero/5n_dictionaries/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From C6a: why does a list double its capacity, and not add one place?
   <details><summary>Answer</summary>Then copying gets rarer and rarer, and append is O(1) on average.</details>
2. From C1b: asking whether a name is in a list, or in a set: what's the difference?
   <details><summary>Answer</summary>A list is read one by one, O(n). A set answers in about one step.</details>
3. From 3f: the same data goes through the same hash twice. What do you know about the two results?
   <details><summary>Answer</summary>They're the same. And a tiny change in the data gives a completely different hash.</details>

## Why it matters
In logs, many things only make sense in pairs: an address *and* a port, a user *and* a day. With a tuple, such a pair can be the key of a dictionary, and you can count it.

## You will be able to
- pack and unpack tuples
- use a pair of values as a key
- find the neighbours of a cell on a grid

## New words
- **[hash](../../course0-computerFoundations/GLOSSARY.md#hash)**: a number calculated from data. The same data always gives the same one.

## The idea

**1. A tuple is a few values that travel together.** This is [5o](../../course5-pythonFromZero/5o_tuples_sets/README.md) again, with a few more tricks. The comma makes the tuple, the parentheses only make it easier to read:

```python
server = ("web-01", 443)      # packing
name, port = server           # unpacking: name is "web-01", port is 443
```

In words: unpacking hands out the values from left to right. The number of names has to fit. A function that returns two things, `return lowest, highest`, really returns one tuple.
Swapping needs no third variable: `a, b = b, a`. Python first reads the whole right side, then hands it out.
A star collects the rest: with `first, *others = ("x", "y", "z")`, `first` is `"x"`, and `others` gets everything else, as a list.

**2. A tuple can't be changed.** You can read `server[0]`, but writing to it is an error. `+` makes a *new*, longer tuple and leaves the old ones alone. Two small traps:

* A tuple with one value needs the comma: `("x",)`. Without it, the parentheses are only parentheses, as in `(2 + 3) * 4`.
* If you're not sure what something is, ask: `type(("x",))`.

You'll try these in the exercise. That's what the interactive Python is for: type `py`, then try things out, and leave with `exit()`.

**3. That's why it can be a key.** A dictionary doesn't search through its keys. It calculates a [hash](../../course0-computerFoundations/GLOSSARY.md#hash) from the key, and the hash says where to look:

```mermaid
flowchart LR
    K["the key<br>(3, 'A')"] --> H["hash:<br>a number"] --> S["place 5<br>of the table"] --> V["the value<br>'ada'"]
```

In words: from the key to its value it's about one step, no matter how many keys there are. (The place 5 is only an example.) This is 3f again: the same data always gives the same hash. It's a simpler and faster one than SHA-256, because nobody has to be kept out here.
Now imagine that a key could *change* after it went in. Its hash would be another one, and Python would look in the wrong place. So Python allows only keys that can't change: numbers, texts, tuples. A list as a key is an error. The same is true for the values in a set.

**4. Cells on a grid** are the classic use, and you'll need them for Snake. A cell is a pair `(x, y)`. On screens, `y` grows **downwards**:

![A grid with 5 columns and 4 rows. The cell (3, 1) has four neighbours, and the corner (0, 3) has two](grid.svg)

In words: one step to the right is `x + 1`, one step up is `y - 1`. A cell is on the grid when `0 <= x < width` and `0 <= y < height`. In Python you can write such a double comparison just like that.

**5. The smallest and the biggest in one go.** Remember the best one so far, and go through the values once. What do you start with? Not 0: then a list like `[4, 9]` would seem to have the smallest value 0. Start with the first value.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** pack, unpack, and use tuples as keys.

```powershell
cd courses\trackC-dataStructures\6b_tuples
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
web-01 listens on 443
coffee tea
mon to wed
seat 3A: ada
seat 9F: free
{(3, 'A'): 2, (7, 'C'): 1}
```

Behind that is one more line that starts with `TypeError`: a list tried to be a key. (`unhashable` means "I can't calculate a hash from that". The exact words depend on your Python version.)
`tickets.get(seat, 0)` gives the number for this seat, or 0 when it isn't there yet. That's the usual way to count.

## More examples

Four uses of tuples that you'll meet in real programs. Optional.

**1. Unpacking in a `for`.** When a list holds tuples, you can give the parts names directly in the loop:

```python
open_ports = [("web-01", 443), ("mail", 25), ("web-01", 80)]
for host, port in open_ports:
    print(port, "on", host)
```

```text
443 on web-01
25 on mail
80 on web-01
```

Without unpacking, you'd write `entry[0]` and `entry[1]`, and nobody could read that a week later.

**2. The numbers don't fit.** Three values, but two names:

```python
try:
    host, port = ("web-01", 443, "open")
except ValueError:
    print("that didn't fit")
host, *details = ("web-01", 443, "open")
print(details)
```

```text
that didn't fit
[443, 'open']
```

Python doesn't quietly drop a value, it stops. If you don't know how many there will be, the star takes the rest.

**3. Comparing versions.** Which version is newer, 3.9 or 3.10? Compare them as text, and as tuples:

```python
print("3.10" > "3.9")
print((3, 10) > (3, 9))
```

```text
False
True
```

As text, Python compares sign by sign: 3, then the dot, then `1` against `9`, and 1 is smaller. A tuple is compared value by value: 3 and 3 are the same, then 10 is more than 9. A program that compares versions as text tells you that you're up to date when you aren't. With updates that close security holes, that's bad.

**4. Now you.** A server counts wrong passwords in this dictionary. What does it print?

```python
wrong = {("ada", "192.0.2.7"): 3, ("ada", "198.51.100.4"): 1}
wrong[("ada", "192.0.2.7")] += 1
print(len(wrong))
print(wrong[("ada", "192.0.2.7")])
print(("192.0.2.7", "ada") in wrong)
```

<details><summary>Answer</summary>

<code>2</code>, <code>4</code> and <code>False</code>. The key is the *pair* of user and address, so the same user from two addresses is counted twice. In the last line, the two parts are swapped. The order belongs to the tuple, so that's a different key.

</details>

## Your turn

[`tuples.py`](tuples.py) has two parts. First six questions: try each one in the interactive Python, and write down what comes out. When they're done, delete the line `FILLMEIN = None`. Then three functions to write: `min_max`, `count_visits` and `neighbors`. The text below each `def` says what comes in and what goes out.

The file doesn't print anything by itself. To try a function, add a line like `print(neighbors((2, 2), 5, 5))` at the end, and run `py tuples.py`.

Then go back with `cd ..\..\..`, and check: `py check.py C6b`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `unhashable type: 'list'` | a list can't be a key, and can't go into a set | make a tuple: `(x, y)` |
| `too many values to unpack` | more values than names | count both sides |
| `name 'FILLMEIN' is not defined` | you deleted the line at the top, but a question still uses it | answer that question too |
| the smallest number is always 0 | you started with 0 | start with the first value |
| a neighbour is off the grid | `<=` instead of `<` | with width 5, the last x is 4 |

If you've been at this for more than 110 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py C6b`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why can a tuple be a key in a dictionary, and a list can't?

<details><summary>One good answer</summary>A dictionary finds a key by its hash, which is calculated from the content. A tuple never changes, so its hash always fits. A list could change, and then nobody would find it any more.</details>

## Stop point
✅ Good place to stop, or carry on with [C6c: The linked list](../6c_singly_linked/README.md).

## Optional challenge
Try `hash((1, 2))` and `hash((2, 1))` in the interactive Python. Then `hash(([1], 2))`: it's a tuple, but does it work? (Not graded.)

---
← [C6a: The dynamic array](../6a_dynamic_array/README.md) · Next: **[C6c: The linked list →](../6c_singly_linked/README.md)**
