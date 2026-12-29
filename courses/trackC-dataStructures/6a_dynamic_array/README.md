# C6a: The dynamic array

[README](../../../README.md) › [Courses](../../README.md) › [trackC](../README.md) › **C6a: the dynamic array**

**Time:** 60–100 min · **Before you start:** [C1a](../1a_classes/README.md) and [C1b](../1b_counting_steps/README.md)

**Ready?** What happens to an O(n²) job when the data doubles? If you're not sure, look at the table in [C1b](../1b_counting_steps/README.md).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From C1b: how many steps does O(1) need when the data doubles?
   <details><summary>Answer</summary>The same as before. It doesn't depend on the data.</details>
2. From C1a: which method runs by itself when you make an object?
   <details><summary>Answer</summary><code>__init__</code>. It fills in the form.</details>
3. From 1d: what's the difference between <code>cp</code> and <code>mv</code>?
   <details><summary>Answer</summary><code>cp</code> copies, so the old file stays. <code>mv</code> moves or renames it.</details>

## Why it matters
You've used Python's lists since course5. Here you build one, and find out why `append` is fast and `insert` at the front isn't. When programs in C get this wrong, they write past the end of the block, and that's one of the oldest security holes there is.

## You will be able to
- explain how a list can grow, although memory can't
- say why doubling is the trick
- make square brackets work for your own class

## New words
- **[dynamic array](../../course0-computerFoundations/GLOSSARY.md#dynamic-array)**: a list that moves into a bigger block when it's full. Python's `list` is one.
- **[amortized](../../course0-computerFoundations/GLOSSARY.md#amortized)**: on average over many calls: rare expensive ones are shared out over the cheap ones.

## The idea

**1. Memory comes in blocks of a fixed length.** A program asks for a block with 4 places, and gets exactly 4. Behind it, something else begins, so the block can't get longer. A [dynamic array](../../course0-computerFoundations/GLOSSARY.md#dynamic-array) keeps two numbers:

* the **capacity**: how many places the block has,
* the **size**: how many of them are used. That's what `len()` tells you.

As long as the size is smaller than the capacity, `append` only writes into the next free place. That's at index `size`.

**2. When it's full, it moves into a bigger block:**

![A full block with 4 places. A new one with 8 places gets copies of the four values, and the new value goes to index 4](grow.svg)

In words: make a new block, copy every value to the same index, and use the new block from now on. It's like moving to a bigger shelf: every folder has to be carried.
Carrying is the expensive part, so *how much* bigger should the new shelf be? The demo counts the copies:

| values | one place more each time | ten places more | twice as big |
|---|---|---|---|
| 1,000 | 499,500 | 49,600 | 1,023 |
| 2,000 | 1,999,000 | 199,200 | 2,047 |

In words: the first two columns get four times as big when n doubles, so they're O(n²), also with ten places more. With doubling, the copies only double: about one copy for each value. A single `append` can still be expensive, but the longer the list is, the rarer that happens. On average each `append` is O(1). The word for that is [amortized](../../course0-computerFoundations/GLOSSARY.md#amortized).

**3. Index and size.** Four small rules:

* Valid indexes go from 0 to size - 1. The places behind the size are empty, although the block has them. So check against the **size**, not the capacity.
* A negative index counts from the end: `a[-1]` is the last one. Add the size to it: with 6 values, `-1` is 6 - 1 = 5. If it's still negative after that, it's out of range.
* `insert(1, x)` first makes room: every value from index 1 on moves one place to the right. Start at the **end**. If you start in front, you write over a value before you've moved it.
* `pop()` takes the last one: nothing moves.

**4. Square brackets for your own class.** `a[2]` runs `a.__getitem__(2)`, and `a[2] = 5` runs `a.__setitem__(2, 5)`. You write these two methods, Python does the rest. If the index is wrong, tell the caller with `raise IndexError("index out of range")`: `raise` starts an exception yourself, and stops the method there.

**5. Reading the file.** It has a few things that you may not have seen:

| You see | It means |
|---|---|
| `value: object` | a type hint (5m) for *any* kind of value: a number, a text, whatever somebody wants to store |
| `-> Iterator[object]` | values come out, but one at a time |
| `Callable[[int], int]`, in the demo | a function that takes a whole number, and gives a whole number back |
| `@property` above `capacity` | you read it without parentheses: `a.capacity`. It looks like a value, but a method calculates it |
| `raise NotImplementedError("FILLMEIN")` | "nobody has written this yet". Delete the line when you've written it |
| `__iter__` and `yield` | they make `for x in a` and `list(a)` work. They're finished. C6c explains them |

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** use your own square brackets, and count copies.

```powershell
cd courses\trackC-dataStructures\6a_dynamic_array
py demo.py
```

[`demo.py`](demo.py) has a class `Week` with square brackets and a property, and a function that counts the copies for three ways to grow. Read it, then run it. **You should see:**

```text
tuesday: 6  total: 14

 things   one more   ten more   twice
     10         45          1      15
    100       4950        460     127
   1000     499500      49600    1023
   2000    1999000     199200    2047
```

With only 10 things, "ten more" wins. That's typical: Big-O tells you who wins in the end, not who wins with a handful.

## More examples

More about size, capacity and indexes. If the demo was enough, skip this.

**1. Six values, step by step.** The array starts with capacity 1, and doubles when it's full:

| append | size after it | capacity after it | values copied |
|---|---|---|---|
| 1st | 1 | 1 | 0 |
| 2nd | 2 | 2 | 1 |
| 3rd | 3 | 4 | 2 |
| 4th | 4 | 4 | 0 |
| 5th | 5 | 8 | 4 |
| 6th | 6 | 8 | 0 |

Seven copies for six values. The next expensive one is the 9th, and then the 17th.

**2. Making room from the wrong side.** There's a free place at the end, and we want to have one at index 0. What if we start in front?

```python
places = ["a", "b", "c", None]
for i in range(1, 4):
    places[i] = places[i - 1]
    print(places)
```

```text
['a', 'a', 'c', None]
['a', 'a', 'a', None]
['a', 'a', 'a', 'a']
```

Already in the first round, the `b` is overwritten, and then the `a` is handed on to the end. It's like people in a full row of seats: the one next to the free seat has to move first.

**3. A million log lines.** How many values are copied until all of them are in? With doubling, it's 1,048,575: about one for each line. With "ten places more each time", it's about 50,000,000,000. At 100 million copies per second, that's a hundredth of a second, or more than 8 minutes. The programs differ in one line.

**4. Now you.** This class has square brackets, but stores nothing at all. What does it print?

```python
class Countdown:
    def __getitem__(self, index: int) -> int:
        return 10 - index

c = Countdown()
print(c[3])
print(c[-1])
```

<details><summary>Answer</summary>

<code>7</code> and <code>11</code>. Python only hands over what's in the brackets, also a -1. That -1 means "the last one" is a rule of Python's lists, and not of the brackets. If your own class should have this rule, you have to write it.

</details>

## Your turn

Finish the class `DynamicArray` in [`dynamic_array.py`](dynamic_array.py). `FixedArray` is given: a block that can't grow. Store the values only there, not in a Python list.

A good order: `__len__`, `_resize`, `append`, then `__getitem__` and `__setitem__` (both need the same check, so write one helper method for it), then `pop` and `insert`. Run `py dynamic_array.py` in between: when `append` works, you see how the capacity grows.

Draw a block with 4 places for `insert`, and move the values with your finger.

Then go back with `cd ..\..\..`, and check: `py check.py C6a`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `IndexError: 1`, in the class `FixedArray` | you wrote behind the end of the block | check if it's full *before* you write |
| "Everything is copied too often" | the capacity grows by a fixed number | double it |
| the values after `insert` are all the same | you moved them starting in front | `range(size, index, -1)` counts down |
| `a[5]` gives `None` instead of an error | you compared the index with the capacity | compare it with `self._size` |
| `'FixedArray' object has no attribute 'append'` | a fixed block can't do that. That's the point | write to an index: `block[i] = value` |

If you've been at this for more than 200 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py C6a`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

One `append` in a thousand copies everything. Why do we still say that `append` is fast?

<details><summary>One good answer</summary>Because it happens more and more rarely. With doubling, all the copies together are only about as many as there are values. Shared out, that's about one copy for each append.</details>

## Stop point
✅ Good place to stop, or carry on with [C6b: Tuples](../6b_tuples/README.md).

## Optional challenge
A real list also gives memory back. When should the array shrink: when it's half empty, or only at a quarter? Think of somebody who does `append`, `pop`, `append`, `pop` right at the border. (Not graded.)

---
← [C1b: Counting steps](../1b_counting_steps/README.md) · Next: **[C6b: Tuples →](../6b_tuples/README.md)**
