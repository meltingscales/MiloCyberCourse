# 9m: An incident timeline from three logs

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9m: an incident timeline from three logs**

**Time:** 90–150 min in two sittings · **Before you start:** [9l: phishing triage](../9l_phishing/README.md)

**Ready?** Can you say what 07:30 local time is in UTC, if the local clock is one hour ahead? If not, reread [7j](../../course7-practicalSecurity/7j_timeline/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9l: what's the difference between precision and recall?
   <details><summary>Answer</summary>Precision: how many of the alarms were right. Recall: how many of the real attacks were caught.</details>
2. From 9d: what do you get when you subtract one datetime from another?
   <details><summary>Answer</summary>A timedelta, a length of time.</details>
3. From 7j: two logs say 08:30 and 09:24. Why can't you say yet which came first?
   <details><summary>Answer</summary>The clocks can use different time zones, or be wrong. First bring both to UTC.</details>
4. From 8n: which question do you ask before you change anything on a server that was broken into?
   <details><summary>Answer</summary>What happened, and what traces are there? Changing things can destroy them, so you collect first.</details>

## Why it matters
In 7j you put eight lines in order by hand. In a real case, there are thousands of lines from ten computers, and each computer writes the time in its own way. This is the program that people who investigate incidents build first.

## You will be able to
- read times with and without a zone, and bring them to UTC
- turn different logs into events of the same shape, and merge them
- tell the story of an incident with facts only

## New words
- **[time zone](../../course0-computerFoundations/GLOSSARY.md#time-zone)**: how many hours a place is ahead of UTC, or behind it.
- **[offset](../../course0-computerFoundations/GLOSSARY.md#offset)**: the difference to UTC, written like +0100.

## The idea

> 🎫 **From Ruth, the director:** "Our supplier called. The bank details in our file are different since this morning, and Mia says that she didn't change them. What happened?"

Parts 1 and 2 are for the first sitting: the time, and the first log. Parts 3 and 4 are for the second one.

**1. A datetime can know its zone, or not.** If the text has an [offset](../../course0-computerFoundations/GLOSSARY.md#offset) in it, `%z` reads it: `+0100` means one hour ahead of UTC, and `Z` means UTC itself. Such a datetime knows where it belongs. If the text has none, Python can't know it either. Then `.tzinfo` is `None`, and Python refuses to compare the two:

> `TypeError: can't compare offset-naive and offset-aware datetimes`

"Naive" is the one without a zone. That error is a good thing. A comparison would give *some* answer, and it could be wrong by hours. So you say what you know, and then bring everything to UTC:

```python
when = when.replace(tzinfo=timezone(timedelta(hours=1)))   # "this was written at UTC + 1"
when = when.astimezone(timezone.utc)                       # the same moment, in UTC
```

Mind the difference: `replace` only puts a label on it, and the clock's hands stay. `astimezone` calculates.

**2. A clock can be wrong.** That's in no log. Somebody has to compare the clock with a right one, and write it down. Omar did: at 12:00:00, the file server showed 12:06:00. It's 6 minutes fast, so take 6 minutes away.

☕ Good place for a break. `to_utc` and `load_vpn` should pass now.

**3. Many shapes in, one shape out.** Each source gets its own *loader*. It knows how this log is written, how to skip its broken lines, and what's wrong with its clock. All loaders give back the same: a list of events with the same keys.

![A camera and a scanner, with their times as written. The loader of the camera adds 2 minutes, and the loader of the scanner takes 1 hour away. Both give events of the same shape, with a time in UTC and a source](one-shape.svg)

In words: the camera's clock is slow, and the scanner writes local time. After their loaders, both have a `"time"` in UTC. From there on, no other part of the program needs to know that there were two different clocks.

So a fourth log next week costs one more function, and nothing else changes. Sorting is one line, with 9b's key.

**4. Now read it like an investigator.** The sorted list shows *when* and *which account*. Three things to keep in mind:

* **Look around.** What happened just before and just after the strange event? Also in other accounts.
* **Accounts, not people.** The log says `mia`. It doesn't know who was sitting there (7j).
* **Two sources are better than one.** The VPN says that the account was used. The door says when Mia came in. Only together do they tell you something.

## Demo

**Where:** this lesson's folder. **Goal:** find out what happened to a parcel, with two clocks. Run `py demo.py`. **You should see:**

```text
with a zone:    2026-12-05 16:20:00+01:00 | tzinfo: UTC+01:00
without a zone: 2026-12-05 16:31:00 | tzinfo: None
comparing them: TypeError: can't compare offset-naive and offset-aware datetimes
in UTC: 2026-12-05 15:20:00+00:00 and 2026-12-05 15:31:00+00:00
the timeline, in UTC:
  15:19:00  scanner  parcel 88 arrives
  15:20:40  camera   person at the back door
  15:23:05  camera   person with a box
  15:26:00  scanner  parcel 88 is missing
```

As written, the person with the box comes at 15:21, and the parcel arrives at 16:19, almost an hour later. In UTC it's a different story. Change the 2 minutes of the camera into 0. Would the order change?

## Your turn

**First sitting.** Open the three logs, [`vpn.log`](vpn.log), [`fileserver.log`](fileserver.log) and [`door.csv`](door.csv), and look at how each of them writes the time. Then fill in `to_utc` and `load_vpn` in [`timeline.py`](timeline.py). The patterns are ready.

**Second sitting.** `load_files`, `load_door`, `merge` and `around`. Run `py timeline.py`, and compare with the output at the top of the file.

**Then solve the case.** The questions are in [`case.txt`](case.txt). For some of them you'll want to print more than `main` does: the events of everybody, for example. Write a few extra lines at the end of `main`, and remove them again afterwards.

Check everything with `py check.py 9m`.

If you like, write to Ruth, in five sentences: what happened, how you know it, and what you don't know.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `TypeError: can't compare offset-naive and offset-aware datetimes` | one of the loaders gives times without a zone | send every time through `to_utc` |
| one log is off by exactly one hour | the offset was used twice, or not at all | a time that has `+0100` in it needs no `offset_hours` |
| one log is off by 12 minutes | you added the 6 minutes | a fast clock shows too much: take them away |
| `ValueError: time data ... does not match`, and the program stops | a broken row in `door.csv` | `try` and `except ValueError` around this row (9j) |
| `astimezone` changes the time by a strange number of hours | without a zone, Python takes the one of your own PC | `replace(tzinfo=...)` first |

If you've been at this for more than 300 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. They're part of the same check: `py check.py 9m`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does each source get its own loader, although the lines in them look alike?

<details><summary>One good answer</summary>Because each one is written differently, and has its own problems: another format, another zone, a wrong clock, broken lines. The loader hides that. Everything after it works with one shape, and I only have to think about a wrong clock in one place.</details>

## Stop point
🎉 You solved a case with your own tool. Good place to stop, or carry on with [9n: project: the monthly security report](../9n_monthly_report/README.md).

## Optional challenge
Write the timeline into a CSV, with one more column for your own remarks. That's how a real case file begins. (Not graded.)

---
← [9l: phishing triage](../9l_phishing/README.md) · Next: **[9n: project: the monthly security report →](../9n_monthly_report/README.md)**
