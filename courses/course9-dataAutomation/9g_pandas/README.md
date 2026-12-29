# 9g: Pandas

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9g: pandas**

**Time:** 75–120 min in two sittings · **Before you start:** [9f: spot the fraud with Benford's law](../9f_benford/README.md)

**Ready?** Can you group rows and make an average per group, with a dictionary? If not, reread part 1 of [9b](../9b_grades/README.md) first.

> **First: is pandas there?** It isn't part of Python; it's a [package](../../course0-computerFoundations/GLOSSARY.md#package) that was installed on your setup day. Test it with `py -c "import pandas; print(pandas.__version__)"`. If you see `ModuleNotFoundError`, run this in the main course folder: `py -m pip install -r requirements.txt`. It also installs what 9h and 9i need.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9b: how do you sort pairs of a name and a number, biggest number first, and equal ones by name?
   <details><summary>Answer</summary><code>sorted(pairs, key=lambda pair: (-pair[1], pair[0]))</code>: a tuple as the key.</details>
2. From 9f: a program flags somebody's numbers as unusual. What has it proven?
   <details><summary>Answer</summary>Nothing yet. It says where a person should look.</details>
3. From 5q: what does <code>import statistics</code> do?
   <details><summary>Answer</summary>It makes the functions of that module available, as <code>statistics.mean</code> and so on.</details>

## Why it matters
You've built grouping, counting and sorting yourself, so you know what happens inside. For bigger tables, people use a library that has all of it ready. pandas is the one you'll meet in almost every job where somebody works with data in Python.

## You will be able to
- load a table with pandas, and calculate with whole columns
- pick, sort and group rows without a loop
- get the result back into normal lists and dictionaries

## New words
- **[DataFrame](../../course0-computerFoundations/GLOSSARY.md#dataframe)**: a table in pandas, with names for the columns.
- **[groupby](../../course0-computerFoundations/GLOSSARY.md#groupby)**: splitting a table into groups, calculating something for each, and putting the results together.

## The idea

Parts 1 and 2 are for the first sitting, and parts 3 and 4 for the second one.

**1. A table with named columns.** `pd.read_csv(path)` gives you a [DataFrame](../../course0-computerFoundations/GLOSSARY.md#dataframe). It guesses the types: a column with only numbers in it becomes numbers, so you need no `int(...)`. (Look at it anyway: a badge number like `0412` becomes 412.) In a type hint, such a table is a `pd.DataFrame`.

`df["price"]` is a whole column. You calculate with all of it at once, and pandas does it for every row:

```python
df["per_kg"] = df["price"] / df["weight"]     # a new column
```

This works like a formula that you fill down in Excel. And a column knows things about itself: `.max()`, `.mean()`, `.round(2)`.

**2. Picking and sorting rows.** `df["price"] > 1800` gives a True or False for each row. Put that into the brackets, and only the rows with True are left:

```python
df[df["price"] > 1800]
df.sort_values(["price", "model"], ascending=[False, True]).head(3)
```

The second line is 9b's ranking: by price, biggest first, and equal prices by model, from A to Z. `ascending` has one True or False for each column. `.head(3)` keeps the first three rows.

A new table comes out, and `df` itself stays as it was. So give the result a name if you need it again.

☕ Good place for a break.

**3. Groups.** This is 9b's part 1 in one line. [groupby](../../course0-computerFoundations/GLOSSARY.md#groupby) splits, calculates, and puts together:

![A table with four bikes is split into two groups, city and road. The mean price of each group is calculated: 800 and 1600. The results make a new table with two rows](groupby.svg)

In words: the rows with the same `kind` go into one group, each group gives one mean, and the answers become a new, small table. Instead of `.mean()` you can take `.sum()`, `.count()` or `.first()` (the first row of each group; sort before, and it's the best one).

Two shortcuts: `df["kind"].value_counts()` counts how often each value is there, like a `Counter`. `.idxmax()` gives the *name* of the group with the biggest value, and not the value.

**4. Back to normal Python.** After a groupby, the group names aren't a normal column any more. They're the labels at the left edge, the *index*. `.reset_index()` makes a normal column out of them again. From there:

| You have | You want | Write |
|---|---|---|
| a column | a list | `list(df["model"])` |
| two columns | a list of pairs | `list(zip(df["kind"], df["price"]))` |
| labels and values | a dictionary | `.to_dict()` |

`zip` walks through two lists together, and makes a pair out of each step.

## Demo

**Where:** this lesson's folder. **Goal:** ask a price list ([`bikes.csv`](bikes.csv)) a few questions. Run `py demo.py`. (The first start of pandas can take some seconds.) **You should see:**

```text
          model      kind  year  weight  price
0         Fjord      city  2024    14.2    740
1          Gale      road  2025     8.1   1890
2    Harbor One      city  2025    13.8    690
3         Ridge  mountain  2024    12.9   1450
4  Harbor Cargo     cargo  2025    28.5   2990
5         Swift      road  2024     8.4   1650
6        Summit  mountain  2025    12.4   1890

--- 1. columns
highest price: 2990  mean weight: 14.04
        model  per_kg
0       Fjord   52.11
1        Gale  233.33
2  Harbor One   50.00

--- 2. rows
          model  price
1          Gale   1890
4  Harbor Cargo   2990
6        Summit   1890
['Harbor Cargo', 'Gale', 'Summit']

--- 3. groups
{'city': 2, 'road': 2, 'mountain': 2, 'cargo': 1}
kind
cargo       2990.0
city         715.0
mountain    1670.0
road        1770.0
Name: price, dtype: float64
cheapest kind: city  dearest kind: cargo

--- 4. back to normal Python
       kind   price
0     cargo  2990.0
1      city   715.0
2  mountain  1670.0
3      road  1770.0
[('cargo', 2990.0), ('city', 715.0), ('mountain', 1670.0), ('road', 1770.0)]
{2024: 'Swift', 2025: 'Gale'}
```

Read the program next to its output, one block at a time. The numbers on the left (0, 1, 2 ...) are the row labels; pandas adds them.

## More examples

Optional. The first two use the bikes from the demo, so run them in this lesson's folder.

**1. First pick, then calculate.** What does a bike from 2025 cost on average, and how many are there?

```python
import pandas as pd

df = pd.read_csv("bikes.csv")
new = df[df["year"] == 2025]
print(len(new), "bikes, on average", new["price"].mean())
print("all bikes:", len(df))
```

```text
4 bikes, on average 1865.0
all bikes: 7
```

The table that comes out is a normal DataFrame, so you can go on asking it. A name like `new` makes it easy to read. And `len` counts the rows.

**2. Sorted, but not stored.** Why is the first bike still `Fjord`?

```python
import pandas as pd

df = pd.read_csv("bikes.csv")
df.sort_values("weight")
print(list(df["model"].head(2)))
df = df.sort_values("weight")
print(list(df["model"].head(2)))
```

```text
['Fjord', 'Gale']
['Gale', 'Swift']
```

`sort_values` gives back a *new* table. In the first try, nobody kept it. It's 5c again: a result that isn't stored is gone.

**3. The zero that disappeared.** Here's a small CSV with badge numbers. (The program writes it first.)

```python
import pandas as pd

with open("badges.csv", "w", encoding="utf-8") as f:
    f.write("badge,name\n0078,mia\n0113,tom\n")
df = pd.read_csv("badges.csv")
print(df)
print(len(df[df["badge"] == "0078"]), len(df[df["badge"] == 78]))
```

```text
   badge name
0     78  mia
1    113  tom
0 1
```

pandas saw only digits, so it made numbers out of them. Now the text `"0078"` isn't found any more. Look at the table after reading it, always. The `csv` module from 9a keeps everything as text, and the zeros with it.

**4. Three questions for the same groups.** Made-up tickets, with the minutes that each one took:

```python
import pandas as pd

with open("tickets.csv", "w", encoding="utf-8") as f:
    f.write("topic,minutes\nprinter,10\npassword,5\nprinter,20\npassword,5\npassword,5\nwifi,90\n")
minutes = pd.read_csv("tickets.csv").groupby("topic")["minutes"]
print(minutes.count().to_dict())
print(minutes.sum().to_dict())
print(minutes.mean().to_dict())
```

```text
{'password': 3, 'printer': 2, 'wifi': 1}
{'password': 15, 'printer': 30, 'wifi': 90}
{'password': 5.0, 'printer': 15.0, 'wifi': 90.0}
```

Passwords come most often. But the one Wi-Fi ticket cost more time than all the others together. So "what's our biggest problem?" has two answers, and you should say which question you asked.

**5. Now you.** What do the two last lines print, in words?

```python
import pandas as pd

df = pd.read_csv("bikes.csv")
lightest = df.groupby("kind")["weight"].min()
print(lightest.max())
print(lightest.idxmax())
```

<details><summary>Answer</summary>

```text
28.5
cargo
```

`lightest` has one weight for each kind: its lightest bike. Of those, 28.5 kg is the biggest one. `max` gives the weight, and `idxmax` says which kind it belongs to.

</details>

## Guided practice

[`guided.py`](guided.py) asks four questions about the same bikes, two for each sitting. If you want to see what a line gives you, print it.

## Your turn

In [`pandas_intro.py`](pandas_intro.py), without loops over rows:

* **First sitting, part 2 of the file:** `load_critters`, `type_counts` and `fastest`. [`critters.csv`](critters.csv) has the monsters of a made-up game.
* **Second sitting:** `strongest_type`, `best_per_generation`, and part 1 of the file: `rank_students`, which is 9b's whole exercise again. How many lines do you need this time?

For `best_per_generation`: sort first, so that the best one of each generation is on top, and then take the first of each group.

Run `py pandas_intro.py`, compare with the output at the top of the file, and check: `py check.py 9g`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'pandas'` | the package isn't installed for this Python | `py -m pip install -r requirements.txt` in the main course folder |
| `KeyError: 'Price'` | there's no column with this name | `print(df.columns)`, and compare the capitals |
| `KeyError: 'student'` after a groupby | the names are the index now | `.reset_index()` |
| a sorted table, but the output is still unsorted | sorting makes a new table | `df = df.sort_values(...)` |
| `KeyError: ('hp', 'attack')` | two columns need a list | two pairs of brackets: `df[["hp", "attack"]]` |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py 9g`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

When would you still write a loop with dictionaries, and when would you take pandas?

<details><summary>One good answer</summary>For a small job, or if it has to run on a computer without extra packages, the plain way is fine, and you see every step. For big tables and many questions, pandas is shorter and faster. If the lines don't look like a table, like in a log, take them apart yourself first.</details>

## Stop point
✅ Good place to stop, or carry on with [9h: charts](../9h_charts/README.md).

## Optional challenge
Load 7g's `logins.csv` with pandas. Which three lines of code show the accounts with the most failed logins, and which show the addresses? (Not graded.)

---
← [9f: spot the fraud with Benford's law](../9f_benford/README.md) · Next: **[9h: charts →](../9h_charts/README.md)**
