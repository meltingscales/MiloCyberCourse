# 9c: Who's attacking my server?

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9c: who's attacking my server?**

**Time:** 90–150 min in two sittings · **Before you start:** [9b: average and rank](../9b_grades/README.md)

**Ready?** Can you sort pairs like `("office", 430)` by their number, biggest first? If not, reread [9b](../9b_grades/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9b: what's the job of <code>key=</code> in <code>sorted()</code>?
   <details><summary>Answer</summary>It's a function that says what to compare: the number, the name, or a tuple with both.</details>
2. From 9a: why does <code>int(row["size"])</code> have to happen before you add sizes from a file?
   <details><summary>Answer</summary>Everything that comes out of a text file is text. Adding text glues it together.</details>
3. From 2f: what do the status codes 200, 401 and 404 of a web server mean?
   <details><summary>Answer</summary>200: here you are. 401: you have to log in. 404: this page doesn't exist.</details>

## Why it matters
Every web server on the internet is scanned by programs that look for weak spots, day and night. The traces are in one file, between thousands of normal visits. Finding them is the daily work of a defender.

## You will be able to
- take a log line apart with a pattern that you're given
- turn the text of a time into a real moment, and back
- find a scanner and a password guesser with a rule and a threshold

## New words
- **[regular expression](../../course0-computerFoundations/GLOSSARY.md#regular-expression)**: a pattern that describes what a piece of text looks like.
- **[datetime](../../course0-computerFoundations/GLOSSARY.md#datetime)**: Python's type for a moment: a date and a time that you can compare and calculate with.
- **[Counter](../../course0-computerFoundations/GLOSSARY.md#counter)**: a dictionary that counts.
- **[threshold](../../course0-computerFoundations/GLOSSARY.md#threshold)**: the number from which on a rule raises an alarm.

## The idea

Parts 1 and 2 are for the first sitting: from lines to dictionaries. Parts 3 and 4 are for the second one: counting and rules.

You practised the pattern and the time in [9p](../9p_patterns_and_times/README.md) on a friendly log; here they're on a real one, and the new work is parts 3 and 4.

**1. A pattern takes the line apart.** `split()` isn't enough here: the time has a space in it, and so does the last piece. A [regular expression](../../course0-computerFoundations/GLOSSARY.md#regular-expression) ("regex") describes the form of the whole line, and gives names to the pieces that you want:

![A line of a web server's log. Under each piece stands its name, like ip, time, path and status, and the part of the pattern that catches it](log-line.svg)

In words: `\d` stands for a digit, `\S` for any character that isn't a space, and `+` for "one or more of them". `(?P<ip>\S+)` catches a run of non-spaces, and calls it `ip`. The brackets and quotes in between have to be there, exactly like that.

You don't have to write a regex in this course. Using a finished one takes three lines:

```python
m = LOG_PATTERN.match(line)
if m is None:
    ...              # the line doesn't look like that
m["ip"]              # the piece with the name ip, as text
```

The `None` is important. Real logs have broken lines: half a line, because the disk was full, or something that isn't text at all. Skip them, but don't let the program stop there.

**2. A time is more than text.** `"16/Dec/2026"` can't be compared or sorted sensibly: as text, April comes before January. So turn it into a [datetime](../../course0-computerFoundations/GLOSSARY.md#datetime):

```python
when = datetime.strptime("16/Dec/2026:00:01:34 +0000", "%d/%b/%Y:%H:%M:%S %z")
when.strftime("%Y-%m-%d %H:%M")     # "2026-12-16 00:01"
```

| Sign | Stands for | Sign | Stands for |
|---|---|---|---|
| `%Y` | year, 2026 | `%H` | hour, 00 to 23 |
| `%m` | month as a number | `%M` | minute |
| `%b` | month as a word, Dec | `%S` | second |
| `%d` | day | `%z` | time zone, like +0000 |

`str`**`p`**`time` **p**arses: from text to a time. `str`**`f`**`time` **f**ormats: from a time to text. The second line is also a trick: it leaves out the seconds, so all requests of one minute get the *same* text. That's how you group by minute.

☕ Good place for a break. You can run the grader now: `parse_line` should pass.

**3. A dictionary that counts.** Counting is 9b's grouping with a number instead of a list. It's so common that Python has a ready-made type for it, the [Counter](../../course0-computerFoundations/GLOSSARY.md#counter):

```python
errors = Counter(e["device"] for e in entries if e["state"] == "ERROR")
```

You give it the things to count. It has everything a dictionary has, like `errors["scanner-2"]` and `errors.items()`, and it says 0 for something that it never saw. `errors.most_common(1)` gives the biggest one as a list with one pair. (With a tie, `most_common` takes the one that came first, so for a ranking sort it yourself, with 9b's key.)

It can count pairs too: `Counter((e["device"], minute) for e in entries)` counts per device *and* minute.

**4. A rule needs a threshold.** Everybody gets a 404 now and then, and everybody mistypes a password. So the rule isn't "a 404 is an attack", but "**50 or more** 404s from one address". That number is the [threshold](../../course0-computerFoundations/GLOSSARY.md#threshold):

```mermaid
flowchart LR
    A["all entries"] --> B["only 404"] --> C["count per<br>address"] --> D{"50 or more?"}
    D -->|"yes"| E["scanner"]
    D -->|"no"| F["somebody with<br>an old link"]
```

In words: pick the entries that matter, count them per address, and compare each count with the threshold. The rule for guessed passwords has one step more: it counts per address *and minute*, because 20 wrong passwords in a year are nothing, and 20 in a minute are a program.

Every threshold misses something. In this log somebody tries one password every ten minutes, and stays far below 20 per minute. Your program won't flag that address, and that's right for this rule. But now you know what it doesn't see.

## Demo

**Where:** this lesson's folder. **Goal:** see a pattern, a datetime and a Counter on a short log. Run `py demo.py`. **You should see:**

```text
skipped: [03-11-2026 08:1
entries: 5
day: 3 month: 11 hour: 8
written again: 2026-11-03 08:14
errors: Counter({'scanner-2': 3, 'printer-3': 1})
scanner-2 has 3 and printer-1 has 0
the most: [('scanner-2', 3)]
scanner-2 at 08:15: 1
```

One line of the log is cut off, and is skipped. Now try to break it: change `printer-3` into `printer 3`, with a space. Which line is skipped now, and why?

## More examples

Optional. If the log line in the picture is too long for you, begin with these shorter ones.

**1. A small pattern.** A made-up log of a server room says how warm it is:

```python
import re

PATTERN = re.compile(r"(?P<room>\S+) is at (?P<degrees>\d+) degrees")
for line in ["room-4 is at 21 degrees", "room-4 is at high degrees", "room 4 is at 21 degrees"]:
    m = PATTERN.match(line)
    if m is None:
        print("skipped:", line)
    else:
        print(m["room"], int(m["degrees"]) + 1)
```

```text
room-4 22
skipped: room-4 is at high degrees
skipped: room 4 is at 21 degrees
```

`\d+` wants digits, so "high" doesn't fit. In the third line, `\S+` catches `room`, and then the pattern wants ` is at`, but there's a 4. The piece `degrees` is a text, so it needs `int`.

**2. Sorted as text, sorted as time.** Three days on which a certificate was renewed:

```python
from datetime import datetime

days = ["09/Feb/2026", "03/Aug/2026", "28/Jan/2026"]
print(sorted(days))
print(sorted(days, key=lambda day: datetime.strptime(day, "%d/%b/%Y")))
```

```text
['03/Aug/2026', '09/Feb/2026', '28/Jan/2026']
['28/Jan/2026', '09/Feb/2026', '03/Aug/2026']
```

As text, the 3rd of August comes first, because `03` is smaller than `09`. With the real times as the key, January is first.

**3. A format that doesn't fit.** The time is written `14.30`, and the format says `%H:%M`:

```python
from datetime import datetime

datetime.strptime("14.30", "%H:%M")
```

Python stops with `ValueError: time data '14.30' does not match format '%H:%M'`. Everything between the `%` signs has to be exactly the same, and here it's a point instead of a colon. Compare the two texts from left to right, sign by sign.

**4. Which threshold?** Wrong passwords per address, on one made-up day:

```python
wrong = {"192.0.2.5": 2, "192.0.2.9": 7, "198.51.100.3": 640}
for threshold in [2, 5, 100]:
    print(threshold, [ip for ip, count in wrong.items() if count >= threshold])
```

```text
2 ['192.0.2.5', '192.0.2.9', '198.51.100.3']
5 ['192.0.2.9', '198.51.100.3']
100 ['198.51.100.3']
```

With 2, everybody who mistypes twice is on the list. With 100, only the program is left. The 7 in the middle is the hard one: a person with a new password, or a careful attacker? No number answers that. Somebody has to look.

**5. Now you.** What does this print?

```python
from collections import Counter
from datetime import datetime

times = ["2026-05-04 09:58", "2026-05-04 09:59", "2026-05-04 10:01"]
per_hour = Counter(datetime.strptime(t, "%Y-%m-%d %H:%M").strftime("%d.%m. %H h") for t in times)
print(per_hour.most_common(1))
print(per_hour["04.05. 11 h"])
```

<details><summary>Answer</summary>

```text
[('04.05. 09 h', 2)]
0
```

`strftime` leaves out the minutes, so the first two times become the same text, and they're counted together. The hour 11 was never seen, so the Counter says 0, and there's no `KeyError`.

</details>

## Guided practice

[`guided.py`](guided.py) has the badge reader of the front door, with the same steps as the exercise: `parse`, `load`, count, alarm. Do `parse` and `load` in the first sitting. `sorted(... for ... if ...)` takes a comprehension without brackets (9a).

## Your turn

[`access.log`](access.log) is one day of a small website: 3,033 lines. Open it and scroll for a minute. Would you find the attackers by eye?

Fill in [`attackers.py`](attackers.py). The pattern is ready, and each function has its rules in the text under its name. (Two new type hints: `Counter[str]` counts texts. `str | int` is a text or a whole number, because the status is a number, and the address isn't.)

* **First sitting:** `parse_line` and `load_log`.
* **Second sitting:** `top`, `scanners`, `per_minute` and `brute_forcers`.

Run `py attackers.py`, and compare with the output at the top of the file. Then check: `py check.py 9c`.

Afterwards, look at what your program found with your own eyes: search `access.log` in VS Code (`Ctrl+F`) for the scanner's address. What was it looking for?

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `TypeError: 'NoneType' object is not subscriptable` | a line didn't fit, and you used `m[...]` anyway | check `if m is None` first |
| `ValueError: time data ... does not match format` | the format and the text differ in one character | compare them sign by sign, also the spaces and the `:` |
| `status` is never 404 | it's still the text `"404"` | `int(m["status"])` |
| `brute_forcers` also finds the slow one | you count per address over the whole day | count pairs: `(ip, minute)` |
| an address is there twice | it was over the limit in several minutes | collect them in a set (5o), then sort |

If you've been at this for more than 300 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py 9c`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Your rule says: 20 failed logins in one minute. A colleague wants to set it to 3, "to be safe". What do you say?

<details><summary>One good answer</summary>Then everybody who mistypes a password three times raises an alarm. After a week of false alarms nobody looks any more, and the real one is missed. 20 is far above what a person does, and a program is over it at once. For the slow attackers we need a second rule, and not a lower number.</details>

## Stop point
✅ Good place to stop, or carry on with [9d: the SSH break-in detector](../9d_auth_log/README.md).

## Optional challenge
Write a second rule for the slow attacker: at least 30 failed logins from one address in the whole day. Does it find somebody that `brute_forcers` misses? (Not graded.)

---
← [9b: average and rank](../9b_grades/README.md) · Next: **[9d: the SSH break-in detector →](../9d_auth_log/README.md)**
