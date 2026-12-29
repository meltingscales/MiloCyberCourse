# 9n: Project: the monthly security report

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9n: project: the monthly security report**

**Time:** 120–240 min in three sittings · **Before you start:** [9m: an incident timeline from three logs](../9m_timeline/README.md)

**Ready?** Can you say what a false alarm is, and what a threshold does? If not, reread part 4 of [9c](../9c_access_log/README.md) and part 3 of [9l](../9l_phishing/README.md) first.

**This is a portfolio project.** The result is something that you can show: a program, a report and a table. Everything in the data is made up, so you may publish it.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9m: why does every log get its own loader?
   <details><summary>Answer</summary>Each one has its own format and its own problems. After the loaders, all events have the same shape.</details>
2. From 9d: what's the difference between counting in total, and a running count?
   <details><summary>Answer</summary>The running count knows how many there were up to this moment. That tells you if a login came after the failures.</details>
3. From 9i: what does Excel do with a text that starts with <code>=</code>?
   <details><summary>Answer</summary>It takes it for a formula, and calculates it.</details>
4. From 7i: which update comes first: one for a program that nobody can reach, or one for a weak spot that attackers already use?
   <details><summary>Answer</summary>The one that's already used. Being used and being reachable count more than the date.</details>

## Why it matters
Finding something is half of the work. The other half is telling somebody who can decide. A monthly report is what many security people really hand in, and a program that writes it gives you an hour back every month.

## You will be able to
- write an alarm rule with a limit, and say what it costs
- handle false alarms without going blind
- write a report that a director understands, and a table that an administrator can use

## New words
- **[alert fatigue](../../course0-computerFoundations/GLOSSARY.md#alert-fatigue)**: when there are so many false alarms that nobody looks any more.
- **[CSV injection](../../course0-computerFoundations/GLOSSARY.md#csv-injection)**: a text from a stranger that becomes a formula when somebody opens the table.

## The idea

> 🎫 **From Ruth, the director:** "I'd like one page every month. What happened, is it bad, and what do I have to decide? No computer words, please. And Omar needs the details in a table."

```mermaid
flowchart LR
    L["logins.csv"] --> R["rule:<br>10 or more failed<br>per address and day"] --> J{"already checked<br>by a person?"}
    C["checked.csv"] --> J
    J -->|"harmless"| F["false alarm,<br>with its reason"]
    J -->|"attack, or not yet"| A["high or medium"]
    F --> M["report.md<br>alarms.csv"]
    A --> M
    O["computers, mails,<br>your own words"] --> M
```

In words: a rule turns logins into alarms. For each alarm, the program looks if a person has checked it already. Harmless ones go into the report as false alarms, with their reason. The others get a level. Together with the other files, they make the report and the table.

**1. An alarm rule has three parts.** *What* do you count, *for how long*, and from *which number* on? Ours: failed logins, per address and day, 10 or more. If one of the three is missing, it isn't a rule yet. "Too many failed logins" can't be programmed.

And when it rings, the first question is 8k's: did somebody get in? If so, the level is **high**. That's 9d's running count.

**2. False alarms are normal.** In November there are alarms because the backup still had its old password, and because Omar tested the alarm itself. A person found that out, and wrote it into `checked.csv` with a reason. Your program keeps those alarms, and calls them what they are.

Why not leave out the address of the backup for good? Then nobody would notice if somebody attacked *from there*. So a check is valid for one day and one address, and for nothing more.

**3. What does a limit cost?**

![A line from 0 to 60 failed logins. Attacks are at 14, 24 and 60. Harmless events are at 8, 30 and 47. A limit of 10 has all attacks on its right side, and two harmless ones. A limit of 40 has only one attack, and one harmless event](threshold.svg)

In words: there's no place for the limit that has all the attacks on one side and all the harmless events on the other. Low means more false alarms, and high means missed attacks (9l). Too many false alarms are dangerous in their own way: after the thirtieth one for nothing, nobody looks at the thirty-first. That's called [alert fatigue](../../course0-computerFoundations/GLOSSARY.md#alert-fatigue).

So try several limits, put them into a table, and *say* what you chose and why.

**4. Texts from strangers.** An attacker can type anything as an account name, also `=cmd()`. It's in the log, your program copies it into `alarms.csv`, Omar opens that in Excel, and now it's a formula. This trick is called [CSV injection](../../course0-computerFoundations/GLOSSARY.md#csv-injection). A `'` in front of the text makes Excel show it as text. It's the old rule again: whatever comes from outside is checked before you use it.

**5. The report is for somebody.** Ruth reads the first five lines, and maybe the rest.

* **First the result**, then the details. What happened, and what does she have to do?
* **Plain words.** "Somebody guessed Pia's password", and not "brute force against an account".
* **A person and a job** in every task: "Omar gives Pia a new password today."
* **Say what you don't know.** It makes the rest believable, and tells her where to look next.

The program can count. It can't decide what's important. That's why your own sentences are in a separate file, and the program puts them in.

## Demo

**Where:** this lesson's folder. **Goal:** see a limit at work, and a report as a list of lines. Run `py demo.py`. **You should see:**

```text
limit  alarms  false  missed
    1       6      4       0
    3       4      2       0
    4       3      1       0
    6       1      0       1

# The back door this week

There were burglars at the door on two nights. Please repair the lamp.

| Night | Times |
| --- | --- |
| Wed | 9 |
| Fri | 5 |
| Sun | 4 |

What we don't know: if it was the same person.
```

Which limit would you take for a real back door? There's more than one good answer, but you should be able to say what it costs.

## More examples

Optional. This is a big exercise, so here are its ideas one at a time, with other data.

**1. "For how long" changes everything.** The same wrong PINs at two doors, counted in two ways:

```python
from collections import Counter

events = [("Mon", "lab"), ("Mon", "lab"), ("Mon", "lab"), ("Mon", "lab"),
          ("Mon", "gate"), ("Tue", "gate"), ("Wed", "gate"), ("Thu", "gate")]
print(Counter(door for day, door in events))
print(Counter(events).most_common(1))
```

```text
Counter({'lab': 4, 'gate': 4})
[(('Mon', 'lab'), 4)]
```

For the whole week, both doors have 4. Per day, the lab has 4 on Monday, and the gate never has more than 1. Somebody tried hard at the lab. At the gate, four people may just have mistyped. But a patient attacker, one try per day, looks exactly the same. So write into your report which rule you used.

**2. A check is for one day.** On Monday the electrician tested the lab door, and somebody wrote that down:

```python
checked = {("Mon", "lab"): "test by the electrician"}
for alarm in [("Mon", "lab"), ("Thu", "lab")]:
    print(alarm, "->", checked.get(alarm, "not checked yet"))
```

```text
('Mon', 'lab') -> test by the electrician
('Thu', 'lab') -> not checked yet
```

The key is a pair, so both parts have to fit. If the key were only `"lab"`, Thursday's alarm would be called a test too, and nobody would go and look.

**3. A list of lines becomes a page.** The program collects the lines, and joins them at the end:

```python
lines = ["# Doors", "", "| Door | Alarms |", "|---|---|"]
for door, alarms in [("lab", 2), ("gate", 0)]:
    lines.append(f"| {door} | {alarms} |")
lines.append("")
lines.append("Next step: Omar changes the PIN of the lab.")
print("\n".join(lines))
```

```text
# Doors

| Door | Alarms |
|---|---|
| lab | 2 |
| gate | 0 |

Next step: Omar changes the PIN of the lab.
```

The empty texts become empty lines. Markdown needs them around the table. Put the output into a file with the ending `.md`, and open the preview in VS Code (`Ctrl+Shift+V`).

**4. From Omar's language to Ruth's.**

| For Omar | For Ruth |
|---|---|
| 3 hosts with outdated firmware in VLAN 20 | Three cameras need an update. Until then, a stranger could switch them off. |
| MFA not enforced for 4 accounts | Four people still log in with only a password. |
| 96% of phishing mails were blocked | 2 of 50 dangerous mails got through. Nobody clicked. |

The right side isn't just shorter. It says what could *happen*, and it uses numbers that you can imagine. Omar still gets his words, in the table with the details.

**5. Now you.** Rewrite this for Ruth: "Unusual outbound traffic from 192.0.2.44 outside of business hours, cause unknown." It's the computer in the meeting room, and it sent 3 GB on Sunday night.

<details><summary>Answer</summary>

For example: "On Sunday night, the computer in the meeting room sent a large amount of data to the internet. We don't know yet what it was. Omar has disconnected it, and will check it on Monday. Until then, please use the small room."

It says what happened, what we don't know, who does what, and what it means for her. (Did Omar really disconnect it? Only write that if it's true.)

</details>

## Your turn

Everything is in [`report.py`](report.py). It's long, but the functions are small, and each one says exactly what it gives back. `Table`, in the type hints, is only a short name for `list[dict[str, str]]`: it's written down once at the top, and then used like any other hint. Look into the data first: [`logins.csv`](logins.csv), [`checked.csv`](checked.csv), [`computers.csv`](computers.csv), [`mails.csv`](mails.csv).

| Sitting | What you write | What passes then |
|---|---|---|
| 1 | `login_alarms`, `judge` | the rule |
| 2 | `compare_limits`, `old_computers`, `mail_numbers` | the numbers |
| 3 | `safe_cell`, `write_alarms`, `build_report`, and your own words in [`words.txt`](words.txt) | the two files |

Until all functions are written, `py report.py` stops somewhere in the middle. That's fine: everything before that is printed already. After each sitting, run `py check.py 9n`.

For `login_alarms`, make a plan on paper before you type: which dictionaries do you need, and what's their key? (A pair of day and address.)

Then open `report.md` in VS Code, and press `Ctrl+Shift+V` to see it nicely. Read it as if you were Ruth. Open `alarms.csv` as if you were Omar. What would you change?

**For your portfolio:** both files are yours to commit. A short sentence in the commit message says what they show.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| no alarm has somebody in `got_in` | you looked at the end, and not at the moment of the login | a running count, like in 9d |
| the backup's alarm isn't false | you compare only the address, or only the day | both have to fit |
| `KeyError` with a pair in it | this day and address has no set yet | make it the first time, like in 9b |
| the table in `report.md` is one long line | Markdown needs an empty line before a table | put `""` before it, or join the parts with `"\n\n"` |
| `PermissionError` for `alarms.csv` | it's still open in Excel | close it there |
| the summary is a list of numbers | Ruth asked what it *means* | start with the worst thing, in one sentence |

If you've been at this for more than 480 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. They're part of the same check: `py check.py 9n`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Ruth asks: "Eleven alarms, and five of them were nothing. Is your alarm broken?"

<details><summary>One good answer</summary>No. The limit is set low on purpose, because one of the real attacks was slow, with only 14 tries a day. With a higher limit we'd have fewer false alarms, but we'd have missed that one. Five a month is something Omar can check. And the three from the backup won't come again, because its password is right now.</details>

## Stop point
🎉 **That's a real piece of work.** Show your mentor `report.md`, and let them ask questions like a director. Then carry on with [9o: the assessment](../9o_assessment/README.md), ideally a day or more later.

## Optional challenge
Write the alarms into a real Excel file as well, with a color for each level (9i). Or draw the failed logins per day, with a line at the limit (9h) (Not graded.)

---
← [9m: an incident timeline from three logs](../9m_timeline/README.md) · Next: **[9o: the assessment →](../9o_assessment/README.md)**
