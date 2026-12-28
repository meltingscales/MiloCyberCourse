# 7j: One timeline from three clocks

[README](../../../README.md) › [Courses](../../README.md) › [course7](../README.md) › **7j: one timeline from three clocks**

**Time:** 35–50 min · **Before you start:** [7i: which update first?](../7i_updates/README.md)

**Ready?** Can you say what belongs in a timeline, and what doesn't? If not, reread [3k](../../course3-securityFoundations/3k_incident_response/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 7i: which four questions put updates in order?
   <details><summary>Answer</summary>Do we have it? Are attackers using it? Can they reach it? How high is the score?</details>
2. From 3k: what belongs in a timeline?
   <details><summary>Answer</summary>One line per event, with the time, and only facts.</details>
3. From 7e: why keep the baseline on another computer?
   <details><summary>Answer</summary>Whoever can change the files could change the list as well.</details>

## Why it matters
After an incident, everybody asks "what happened first?" Every computer has its own answer, with its own clock. Putting them together is where the story appears.

## You will be able to
- bring times from different computers to one clock
- put events in the right order
- keep facts and guesses apart

## New words
- **[UTC](../../course0-computerFoundations/GLOSSARY.md#utc)**: the world's standard time. It has no summer time, so it's the same everywhere.

## The idea

> 🎫 **From Ruth, the director:** "Sam clicked on something this morning. What happened exactly, and did we lose anything?"

**1. Clocks disagree.** There are two reasons:
* **Time zones.** One computer writes local time, and another one writes **UTC**, the world's standard time. A `Z` at the end of a time means UTC.
* **Wrong clocks.** A clock can be a few minutes fast or slow. You find that out by comparing it with a clock that's right, at the same moment.

So before you sort anything, turn every time into UTC:

| The clock | To get UTC |
|---|---|
| UTC + 1 hour (local time) | take **1 hour** away |
| 4 minutes fast | take **4 minutes** away |
| 2 minutes slow | **add** 2 minutes |

**2. Order changes the story.** Here are two events from another day. The file server writes local time (UTC + 1 hour), and the router's clock is 3 minutes fast:

![Two lines. On the top line, as written: data is sent at 15:10, and a file is read at 16:04. On the bottom line, in UTC: the file is read at 15:04, and the data is sent at 15:07, three minutes later.](clocks.svg)

In words: as written, the file was read almost an hour *after* the data went out, so the two have nothing to do with each other. In UTC, the file was read three minutes *before*. That's a completely different story.

**3. Facts, with a source.** A good line has a time, what happened, and how you know:

> 08:24:15 UTC · the account `sam` reads `suppliers.xlsx` · source: log of FS01

Notice what it *doesn't* say. Not "Sam stole it": the log only knows the account. And not "the file was sent out": no log shows what was in those 2 MB. You may write that it's likely, but put it in a separate list called *what we think*.

```mermaid
flowchart LR
    S1["mail server"] --> U["every time<br>to UTC"]
    S2["file server"] --> U
    S3["firewall"] --> U
    U --> O["sort"] --> T["timeline:<br>time, fact, source"] --> Q["what we think,<br>and what we don't know"]
```

In words: collect the sources, turn all times into UTC, sort them, and write one line per fact with its source. Then write down separately what you think and what you still don't know.

## Try it

What's the time in UTC at this moment, and what does your own clock say?

```powershell
(Get-Date).ToUniversalTime()
Get-Date
```

The difference is your time zone. (On a Mac or Linux: `date -u` and `date`.)

Then take [`sources.txt`](sources.txt), and make a table on paper or in a spreadsheet: *time as written*, *time in UTC*, *what*, *source*. There are eight lines.

## Your turn

Answer the questions in [`answers.txt`](answers.txt) with your table next to you. Save, and check from the main course folder: `py check.py 7j`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the times are an hour or two hours off | you added where you should take away | local time is *ahead* of UTC here, so UTC is earlier |
| correcting the clock that was right | only the firewall is 4 minutes fast | write next to each source what's wrong with its clock |
| "Sam stole the file" | the log shows an account, not a person or a reason | write what the source says |

## Explain it back
Two logs say 08:30 and 09:24. Why can't you say which came first?

<details><summary>One good answer</summary>You don't know yet if both clocks use the same time zone, or if they're right. First bring both to UTC.</details>

## Stop point
✅ Good place to stop, or carry on with [7k: project: the wrong bank account](../7k_project/README.md).

## Optional challenge
Summer time starts in March: the clock jumps from 2:00 to 3:00. What happens in a log with local time in October, when it goes back? (Not graded.)

---
← [7i: which update first?](../7i_updates/README.md) · Next: **[7k: project: the wrong bank account →](../7k_project/README.md)**
