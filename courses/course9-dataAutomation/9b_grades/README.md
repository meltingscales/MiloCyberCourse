# 9b: Average and rank

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9b: average and rank**

**Time:** 40–70 min · **Before you start:** [9a: reading a CSV, and some statistics](../9a_apples/README.md)

**Ready?** Can you read `[row["day"] for row in rows]` aloud? If not, reread part 3 of [9a](../9a_apples/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9a: which one is pulled away by a single very large value, the mean or the median?
   <details><summary>Answer</summary>The mean. The median is the value in the middle, so one strange value hardly moves it.</details>
2. From 5n: what happens when you ask a dictionary for a key that it doesn't have?
   <details><summary>Answer</summary>Python stops with a <code>KeyError</code>. Check with <code>in</code> first.</details>
3. From 7g: why isn't the account with the most failed logins always the one under attack?
   <details><summary>Answer</summary>It can be a program with an old password. The number alone doesn't tell: look at the address and the rhythm too.</details>

## Why it matters
"Count per account, biggest first" is the first question about almost every log. In 7g, the spreadsheet did it. In this lesson you build it yourself, and you'll use the same two steps in every lesson that follows.

## You will be able to
- put rows into groups with a dictionary
- sort by any part of a value, in any direction
- decide what happens when two values are equal

## New words
- **[sort key](../../course0-computerFoundations/GLOSSARY.md#sort-key)**: the value that <code>sorted()</code> compares, instead of the thing itself.
- **[lambda](../../course0-computerFoundations/GLOSSARY.md#lambda)**: a tiny function without a name, written in the place where it's needed.

## The idea

**1. Groups are a dictionary of lists.** The table has one row per printer, and you want one number per department. So first you put together what belongs together: for each row, look which group it's in, and add it to that group's list.

```python
groups = {}
for row in rows:
    name = row["department"]
    if name not in groups:
        groups[name] = []
    groups[name].append(int(row["pages"]))
```

The `if` is for the first row of each department: there's no list yet, and `groups[name]` would stop with a `KeyError` (5n). Afterwards, `sum(pages)` or `sum(pages) / len(pages)` makes one number out of each list. `{name: sum(pages) for name, pages in groups.items()}` does that for all of them: it's 9a's comprehension, but the `{ }` and the colon make it build a dictionary. The average is over what's *there*: somebody with two grades is divided by 2, and not by 3.

**2. sorted() needs to know by what.** `totals.items()` gives pairs like `("office", 430)`. Without help, `sorted()` compares the first part of each pair, so you get them by name. You can hand it a function that says what to look at, the [sort key](../../course0-computerFoundations/GLOSSARY.md#sort-key):

```python
def by_pages(pair: tuple[str, int]) -> int:
    return pair[1]

sorted(pairs, key=by_pages)
```

There are no parentheses behind `by_pages`: you hand over the function itself, and `sorted()` calls it for every pair. The type hint `tuple[str, int]` describes such a pair: first a text, then a whole number.

**3. A function without a name.** `by_pages` is used once, so it doesn't need a name. A [lambda](../../course0-computerFoundations/GLOSSARY.md#lambda) is the same function, in one line:

```python
sorted(pairs, key=lambda pair: pair[1])
```

Before the colon is what goes in, and behind it what comes out, without `return`.

**4. Biggest first, and what about a tie?** A minus sign turns the order around: the biggest number becomes the smallest. And when the key is a tuple (5o), Python compares the first part, and looks at the second part only if the first ones are equal:

![Three pairs with their keys. The pair office 430 has the key minus 430, office, and comes first. Shop and warehouse both have minus 95, so their names decide: shop, then warehouse](sort-key.svg)

In words: the key of `("shop", 95)` is `(-95, "shop")`. The numbers decide first. Shop and warehouse have the same number, so the alphabet decides between them.

Always decide what happens in a tie. Otherwise two reports about the same data look different, and somebody starts looking for a reason.

## Demo

**Where:** this lesson's folder. **Goal:** follow the table from rows to groups to a ranking. Run `py demo.py`. **You should see:**

```text
groups: {'workshop': [40, 55], 'office': [310, 120], 'shop': [95], 'warehouse': [95]}
totals: {'workshop': 95, 'office': 430, 'shop': 95, 'warehouse': 95}
pairs: [('workshop', 95), ('office', 430), ('shop', 95), ('warehouse', 95)]
sorted: [('office', 430), ('shop', 95), ('warehouse', 95), ('workshop', 95)]
by pages: [('workshop', 95), ('shop', 95), ('warehouse', 95), ('office', 430)]
the same: [('workshop', 95), ('shop', 95), ('warehouse', 95), ('office', 430)]
1. office 430
2. shop 95
3. warehouse 95
4. workshop 95
```

Compare the lines `sorted` and `by pages`. Then, in the last part, take the minus sign away and run it again. What happens to the order? (`enumerate(ranking, start=1)` gives you each pair with a number next to it: 1, 2, 3.)

## More examples

A few more groups and rankings, if you'd like to see them with other data. Otherwise, go straight on.

**1. A group can hold names.** Which computers still have the old version? The groups are lists again, but with text in them:

```python
computers = [("pc-1", "v3"), ("pc-2", "v2"), ("pc-3", "v3"), ("pc-4", "v1")]
groups = {}
for name, version in computers:
    if version not in groups:
        groups[version] = []
    groups[version].append(name)

for version in sorted(groups):
    print(version, groups[version])
```

```text
v1 ['pc-4']
v2 ['pc-2']
v3 ['pc-1', 'pc-3']
```

If you only count, you know that two computers are behind. With lists, you know which ones to visit.

**2. Numbers that are text.** They were read from a CSV, and nobody converted them:

```python
sizes = ["250", "1000", "40"]
print(sorted(sizes))
print(sorted(sizes, key=lambda size: int(size)))
```

```text
['1000', '250', '40']
['40', '250', '1000']
```

Text is compared sign by sign, so "1000" comes before "250" (5g). The key makes a number for the *comparison* only. The list still has the texts in it.

**3. Sort rows by a column.** Each row is a dictionary, as in 9a. So the key looks into it:

```python
tickets = [
    {"id": 71, "floor": 2, "minutes": 15},
    {"id": 72, "floor": 1, "minutes": 40},
    {"id": 73, "floor": 2, "minutes": 90},
]
for t in sorted(tickets, key=lambda t: (t["floor"], -t["minutes"])):
    print(t["floor"], t["id"], t["minutes"])
```

```text
1 72 40
2 73 90
2 71 15
```

First by floor, from small to large. On the same floor, the longest one comes first, because of the minus. That's a good list for somebody who walks through the building.

**4. The key can calculate.** Which department has the most open tickets? The groups are lists, so the size of each list decides:

```python
open_tickets = {"sales": [71, 80], "shop": [72], "office": [73, 74, 79]}
for name, tickets in sorted(open_tickets.items(), key=lambda pair: -len(pair[1])):
    print(name, len(tickets))
```

```text
office 3
sales 2
shop 1
```

`pair[1]` is a whole list here, and `len` makes a number of it. Anything that gives a value to compare can be a key.

**5. Now you.** In which order do the three come?

```python
points = [("tom", 5), ("mia", 8), ("lea", 5)]
print(sorted(points, key=lambda pair: (pair[1], pair[0])))
```

<details><summary>Answer</summary>

```text
[('lea', 5), ('tom', 5), ('mia', 8)]
```

There's no minus sign, so the smallest number comes first. Tom and Lea both have 5, so the second part of the key decides, and that's the name: Lea before Tom.

</details>

## Guided practice

In [`guided.py`](guided.py) you group and sort the repairs of the workshop. Three functions, and `py guided.py` tells you which ones are `ok`.

## Your turn

[`grades.csv`](grades.csv) has the grades of five students. Fill in the three functions in [`grades.py`](grades.py), one after the other:

1. `load_grades` reads the file, like 9a. Four columns, and the grade becomes a `float`.
2. `average_by_student`: groups, then one average per group, rounded with `round(x, 2)`.
3. `rank_students`: highest average first, and equal averages from A to Z.

The type hints tell you what goes in and what comes out. `list[dict]` is a list of dictionaries: nothing more is said about their values, because they're of different kinds (texts, and a number). `list[tuple[str, float]]` is a list of pairs. Run `py grades.py` as often as you like, and compare with the output at the top of the file. Then check: `py check.py 9b`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `KeyError: 'Alice'` | you add to a list that isn't there yet | `if name not in groups:` and an empty list first |
| `TypeError: unsupported operand type(s) for +: 'int' and 'str'` | the grades are still text | `float(...)` when you read them |
| every student has one grade | the empty list is made again in every round | the `groups[name] = []` belongs under the `if` |
| `TypeError: bad operand type for unary -: 'str'` | the minus sign stands in front of the name | `pair[1]` is the number, `pair[0]` the name |
| the order is right, but ties aren't | the key has only the number | a tuple: first the number, then the name |

If you've been at this for more than 140 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py 9b`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What does `key=lambda pair: (-pair[1], pair[0])` say, in plain words?

<details><summary>One good answer</summary>Sort by the second part, the biggest first. If two are the same, sort those by the first part, from A to Z.</details>

## Stop point
✅ Good place to stop, or carry on with [9c: who's attacking my server?](../9c_access_log/README.md).

## Optional challenge
Which assignment was the hardest one? Group the same rows by `assignment`, and sort the averages, lowest first. (Not graded.)

---
← [9a: reading a CSV, and some statistics](../9a_apples/README.md) · Next: **[9c: who's attacking my server? →](../9c_access_log/README.md)**
