# 9k: Your own data

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9k: your own data**

**Time:** 45–75 min · **Before you start:** [9j: cleaning up messy data](../9j_cleanup/README.md)

**Ready?** Can you count something per hour in a list with 24 places? If not, reread the end of "The idea" in [9h](../9h_charts/README.md) first.

**This lesson is optional.** Nothing later needs it. If you'd rather go on, take [9l](../9l_phishing/README.md).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9j: somebody typed the age 200. What does a good cleaning function give back, and why?
   <details><summary>Answer</summary>None. Nobody knows what was meant, and a guess would look like a real value later.</details>
2. From 9h: why does a list of 24 zeros fit better than a dictionary, if you count per hour for a chart?
   <details><summary>Answer</summary>The hours in which nothing happened are in it too, with a 0.</details>
3. From 6j: a file with private data was committed and pushed by mistake. Is it enough to delete it in the next commit?
   <details><summary>Answer</summary>No. It's still in the history, and others can have copies already.</details>

## Why it matters
Every service that you use writes things down about you. In many countries the law says that you may get a copy. Looking at your own list for the first time is a surprise for most people, and it's the best privacy lesson there is.

## You will be able to
- read JSON, from one file or from all files of a folder
- give a program something on the command line
- handle a private file without publishing it

## New words
- **[JSON](../../course0-computerFoundations/GLOSSARY.md#json)**: a way to write lists and dictionaries into a text file. Most programs on the web use it.
- **[personal data](../../course0-computerFoundations/GLOSSARY.md#personal-data)**: everything that says something about a person, or that leads to one.

## The idea

**1. JSON is Python's lists and dictionaries, as text.** A CSV can only hold a table. [JSON](../../course0-computerFoundations/GLOSSARY.md#json) can hold lists in dictionaries in lists, and that's why web services use it:

![A JSON file on the left. On the right: square brackets become a list, curly brackets a dictionary, text a string, a number an int, null becomes None and true becomes True](json.svg)

In words: it looks almost like Python, and `json.load(f)` makes real Python values out of it. Numbers are numbers at once, so you need no `int(...)`. The word for "nothing" is `null`, and becomes `None`.

**2. One file or a whole folder.** Big exports come in several parts. `Path(folder).glob("rides_*.json")` finds all files whose name fits, and the `*` stands for anything. The order isn't fixed, so put `sorted(...)` around it. `path.is_dir()` tells you if something is a folder. `list.extend(part)` adds all entries of a list, while `append` would add the list itself.

**3. Words from the command line.** `sys.argv` is the list of words that you typed after `py`. `sys.argv[0]` is the program itself, and `sys.argv[1]` the first word behind it. You know this from Linux scripts: there it was `$1` (8h). In the exercise, this is how you say which folder to read.

**4. It's yours, and it's sensitive.** An export of a music service has every song with its exact time, and often the IP address too. So it says when you wake up, when you were away, and when you couldn't sleep. That's [personal data](../../course0-computerFoundations/GLOSSARY.md#personal-data), and three rules follow:

* **Keep it out of Git.** The folder `my_spotify_data` is in this repo's `.gitignore` already (6j). Look at `git status` before you commit anyway.
* **Don't upload it** to a website that "analyzes your data for free". You're writing the analysis yourself, on your own computer.
* **Delete the copy** when you're done.

And it's the same at work: before you take a log or a list of customers home, ask. Data about other people isn't yours, even if you can open it.

## Demo

**Where:** this lesson's folder. **Goal:** read two JSON files ([`demo_data`](demo_data)) into one list. Run `py demo.py`. **You should see:**

```text
sys.argv has 1 entries
rides_1.json is a list with 2 entries
rides_2.json is a list with 1 entries
the first one: {'ts': '2026-06-01T06:30:00Z', 'metres': 4200, 'bike': 'Fjord', 'notes': None}
Mon 06:30 UTC  4.2 km  Fjord
Mon 16:10 UTC  4.3 km  Fjord
Tue 06:34 UTC  4.2 km  Gale
```

Now with a word behind it, `py demo.py Gale`:

```text
sys.argv has 2 entries
rides_1.json is a list with 2 entries
rides_2.json is a list with 1 entries
the first one: {'ts': '2026-06-01T06:30:00Z', 'metres': 4200, 'bike': 'Fjord', 'notes': None}
Tue 06:34 UTC  4.2 km  Gale
```

What does this small list already tell you about the person? Look at the times on Monday.

## More examples

You don't have to read these. They show what's inside a JSON file step by step, with made-up data.

**1. One bracket after the other.** A list in a dictionary in a dictionary? Go in from the outside:

```python
import json

with open("office.json", "w", encoding="utf-8") as f:
    f.write('{"name": "Example Office", "wifi": {"guests": true, "channels": [1, 6, 11]}}')

with open("office.json", encoding="utf-8") as f:
    data = json.load(f)
print(list(data))
print(data["wifi"])
print(data["wifi"]["channels"][2])
```

```text
['name', 'wifi']
{'guests': True, 'channels': [1, 6, 11]}
11
```

If you don't know a file, print `list(data)` first: these are the keys. Then print one of them, and go deeper. You never have to guess the whole path at once.

**2. `append` or `extend`?** Two parts of an export:

```python
part_1 = ["mon", "tue"]
part_2 = ["wed", "thu"]

wrong = []
right = []
for part in [part_1, part_2]:
    wrong.append(part)
    right.extend(part)
print(len(wrong), wrong)
print(len(right), right)
```

```text
2 [['mon', 'tue'], ['wed', 'thu']]
4 ['mon', 'tue', 'wed', 'thu']
```

With `append`, you get two *lists* in a list. If your loop later complains that an entry is a list and not a dictionary, look here first.

**3. Missing, or empty?** The first person has the phone number `null`, and the second one has no such key at all:

```python
import json

with open("people.json", "w", encoding="utf-8") as f:
    f.write('[{"name": "mia", "phone": null}, {"name": "tom"}]')

with open("people.json", encoding="utf-8") as f:
    people = json.load(f)
for person in people:
    print(person["name"], person.get("phone", "no number"))
for person in people:
    print(person["name"], person.get("phone") or "no number")
```

```text
mia None
tom no number
mia no number
tom no number
```

`get` uses your own value only if the key isn't there. Mia's key is there, with `None` as its value. The `or` in the second loop helps with both: `None` counts as false (5p), so Python takes the text behind it.

**4. A program that explains itself.** Somebody starts it without a word behind it:

```python
import sys

if len(sys.argv) < 2:
    print("Which month? For example:  py example.py 2026-05")
else:
    print("Looking for", sys.argv[1])
```

```text
Which month? For example:  py example.py 2026-05
```

Without the check, it would be an `IndexError`, and that only helps people who know Python.

**5. Now you.** An app saves this about its user. There's no name and no address in it. What can you find out anyway?

```json
[
  {"ts": "2026-05-04T05:50:00Z", "wifi": "Home-Lea"},
  {"ts": "2026-05-04T07:10:00Z", "wifi": "Clinic-Staff"},
  {"ts": "2026-05-04T16:05:00Z", "wifi": "Clinic-Staff"},
  {"ts": "2026-05-04T21:30:00Z", "wifi": "Home-Lea"}
]
```

<details><summary>Answer</summary>

The person is probably called Lea, or lives with one. They work in a clinic, leave the house at about six or seven (in UTC), and are away for most of the day. Four lines, and somebody knows when the home is empty. "There are no names in it" doesn't mean that it isn't personal.

</details>

## Your turn

Fill in the four functions in [`my_data.py`](my_data.py). [`sample_streaming_history.json`](sample_streaming_history.json) has made-up plays, in the same form as a real export.

1. `load_history`: a file or a folder, and without podcasts (their track name is `None`).
2. `top_artists`: add up the milliseconds per artist, then turn them into minutes.
3. `most_skipped` and `minutes_by_hour`: counting, as in 9c and 9h.

Run `py my_data.py`, compare with the output at the top of the file, and check: `py check.py 9k`.

**If you like:** ask for your own export; the top of the file says how. It takes some days. Nobody asks to see the result, and you don't have to show it.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `json.decoder.JSONDecodeError` | the file isn't JSON, or it's cut off | look at the end: the `]` must be there |
| `TypeError: list indices must be integers` | the file is a list, and you asked it for a name | go through the list, and ask each entry |
| `PermissionError` or `IsADirectoryError` | you opened the folder like a file | check `is_dir()` first, then `glob` |
| `IndexError: list index out of range` for `sys.argv[1]` | there was no word behind the program | check `len(sys.argv) > 1` first |
| the hours look shifted by one or two | the times are in UTC | that's right for this exercise. On your own clock it's another hour (7j) |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py 9k`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A friend says: "Only the songs I hear, who cares?" What can somebody learn from the list?

<details><summary>One good answer</summary>The times say when I get up, when I'm at work, when I'm on holiday, and when I sleep badly. The IP addresses say roughly where. One entry is harmless, but thousands of them together are a diary.</details>

## Stop point
✅ Good place to stop, or carry on with [9l: phishing triage](../9l_phishing/README.md). If you have your own export: delete it when you're done.

## Optional challenge
Which artist do you skip most often, compared with how often it's played? A share says more than a count here. (Not graded.)

---
← [9j: cleaning up messy data](../9j_cleanup/README.md) · Next: **[9l: phishing triage →](../9l_phishing/README.md)**
