# 9d: The SSH break-in detector

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9d: the SSH break-in detector**

**Time:** 60–100 min · **Before you start:** [9c: who's attacking my server?](../9c_access_log/README.md)

**Ready?** Can you turn `"Dec 16 03:02:33"` into a datetime, if somebody gives you the format? If not, reread part 2 of [9c](../9c_access_log/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9c: what does a pattern's <code>match</code> give you for a line that doesn't fit?
   <details><summary>Answer</summary><code>None</code>. So check for that before you ask for a piece.</details>
2. From 8k: a server's log has 9,000 failed logins. Which question do you ask first?
   <details><summary>Answer</summary>Did one of them work? Start with the few lines with <code>Accepted</code>.</details>
3. From 5o: you put the names root, admin, root, root into a set. How many are in it?
   <details><summary>Answer</summary>Two. A set keeps every value only once.</details>

## Why it matters
In 8k you found the break-in with `grep`, by asking the right question. That works once. A program asks the question every morning, on every server, and nobody has to remember it.

## You will be able to
- find out what was known *before* an event, with a running count
- calculate with times
- write down the facts of an incident as data

## New words
- **[running count](../../course0-computerFoundations/GLOSSARY.md#running-count)**: a number that you keep up to date while you go through the events in order.
- **[timedelta](../../course0-computerFoundations/GLOSSARY.md#timedelta)**: Python's type for a length of time, like 3 minutes. It's what you get when you subtract two datetimes.

## The idea

This is 8k again, but now you write the tool. Failed logins are the noise. The dangerous line is a login that **worked**, after many that failed.

**1. Search instead of match.** In 9c, one pattern described the whole line. Here only a piece in the middle is interesting, and everything before it is always the same. `pattern.match(line)` looks only at the start of the line. `pattern.search(line)` looks everywhere:

```python
m = FAILED.search(line)
if m:                     # not None: it was found
    m["user"], m["ip"]
```

There are two patterns, one for each kind of event. A line that fits none of them (a scheduled task, a closed connection) isn't an event for us.

The first 15 characters are the time: `line[:15]` cuts them out. One thing is missing in there: this old format has no year, so you put it in front yourself.

**2. A running count.** A `Counter` over the whole file can't answer our question. It knows how many failures there were *in total*, and not how many there were *before* the login. So you go through the events in order, and keep the count up to date:

```python
failures = Counter()
for event in events:
    if it failed:    add 1 for its address
    if it worked:    how many does this address have by now?
```

![Seven events in order. The door at the south keypad opens when its count of wrong codes is 3: alarm. The door at the north keypad opens when its count is 0: fine. Two wrong codes at north come later](running-count.svg)

In words: at the south keypad there were three wrong codes, and *then* the door opened. That's an alarm. At the north keypad, the door opened first, and somebody mistyped twice later. The totals are 3 and 2 and look almost alike, but only the order tells the story.

A `Counter` helps here too: an address that it hasn't seen yet has 0, so you need no `if`.

**3. Subtract two times.** `later - earlier` gives a [timedelta](../../course0-computerFoundations/GLOSSARY.md#timedelta), a length of time:

```python
gap = last - first
gap.total_seconds() / 60      # in minutes
```

**4. What a report needs.** When the alarm goes off, somebody will ask: who, which account, when, how long, how many tries? Collect that in one dictionary, while you have all the events. "Which accounts did they try?" is a set, because each name counts once, and `sorted(...)` makes a list in a fixed order out of it.

And keep it to what the log says. It knows an address and an account, and not a person (7j).

## Demo

**Where:** this lesson's folder. **Goal:** find the guessed code of a storage room. Run `py demo.py`. **You should see:**

```text
match:  None
search: south
22:10:30 opened at north, after 0 wrong codes: fine
22:11:35 opened at south, after 3 wrong codes: ALARM
wrong codes at the end: {'south': 3, 'north': 3}
from 22:10:05 to 22:11:02 = 0:00:57
in seconds: 57.0  in minutes: 0.9
```

`match` finds nothing, because the line starts with the date. Read the loop in part 2 slowly: that's the heart of this lesson. Then move the line `door opened at keypad south` to the top of the log, and run it again. What happens to the alarm?

## Your turn

[`auth.log`](auth.log) is one night of the server `web01`. In [`ssh_detector.py`](ssh_detector.py) the patterns are ready, and five functions are missing:

1. `parse_auth_line` and `load_events`: from lines to events, like 9c.
2. `failures_by`: count the failed ones per address or per account. `e[field]` takes the column whose name is in the variable `field`. Sort like in 9b.
3. `compromised`: the running count.
4. `incident_report`: all facts about one address.

Run `py ssh_detector.py`, and compare with the output at the top of the file. Then check: `py check.py 9d`.

A real administrator is in the log too: `milo` mistyped twice, and then got in. Your program shouldn't call that a break-in. Why doesn't it?

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ValueError: time data '2026 ...' does not match format` | a line without a time at the start got to `strptime` | read the time only after one of the patterns was found |
| no events at all | `match` instead of `search` | the message is in the middle of the line |
| `compromised` finds too many | you compare with the total | count while you walk, and compare at the moment of the login |
| `users_tried` has names twice | it's a list | a set first, then `sorted(...)` |
| `users_tried` has the account that got in, although it never failed | you collected all events | only the failed ones |

If you've been at this for more than 200 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py 9d`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A colleague counts all failed logins per address, and calls every address with more than 10 failures and one success a break-in. What can go wrong?

<details><summary>One good answer</summary>The order is lost. Somebody could log in normally in the morning, and a script with an old password could fail 50 times in the evening, from the same address. It's only suspicious if the failures came first. So walk through the events in order.</details>

## Stop point
✅ Good place to stop, or carry on with [9e: leaked passwords](../9e_passwords/README.md).

## Optional challenge
8k's log is in `~/linux-practice`, in the folder of 8k. Copy `auth.log` from there, and look at its first line: what would you have to change in the program so that it can read that format? (Not graded.)

---
← [9c: who's attacking my server?](../9c_access_log/README.md) · Next: **[9e: leaked passwords →](../9e_passwords/README.md)**
