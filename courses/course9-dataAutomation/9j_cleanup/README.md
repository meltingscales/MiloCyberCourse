# 9j: Cleaning up messy data

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9j: cleaning up messy data**

**Time:** 60–95 min · **Before you start:** [9i: real Excel files](../9i_excel/README.md)

**Ready?** Can you catch a `ValueError` with `try` and `except`? If not, reread [5p](../../course5-pythonFromZero/5p_exceptions/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9i: Python wrote <code>=SUM(B2:B8)</code> into a cell. When does the number appear?
   <details><summary>Answer</summary>When a spreadsheet program opens the file and calculates it. Python only writes the text.</details>
2. From 9d: how do you make sure that each account name is in the list only once?
   <details><summary>Answer</summary>Collect them in a set, and sort it at the end.</details>
3. From 5p: why should <code>except</code> name the error, like <code>except ValueError</code>?
   <details><summary>Answer</summary>So that it only catches the problem you expected. A real mistake in your code still shows itself.</details>

## Why it matters
Real data is typed by people, copied between programs, and exported from old ones. Before you can count or compare anything, you clean it. Many people who work with data say that this takes most of their time. It's also a security topic: two lists of accounts can only be compared if "Mia" and " MIA" are the same.

## You will be able to
- clean a text, a date, a number and a country, each with its own small function
- use `None` for "we don't know", and never guess
- remove rows that are there twice, and write the result as a CSV

## New words
- **[normalize](../../course0-computerFoundations/GLOSSARY.md#normalize)**: to bring different ways of writing the same thing into one form.
- **[ISO 8601](../../course0-computerFoundations/GLOSSARY.md#iso-8601)**: the international way to write dates: 2026-04-16. Year first, so text sorts correctly.

## The idea

**1. One small function per column.** A name needs different care than an age. So write one *cleaner* for each column. It gets the text as it was typed, and gives back a clean value:

![Four typed values, each with an arrow to its cleaning function and from there to a clean value. The impossible number 9999 becomes None](cleaners.svg)

In words: `laptop   07` with too many spaces becomes `Laptop 07`, and the date gets one fixed form. The 9999 can't be true, and comes out as `None`.

Small functions are easy to try. Start Python with `py` in this folder, `from cleanup import clean_name`, and call it with the worst thing you can think of. (After a change in the file, leave with `exit()` and start again.)

**2. Never guess.** What do you do with the age "200"? Maybe it was 20, maybe 100. You don't know, so the answer is `None`: *missing*. An empty place is honest. A guessed value looks exactly like a real one afterwards, and nobody can tell them apart any more. If you know databases: it's what SQL calls NULL.

**3. Useful tools for text.**

| | What it does |
|---|---|
| `text.split()` | cuts at spaces, and throws away the extra ones |
| `" ".join(words)` | puts them together again, with one space each |
| `word.capitalize()` | first letter big, the rest small |
| `text.strip().lower()` | no spaces at the ends, all small |
| `email.partition("@")` | three pieces: before the first `@`, the `@`, everything after it |
| `COUNTRIES.get(key)` | the value, or `None` if the key isn't there |

For the country, first make "U.S.A.", "usa" and "U.S.A" the same: small letters only. That's called to [normalize](../../course0-computerFoundations/GLOSSARY.md#normalize). Then a dictionary knows the answer.

**4. Dates: try one form after the other.** `strptime` stops with a `ValueError` if the format doesn't fit. Here, that's not an accident but an answer: "not this one". So you catch it, and try the next:

```python
for fmt in ("%Y-%m-%d", "%d.%m.%Y"):
    try:
        return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
    except ValueError:
        continue
return None
```

The result is always written the same way, year first: [ISO 8601](../../course0-computerFoundations/GLOSSARY.md#iso-8601). In this form, sorting the *text* also sorts the time.

One thing no program can know: is `04/05/2026` in April or in May? In the USA the month comes first, and in most other countries the day. The task says which one it is here. In real life, ask the person who gave you the file.

**5. Twice, and out.** You decide *after* the cleaning if a row is there twice, because before that, ` Kai@Example.com` and `kai@example.com` look different. A set remembers which ones you've seen. And count what you left out: "180 in, 153 out" belongs in every report.

Writing a CSV is `csv.DictWriter`, the mirror image of `DictReader`: first `writeheader()`, then `writerows(...)`. A `None` becomes an empty place.

## Demo

**Where:** this lesson's folder. **Goal:** watch four messy rows go through three cleaners. Run `py demo.py`. **You should see:**

```text
   split: ['laptop', '07']
-> {'device': 'Laptop 07', 'bought': '2025-03-04', 'ram': 16}
   split: ['LAPTOP', '07']
-> {'device': 'Laptop 07', 'bought': '2025-03-04', 'ram': None}
   seen before: left out
   split: ['printer', '2']
-> {'device': 'Printer 2', 'bought': '2025-03-04', 'ram': None}
   split: ['Laptop', '9']
-> {'device': 'Laptop 9', 'bought': None, 'ram': None}
4 rows in, 3 rows out
device,bought,ram
Laptop 07,2025-03-04,16
Printer 2,2025-03-04,
Laptop 9,,
```

`16 GB` became `None`, although you and I can read it. Is that a mistake? It depends: you can teach the function this form, or leave it. But it didn't guess.

## More examples

These are optional, and they use other columns than the exercise. Try to think of a nasty value before you read on.

**1. A cleaner for serial numbers.** The right form is 6 letters and digits, all in capitals:

```python
def clean_serial(text: str) -> str | None:
    serial = "".join(c for c in text if c.isalnum()).upper()
    if len(serial) != 6:
        return None
    return serial

for text in ["ab-12-9x", " AB129X ", "ab 129", ""]:
    print(repr(text), clean_serial(text))
```

```text
'ab-12-9x' AB129X
' AB129X ' AB129X
'ab 129' None
'' None
```

First it throws away what doesn't matter, and then it checks what's left. The third one has only 5 signs. Is a letter missing, and which one? You don't know, so it's `None`. (`repr` shows a text with its quotes, so that you can see the spaces.)

**2. The order of the formats decides.** A list has dates with the day first, and some with the month first:

```python
from datetime import datetime

def read_date(text: str) -> str | None:
    for fmt in ("%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None

for text in ["07/03/2026", "03/25/2026", "25/03/2026"]:
    print(text, read_date(text))
```

```text
07/03/2026 2026-03-07
03/25/2026 2026-03-25
25/03/2026 2026-03-25
```

The second one can only be March 25, because there's no month 25. But the first one could be both. The program took the first format that fits, and it doesn't tell you that it was a guess. If a file really mixes the two forms, a program can't repair it. Ask where the file comes from.

**3. Clean first, then look for doubles.**

```python
rooms = ["Room 4", "room 4", " ROOM 4", "Room 5"]
print(len(set(rooms)))
print(len(set(room.strip().lower() for room in rooms)))
```

```text
4
2
```

Before the cleaning, a set sees four different texts. Afterwards, there are two rooms.

**4. Say what you left out.** It costs three lines, and saves you a lot of questions:

```python
from collections import Counter

rows = ["12", "", "abc", "15", "", "990"]
reasons = Counter()
good = []
for text in rows:
    if text == "":
        reasons["empty"] += 1
    elif not text.isdigit():
        reasons["not a number"] += 1
    elif int(text) > 100:
        reasons["too big"] += 1
    else:
        good.append(int(text))
print(f"{len(rows)} in, {len(good)} out")
print(dict(reasons))
```

```text
6 in, 2 out
{'empty': 2, 'not a number': 1, 'too big': 1}
```

Somebody will ask "where's the rest?". Now you can answer. And if "too big" is suddenly at 500 next month, something has changed at the source.

**5. Now you.** What are the three pieces, in both cases?

```python
print("floor 2: lamp".partition(": "))
print("floor 2 lamp".partition(": "))
```

<details><summary>Answer</summary>

```text
('floor 2', ': ', 'lamp')
('floor 2 lamp', '', '')
```

If the sign isn't there, the whole text is the first piece, and the other two are empty. There's no error, so look at the middle piece: if it's empty, the text doesn't have the form that you expected.

</details>

## Guided practice

[`guided.py`](guided.py) has a phone number, a time, and a list with repeats. Run `py guided.py`.

## Your turn

[`signups_messy.csv`](signups_messy.csv) has 180 entries from a sign-up form. (Made up, like all names in this course.) Open it and scroll. How many ways to write a date do you find?

Then fill in [`cleanup.py`](cleanup.py): five cleaners, and `clean_rows`, which uses them all. Do one after the other, and try each one before the next.

For the age: "37.0" is a whole number, and "37.5" isn't. `int("37.0")` stops with an error, so go through `float(...)` first, and compare it with its `int(...)`.

Run `py cleanup.py`, compare with the output at the top of the file, and check: `py check.py 9j`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ValueError: time data ... does not match format`, and the program stops | the `try` doesn't cover this line | `strptime` belongs between `try` and `except` |
| `AttributeError: 'NoneType' object has no attribute ...` | a cleaner gave you `None`, and you went on with it | check for `None` first |
| two rows of the same person | you compared the text as it was typed | clean first, then look into the set |
| `ValueError: invalid literal for int()` for "37.0" | `int(...)` can't read a text with a point | first `float(...)`, then `int(...)` |
| an empty name gives `""` | nothing isn't the same as an empty text | `return None` if nothing is left |

If you've been at this for more than 190 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py 9j`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why is `None` better than 0 for an age that you can't read?

<details><summary>One good answer</summary>0 is a real age. In the average it would count as a baby, and pull it down, and nobody would notice. None says that we don't know, and you can count how many are missing.</details>

## Stop point
✅ Good place to stop, or carry on with [9k: your own data](../9k_my_data/README.md).

## Optional challenge
Print a list of all rows where something was missing, with the original text next to it, so that a person can look at them. (Not graded.)

---
← [9i: real Excel files](../9i_excel/README.md) · Next: **[9k: your own data →](../9k_my_data/README.md)**
