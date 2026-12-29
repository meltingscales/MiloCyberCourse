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

## More examples

These are extra, and all about order and time. Read the first one in any case if the running count is still new to you.

**1. The same events in another order.** `x` is a wrong password, and `ok` is a login. Both users have the same totals:

```python
from collections import Counter

def story(events: list[tuple[str, str]]) -> None:
    wrong = Counter()
    for user, result in events:
        if result == "x":
            wrong[user] += 1
        else:
            print(f"{user} logged in after {wrong[user]} wrong ones")
    print("totals:", dict(wrong))

story([("mia", "x"), ("tom", "ok"), ("mia", "x"), ("tom", "x"), ("mia", "ok"), ("tom", "x")])
```

```text
tom logged in after 0 wrong ones
mia logged in after 2 wrong ones
totals: {'mia': 2, 'tom': 2}
```

In the totals, you can't tell them apart. In the running count, Mia needed three tries, and Tom got in at once. (His two wrong ones came later. Maybe that's somebody else.)

**2. Past midnight.** If you only have the clock time, the subtraction goes wrong:

```python
from datetime import datetime

start = datetime.strptime("23:50", "%H:%M")
end = datetime.strptime("00:20", "%H:%M")
print((end - start).total_seconds() / 60)

start = datetime.strptime("2026-05-04 23:50", "%Y-%m-%d %H:%M")
end = datetime.strptime("2026-05-05 00:20", "%Y-%m-%d %H:%M")
print((end - start).total_seconds() / 60)
```

```text
-1410.0
30.0
```

Without a day, Python takes the same day for both, so the end is before the start. A negative length of time is a good sign that something is missing. Attacks like the night, so keep the date.

**3. Longer than a day.** Somebody was in the network from Monday to Wednesday:

```python
from datetime import datetime

gap = datetime(2026, 5, 6, 10, 30) - datetime(2026, 5, 4, 8, 0)
print(gap)
print(gap.days)
print(gap.total_seconds() / 3600, "hours")
```

```text
2 days, 2:30:00
2
50.5 hours
```

(In the brackets are year, month, day, hour and minute.) `gap.days` only counts the full days, and forgets the 2.5 hours. For a report, use `total_seconds()`, and divide: by 60 for minutes, and by 3600 for hours.

**4. Few tries, many names.** This address tries every account only once. (The log is made up.)

```python
tries = [("192.0.2.80", "mia"), ("192.0.2.80", "tom"), ("192.0.2.33", "lea"),
         ("192.0.2.80", "lea"), ("192.0.2.33", "lea")]
names = {}
for ip, user in tries:
    if ip not in names:
        names[ip] = set()
    names[ip].add(user)
for ip, users in names.items():
    print(ip, len(users), sorted(users))
```

```text
192.0.2.80 3 ['lea', 'mia', 'tom']
192.0.2.33 1 ['lea']
```

It's 9b's grouping, with a set in the place of the list. Two wrong passwords for *one* account: that's probably Lea with a new password. Three *different* accounts from one address: that's not somebody who forgot something.

**5. Now you.** An alarm goes off when a login works after 3 or more wrong ones from the same address. The events of one address are: `x x ok x x x ok`. Nothing is ever set back to 0. How many alarms are there?

<details><summary>Answer</summary>

One. At the first `ok`, the count is 2, so it's fine. Then three more wrong ones make 5, and at the second `ok` it goes off.

</details>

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
