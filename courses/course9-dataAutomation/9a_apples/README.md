# 9a: Reading a CSV, and some statistics

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9a: reading a CSV, and some statistics**

**Time:** 45–75 min in two sittings · **Before you start:** all of [course5](../../course5-pythonFromZero/README.md) and [course8](../../course8-linux/README.md)

**Ready?** Can you write a loop that adds up the numbers of a list, and open a file with `open()`? If not, reread [5j](../../course5-pythonFromZero/5j_for_loops/README.md) and [5r](../../course5-pythonFromZero/5r_files/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5n: you have <code>row = {"day": "Monday", "tickets": "4"}</code>. How do you get the 4?
   <details><summary>Answer</summary><code>row["tickets"]</code>. It gives the text "4", not the number.</details>
2. From 5f: what does <code>"4" + "6"</code> give, and how do you get 10?
   <details><summary>Answer</summary>The text "46". Use <code>int("4") + int("6")</code>.</details>
3. From 8c: what does <code>sort | uniq -c</code> do with the lines of a log?
   <details><summary>Answer</summary>It puts equal lines together, and counts how often each one is there.</details>

## Why it matters
Inventories, login lists, scan results, bank statements: almost every program can export a table as CSV. Once Python can read it, a job that takes an afternoon in a spreadsheet takes a second, and takes a second again next month.

## You will be able to
- read a CSV file into a list of dictionaries
- describe a list of numbers with mean, median and standard deviation, and know when the mean misleads
- read a list comprehension

## New words
- **[mean](../../course0-computerFoundations/GLOSSARY.md#mean)**: the average: everything added up, divided by how many there are.
- **[median](../../course0-computerFoundations/GLOSSARY.md#median)**: the value in the middle, when all of them are sorted.
- **[standard deviation](../../course0-computerFoundations/GLOSSARY.md#standard-deviation)**: how far the values usually are from the mean.
- **[list comprehension](../../course0-computerFoundations/GLOSSARY.md#list-comprehension)**: a loop that builds a list, written in one line.

## The idea

The word **[CSV](../../course0-computerFoundations/GLOSSARY.md#csv)** has been in the Glossary since the start: a table in plain text, one row per line, with commas between the columns. 7g's `logins.csv` was one.

**1. A row becomes a dictionary.** Python's own module `csv` cuts the lines apart for you. `csv.DictReader` reads the first line as the names of the columns, and gives you each row as a dictionary (5n):

![A CSV file on the left. Its first line has the names of the columns. The row Monday,4,95 becomes a dictionary with the keys day, tickets and minutes, and all three values are text](rows.svg)

In words: the names from the first line become the keys, and the row's own words become the values. Every value is **text**, also the numbers. That's 5f again: `int(...)` or `float(...)` first, then calculate.

```python
with open(HERE / "demo.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
```

Two things in there are new, and you can copy them every time:
* `newline=""` leaves the ends of the lines to the `csv` module, which knows how to handle them.
* `HERE = Path(__file__).parent` is the folder that the program itself is in, and `HERE / "demo.csv"` is a file in it. So the program finds its file wherever you start it from. (You know the other way from 1c: a name alone means the *current* folder.)

**2. One number for a whole list.** The module `statistics` has the usual ones:

| | What it is | For 4, 6, 5, 7, 48 |
|---|---|---|
| `statistics.mean(x)` | everything added up, divided by how many | 14 |
| `statistics.median(x)` | sort them, and take the one in the middle | 6 |
| `statistics.stdev(x)` | how far from the mean the values usually are | 19.0 |

![A number line. Four dots are between 4 and 7, and one is at 48. The median is at 6, among the four dots. The mean is at 14, where there is no dot at all](mean-median.svg)

In words: one strange day pulls the mean up to 14, and there was no day like that. The median stays with the normal days. A large standard deviation is a warning: the values are far apart, so look at them before you trust the mean. With an even number of values, the median is halfway between the two in the middle.

Security work uses this all the time: "what's normal here?" comes before "what's strange?" (3j).

☕ Good place for a break.

**3. A loop in one line.** You've written this kind of loop many times:

```python
tickets = []
for row in rows:
    tickets.append(int(row["tickets"]))
```

There's a short way to write it, a [list comprehension](../../course0-computerFoundations/GLOSSARY.md#list-comprehension):

```python
tickets = [int(row["tickets"]) for row in rows]
```

Read it from the middle: *for each row in rows*, take `int(row["tickets"])`, and put them all into a list. An `if` at the end picks: `[row["day"] for row in rows if int(row["tickets"]) > 5]` has only the busy days.

You never have to write it that way. But you'll meet it in every Python program from now on, so you should be able to read it. Without the `[ ]`, inside a function like `sum(...)`, it works the same.

## Demo

**Where:** this lesson's folder. **Goal:** see the three parts at work. Open [`demo.csv`](demo.csv) and [`demo.py`](demo.py) side by side, and run `py demo.py`. **You should see:**

```text
rows: 5
first row: {'day': 'Monday', 'tickets': '4', 'minutes': '95'}
adding text: 46
tickets: [4, 6, 5, 7, 48]
mean: 14
median: 6
standard deviation: 19.0
one line: [4, 6, 5, 7, 48]
busy days: ['Tuesday', 'Thursday', 'Friday']
```

Look at `adding text: 46`. Nothing is broken there: both values are text. Then change Friday's 48 in `demo.csv` to 8, save, and run it again. Which number moves a lot, and which one doesn't? To start over, change it back.

## Guided practice

Open [`guided.py`](guided.py). There are three small functions to fill in, about printers. Run `py guided.py` after each one: a line says `ok` when it's right, and `todo` or `not yet` when it isn't. Use a normal loop or a list comprehension, whichever you like.

## Your turn

This time there's a finished program to read. Reading other people's code is half of the job.

1. Open [`apples.csv`](apples.csv): fifteen years of an apple farm, with the rain in millimetres and the harvest in kilograms.
2. Read [`stats.py`](stats.py) line by line, with this table next to it. Say out loud what each line does.
3. Run it: `py stats.py`. Then change something and run it again: another column, or the smallest harvest. Undo your changes afterwards with `Ctrl+Z`, because the grader compares the output.

| In `stats.py` | What it means |
|---|---|
| `return [{"year": int(r["year"]), ...} for r in csv.DictReader(f)]` | part 3: a list with one new dictionary per row, and with real numbers in it |
| `max(rows, key=lambda r: r["yield_kg"])` | the *row* with the biggest harvest. `key=` says what to compare. The next lesson explains `lambda` |
| `zip(rain, crop)` | walks through two lists at the same time, in pairs |
| `x ** 2`, `x ** 0.5` | x times x, and the square root of x |
| `:.1f`, `:.3f` in an f-string | show 1 or 3 digits after the point |
| `correlation(...)` | one number for "do they go up together?": near +1 yes, near 0 no connection, near -1 one goes up when the other goes down. You don't need the formula |

A correlation of 0.99 says that rain and harvest go together. It doesn't say *why*. Two things can go up together because of a third one.

4. Then do the quiz below. The lesson passes when `stats.py` prints what it did at the start, and the answers are right: `py check.py 9a`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `FileNotFoundError: ... 'demo.csv'` | the program looks in the wrong folder | use `HERE / "demo.csv"`, and not the name alone |
| `KeyError: 'Tickets'` | there's no column with exactly this name | look at the first line of the file: capitals and spaces count |
| `TypeError: can't convert type 'str' to numerator/denominator` | `statistics` got text | `int(...)` or `float(...)` first |
| Excel shows everything in one column | Excel in some languages expects `;` between the columns | open it with **Data → From Text/CSV**, and don't save it over the original |
| `output differs from the reference` | `stats.py` or `apples.csv` has changed | undo it, or in GitHub Desktop right-click the file → **Discard changes** |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py 9a`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Your manager says: "On average, we have 14 tickets a day, so we need two people." The numbers were 4, 6, 5, 7 and 48. What do you answer?

<details><summary>One good answer</summary>The average is right, but there's no day like that. On a normal day there are about 6 tickets, and once there was an outage with 48. Those are two different problems: one needs a normal shift, and the other one a plan for outages.</details>

## Stop point
✅ Good place to stop, or carry on with [9b: average and rank](../9b_grades/README.md).

## Optional challenge
Export something of your own as CSV, for example from a spreadsheet, and print the mean and the median of one column. (Not graded.)

---
← [course9](../README.md) · Next: **[9b: average and rank →](../9b_grades/README.md)**
