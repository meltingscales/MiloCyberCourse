# C1b: Counting steps

[README](../../../README.md) › [Courses](../../README.md) › [trackC](../README.md) › **C1b: counting steps**

**Time:** 45–75 min · **Before you start:** [C1a: your own kind of object](../1a_classes/README.md)

**Ready?** Can you say what `self` is in `team.add(ada)`? If not, look at part 3 of [C1a](../1a_classes/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From C1a: <code>x = Box()</code> and <code>y = x</code>. How many boxes are there?
   <details><summary>Answer</summary>One, with two names. Only calling the class makes a new object.</details>
2. From 3g: why are password hashes made slow on purpose?
   <details><summary>Answer</summary>You don't notice a tenth of a second, but somebody who wants to make a billion guesses does.</details>

## Why it matters
A program that works with 100 log lines can hang for hours with 10 million. You can see that coming before it happens, if you count steps.

## You will be able to
- say how the work grows when the data grows
- search a sorted list by halving
- find a double without comparing everything with everything

## New words
- **[Big-O](../../course0-computerFoundations/GLOSSARY.md#big-o)**: a short way to write how the number of steps grows, like O(n).
- **[binary search](../../course0-computerFoundations/GLOSSARY.md#binary-search)**: looking in the middle of something sorted, and throwing away the half where it can't be.

## The idea

**1. Count steps, not seconds.** Seconds depend on the PC, and on what else it's doing. The number of steps doesn't. A *step* here is one look at one value of the data. The interesting question is: **what happens to the steps when there's twice as much data?** We write `n` for how many things there are.

**2. [Big-O](../../course0-computerFoundations/GLOSSARY.md#big-o) names the kind of growth.** Four of them are enough for this whole track:

| Written | Means | n = 1,000 | n = 2,000 | Example |
|---|---|---|---|---|
| **O(1)** | always the same | 1 | 1 | read the first name |
| **O(log n)** | one more when n doubles | about 10 | about 11 | halving a sorted list |
| **O(n)** | doubles when n doubles | 1,000 | 2,000 | read every name once |
| **O(n²)** | four times as many when n doubles | 1,000,000 | 4,000,000 | compare each with each |

![Four curves. O of n squared goes up steeply, O of n is a straight line, O of log n is nearly flat, O of 1 is flat](growth.svg)

In words: with 10 things, all four are fast. The more there is, the further they drift apart. That's why programmers ask about Big-O before they ask about a faster PC.
Say "O of n". You often see it typed as `O(n^2)`.
Big-O leaves out details on purpose: going through a list twice is 2 · n steps, but it still *doubles* when n doubles, so it's O(n). And n · n / 2 is still O(n²).

A quick way to estimate: a job is O(n²), and 1,000 lines take 1 second. Then 2,000 lines are 2 times as many, and take 2 · 2 = 4 seconds. For 10,000 lines it's 10 · 10 = 100 seconds.

**3. Halving, if it's sorted.** This is how you use a phone book: open it in the middle, see that you're too far, and forget the whole back half. It's called [binary search](../../course0-computerFoundations/GLOSSARY.md#binary-search). You need two variables, `low` and `high`: the first and the last index where the name can still be.

![Looking for kim in 11 names. The middle is gus, so the left half goes. Then leo, so the right part goes. Then ida, then kim](halving.svg)

In words: the middle is `(low + high) // 2` (`//` divides and leaves out the rest). Then there are three cases:

* It's the name you want: done.
* The name in the middle comes *before* yours: everything up to the middle is ruled out, and the middle too. So `low = middle + 1`.
* It comes *after* yours: `high = middle - 1`.

Go on while `low <= high`. When `low` is bigger than `high`, there's no place left, so the name isn't there. Texts can be compared with `<`: `"ida" < "leo"` is `True`, as in a dictionary (as long as all letters are small).
It only works because the list is sorted. Otherwise the name could be in the half that you threw away.

**4. A loop in a loop is often O(n²).** "Is there a double?" sounds like comparing each name with each other one. But you can also remember what you've seen. In a **set**, `name in seen` takes about one step, no matter how big the set is. (Why? That's C6b.) In a list, `name in seen` reads one value after the other: a loop you don't see.
So one loop and a set are O(n). The price is some memory for the set.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see four kinds of growth next to each other.

```powershell
cd courses\trackC-dataStructures\1b_counting_steps
py demo.py
```

Read [`demo.py`](demo.py). Each function counts its own steps. Then run it. **You should see:**

```text
     n  first_one    halving  one_by_one  handshakes
    10          1          3          10          45
   100          1          6         100        4950
  1000          1          9        1000      499500
  2000          1         10        2000     1999000
```

Look at the last two rows: n doubles. What does each column do? (The `:10` in the last lines of the program only makes columns: it prints the value 10 characters wide.) Add 4000 to the list at the bottom, and predict the row first.

## Your turn

Finish the three functions in [`steps.py`](steps.py). They get a `CountingList`, which behaves like a list that you can only read, and counts how often you do it. The task is to give the right answer **and** to need few steps.

Before you write `position_sorted`, do it on paper: 7 names, a finger on `low` and one on `high`. Then try a name that isn't there.

Run `py steps.py` to see your steps for 1,000, 2,000 and 4,000 names. Which Big-O is each column?

Then go back with `cd ..\..\..`, and check: `py check.py C1b`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the program never ends | `low` or `high` doesn't change | `low = middle + 1`, not `low = middle` |
| the last name, or the only one, isn't found | the loop stops one round too early | `while low <= high` |
| `list indices must be integers or slices, not float` | `/` gives a number with a point | divide with `//` |
| "the answer is right, but it read ... names" | your function looks at values again and again | is there a loop in a loop, or an `in` on a list? |
| `object has no attribute 'index'` | a `CountingList` can do less than a list, on purpose | use `names[i]`, `len(names)` and `for` |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py C1b`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why is a search by halving so fast, even with a million names?

<details><summary>One good answer</summary>Each look throws away half of what's left. A million halved 20 times is about 1, so about 20 looks are enough. With two million names it's only one more.</details>

## Stop point
✅ Good place to stop, or carry on with [C6a: The dynamic array](../6a_dynamic_array/README.md).

## Optional challenge
Play "guess my number" from 1 to 100 with somebody. How many guesses do you need at most, when you always guess the middle? (Not graded.)

---
← [C1a: Your own kind of object](../1a_classes/README.md) · Next: **[C6a: The dynamic array →](../6a_dynamic_array/README.md)**
