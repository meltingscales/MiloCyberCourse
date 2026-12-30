# 9p: Patterns and times

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9p: patterns and times**

**Time:** 45–70 min · **Before you start:** [9b: average and rank](../9b_grades/README.md)

**Ready?** Can you read a value out of a dictionary with `row["day"]`? If not, reread [9a](../9a_apples/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9b: what is the job of `key=` in `sorted()`?
   <details><summary>Answer</summary>It's a function that says what to compare: a number, a name, or a tuple with both. The list itself is unchanged; the key is only for the comparison.</details>
2. From 9a: everything that comes out of a text file is of one type. Which one, and why does it matter?
   <details><summary>Answer</summary>Text (<code>str</code>). So <code>"4" + "6"</code> is <code>"46"</code>, not 10: you <code>int(...)</code> or <code>float(...)</code> a piece before you calculate with it.</details>
3. From 5n: you have `m = {"gate": "north"}`. How do you read the gate, and what happens if you ask for a key that isn't there?
   <details><summary>Answer</summary><code>m["gate"]</code> gives <code>"north"</code>. A key that isn't there stops the program with a <code>KeyError</code>; check with <code>in</code> first, or make sure the key is always set.</details>

## Why it matters
`split()` is fine when every piece is one word with a space between. But a time has a space inside it (`09 Mar 2026 08:04`), and a name can too. So real logs — a door reader, a weather station, a web server — are read with a **pattern** instead. And a time written as text can't be sorted or compared sensibly until you turn it into a real moment. These are the two mechanical skills behind almost every log lesson. You meet them here on friendly data, so that in [9c](../9c_access_log/README.md) you can spend your attention on *finding the attackers*, not on the tools.

## You will be able to
- take a line apart with a pattern that you're given, and skip the lines that don't fit
- turn the text of a time into a real moment, and write a moment back as text
- group events by hour (or day) by formatting the time to a coarser string

## New words
- **[regular expression](../../course0-computerFoundations/GLOSSARY.md#regular-expression)**: a pattern that describes what a piece of text looks like. Also called a regex.
- **[datetime](../../course0-computerFoundations/GLOSSARY.md#datetime)**: Python's type for a moment — a date and a time that you can sort, compare and calculate with.

## The idea

Two skills, and both come back in 9c. You are given the pattern and the time format every time, so there is nothing to memorise: the job is to *use* them.

**1. A pattern takes the line apart.** A [regular expression](../../course0-computerFoundations/GLOSSARY.md#regular-expression) ("regex") describes the shape of a whole line, and gives a name to each piece you want. You don't write one in this course — you're handed a finished one, exactly as in 9c:

![A door-log line. Under each piece stands its name, like time, direction, member and gate, and the part of the pattern that catches it](door-line.svg)

In words: `\d` stands for a digit, `\w` for a letter, digit or `_`, `\S` for any character that isn't a space, and `+` means "one or more of them". `(?P<member>\S+)` catches a run of non-spaces and calls it `member`. Using the pattern takes three steps:

```python
m = DOOR_PATTERN.match(line)
if m is None:
    ...              # the line doesn't look like that: skip it
m["member"]          # the piece named member, as text
```

The `None` is the part you must not forget. Real logs have broken lines — a tap that was only half-written, or a maintenance note. `match` gives `None` for those. Read a piece out of it with `m[...]` and the program stops with a `TypeError`, so check `if m is None` first and skip the line. Reading a named piece with `m["member"]` is 5n again: it works like a key in a dictionary.

**2. A time is more than text.** `"09 Mar 2026"` can't be compared sensibly as text: letter by letter, "Apr" would come before "Jan". So turn it into a [datetime](../../course0-computerFoundations/GLOSSARY.md#datetime):

```python
when = datetime.strptime("09 Mar 2026 08:04", "%d %b %Y %H:%M")
when.strftime("%H:00")      # "08:00"
```

Each `%`-sign stands for one piece of the time:

| Sign | Stands for | Sign | Stands for |
|---|---|---|---|
| `%Y` | year, 2026 | `%H` | hour, 00 to 23 |
| `%m` | month as a number, 03 | `%M` | minute |
| `%b` | month as a word, Mar | `%S` | second |
| `%d` | day | | |

`str`**`p`**`time` **p**arses: from text to a time. `str`**`f`**`time` **f**ormats: from a time to text. The format string is the same picture of the time in both directions, so the two signs that are easy to mix up are `%b` (a month written as a word, like `Mar`) and `%m` (a month written as a number, like `03`).

**3. Formatting to a coarser string groups by it.** This is the quiet trick that does most of the work. When you format a time and *leave out* the small parts, every moment in the same bucket becomes the **same** text:

```mermaid
flowchart LR
    A["09:58"] --> C["strftime('%H:00')"]
    B["09:59"] --> C
    C --> D["'09:00'"]
```

In words: `08:04` and `08:51` both become `"08:00"`, because the string has no minutes in it. Count how often each text comes up and you have the events per hour — with no clever maths, just the same string appearing again. Counting itself is 9b again: a dictionary, and `if hour not in counts` the first time you see one.

```python
counts = {}
for entry in entries:
    hour = entry["time"].strftime("%H:00")
    if hour not in counts:
        counts[hour] = 0
    counts[hour] += 1
```

In 9c you'll do exactly this on a web server's log, and then **count** per address and set a **threshold** to pick the attackers out. Those two ideas — counting with a ready-made `Counter`, and a rule with a number — are 9c's real work. The pattern and the time are what you learn here.

## Demo

**Where:** this lesson's folder. **Goal:** see a pattern and a datetime on a few readings from a weather station. Run `py demo.py`. **You should see:**

```text
skipped: 2026 Jul 01 1
readings: 4
month: Jul hour: 9
written short: 09:00
highest per hour: {'09:00': 21, '10:00': 24}
```

One reading is cut off, and is skipped. `9` is the hour as a number you can calculate with; `"09:00"` is text you can group by. The two readings at `09:00` and `09:30` land in the same bucket, so the dictionary keeps the highest of them. Now break it on purpose: change `temp=19` into `temp=warm`, save, and run again. Which line is skipped now, and why? (To start over, change it back.)

## More examples

Optional. Other data than the exercise, for each part of "The idea".

**1. A small pattern.** A bus-stop sign. `\d+` wants digits, so a word in the wrong place makes the line skip:

```python
import re

PATTERN = re.compile(r"route (?P<route>\d+) to (?P<to>\w+) in (?P<mins>\d+) min")
for line in ["route 12 to Harbor in 4 min", "route 12 to Harbor in soon min", "bus is late"]:
    m = PATTERN.match(line)
    if m is None:
        print("skipped:", line)
    else:
        print(m["route"], m["to"], int(m["mins"]) + 1)
```

```text
12 Harbor 5
skipped: route 12 to Harbor in soon min
skipped: bus is late
```

`m["mins"]` is text, so it needs `int(...)` before `+ 1`. The second line has `soon` where digits are wanted, and the third doesn't start like the pattern at all.

**2. Sorted as text, sorted as time.** Three meeting dates. As text, they come out in the wrong order:

```python
from datetime import datetime

days = ["09 Feb 2026", "03 Aug 2026", "28 Jan 2026"]
print(sorted(days))
print(sorted(days, key=lambda day: datetime.strptime(day, "%d %b %Y")))
```

```text
['03 Aug 2026', '09 Feb 2026', '28 Jan 2026']
['28 Jan 2026', '09 Feb 2026', '03 Aug 2026']
```

As text, `03 Aug` wins because `0` comes before `2`. With the real times as the key (9b's `lambda`), January comes first. The key turns each text into a time only for the comparison.

**3. A format that doesn't fit.** The month is spelled out, and `%b` wants the short form:

```python
from datetime import datetime

datetime.strptime("09 March 2026", "%d %b %Y")
```

Python stops with `ValueError: time data '09 March 2026' does not match format '%d %b %Y'`. `%b` wants a short month like `Mar`, and `March` doesn't fit that picture. Compare the format and the text sign by sign. (For a month written out in full you'd use a different sign, but in this course the format is always given to you.)

**4. Now you.** What does this print, and why aren't the first two the same?

```python
from datetime import datetime

times = ["2026-05-04 23:50", "2026-05-05 00:10", "2026-05-05 09:00"]
print([datetime.strptime(t, "%Y-%m-%d %H:%M").strftime("%d %b") for t in times])
```

<details><summary>Answer</summary>

```text
['04 May', '05 May', '05 May']
```

The first two moments are only 20 minutes apart, but midnight is between them, so `%d %b` (day and month, no hour) puts them in different day-buckets. A coarser format groups by whatever it still shows — and here that's the day, not the hour.

</details>

## Predict
Open [`quiz.txt`](quiz.txt) and answer the first two questions — *what does this print?* — before you run anything.

## Guided practice
Run `py guided.py`. It reads a small parcel-locker log that's written in the file, with the same three steps as the exercise: `parse`, keep the good lines, count per hour. Each line says `ok`, `not yet` or `todo`. Fill in the three functions until every line says `ok`. The grader doesn't look at this file.

## Your turn

[`door.log`](door.log) is one day at a small community library: 71 lines, three of them broken. Open it and scroll for a few seconds.

Fill in [`door.py`](door.py). The pattern `DOOR_PATTERN` and the `TIME_FORMAT` are ready at the top; each function has its spec in the text under its name.

1. `parse_line(line)` — use `DOOR_PATTERN.match`, return `None` for a line that doesn't fit, else a dict with a real `datetime` in `"time"`.
2. `load(path)` — `parse_line` every line, keep the ones that aren't `None`.
3. `arrivals_by_hour(entries)` — count the `IN` taps per hour, with `strftime("%H:00")` as the key. Build the dict yourself, as in part 3.

Run `py door.py`, and compare with the output at the top of the file. Then check from the main course folder: `py check.py 9p`.

## Common errors
| You see or think | It means | Fix |
|---|---|---|
| `TypeError: 'NoneType' object is not subscriptable` | a line didn't fit, and you read `m[...]` anyway | check `if m is None:` first, and skip that line |
| `ValueError: time data ... does not match format` | the format and the text differ in one character | compare them sign by sign, spaces and `:` included |
| every hour shows the same count, or none | the counting dict is remade inside the loop | `counts = {}` goes **above** the `for`, not inside it |
| `can't open file 'door.py'` | you're in the wrong folder | `cd` into `9p_patterns_and_times` first, then `py door.py` |
| `SyntaxError` on the pattern line | you edited `DOOR_PATTERN` | leave it as it is; put it back with **Discard changes** in GitHub Desktop |

If you've been at this for more than 140 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the rest of [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py 9p`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why is `datetime.strptime(...)` worth the trouble, when you could keep the time as the text that's already in the file?

<details><summary>One good answer</summary>As text, times sort and compare by letters, so "Apr" lands before "Jan" and "10:00" before "9:00". As a <code>datetime</code> they sort and compare by the real moment, you can read the hour or the day out of them, and `strftime` can rewrite them into any shape you need — including a coarse one that groups events together.</details>

## Stop point
✅ Good place to stop, or carry straight on to [9c: who's attacking my server?](../9c_access_log/README.md), where you'll use both of these on a real log.

## Optional challenge
Add a function to `door.py` that counts the taps per **gate** (`north` or `south`), the same way `arrivals_by_hour` counts per hour. Which door is busier? (Not graded.)

---
← [9b: average and rank](../9b_grades/README.md) · Next: **[9c: who's attacking my server? →](../9c_access_log/README.md)**
