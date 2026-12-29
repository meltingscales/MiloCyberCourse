# 10c: What happened?

[README](../../../README.md) › [Courses](../../README.md) › [course10](../README.md) › **10c: what happened?**

**Time:** 90–150 min · **Before you start:** [10b: checking the evidence](../10b_evidence/README.md)

**Ready?** Can you find every line of one address in a log, with a program, a filter or a command? If not, reread [9c](../../course9-dataAutomation/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 10b: a server's log has no lines between 02:40 and 04:30. What may you write in a report?
   <details><summary>Answer</summary>That lines are missing in that time, and that the log can't say what happened then. Not that nothing happened.</details>
2. From 7j: two logs come from computers with different clocks. What do you do before you sort the lines?
   <details><summary>Answer</summary>Turn every time into UTC, and correct the clocks that are wrong.</details>
3. From 5o: you put the same value in a Python set twice. How often is it in there?
   <details><summary>Answer</summary>Once. A set keeps every value only once, so its length is the number of different values.</details>

## Why it matters
"Somebody was in our computer" makes people afraid. "On Tuesday night, this account copied this list, and here's how we know it" lets them do something. The difference between the two is this lesson.

## You will be able to
- follow one visitor through three systems
- count what really got out, and not what was asked for
- write a timeline in which every line has a source

## New words
- **[jump server](../../course0-computerFoundations/GLOSSARY.md#jump-server)**: a computer that people log in to first, to go on to others from there.

## The idea

**1. Start from what worked.** The client points at the loudest address. You know from 7g and 8k that loud isn't dangerous: look at *what they got*. Two questions sort a thousand lines quickly:

* Which requests or logins **worked** (status 200, `Accepted`, `login ok`)?
* Is one of those **different from what's normal** for this account or this page: another way, another hour, another amount?

Also give the loud one a fair chance. Check if anything at all worked for it, because then you know, and don't have to believe.

**2. The same person has two addresses.** REMOTE01 is a **jump server**: people come in there, and go on. So one visitor looks different in each log:

```mermaid
flowchart LR
    V["a visitor<br>198.51.100.5"] -->|"REMOTE01's log shows<br>198.51.100.5"| J["REMOTE01<br>inside: 192.168.20.9"] -->|"REC01's log shows<br>192.168.20.9"| R["REC01"]
    V -->|"WEB01's log shows<br>198.51.100.5"| W["WEB01"]
```

In words: REMOTE01 and WEB01 see the visitor's address on the internet. REC01 only sees REMOTE01's inside address, for everybody who works at home. So on REC01, the address doesn't tell you who it was. The **account** and the **time** do.

That's why 10b came first. If a clock is wrong by an hour, a login on REC01 seems to come *before* the login on REMOTE01 that made it possible. When your story runs backwards, look at the clocks before you change the story.

**3. Count what got out.** In a web log, one line is one *question*. For the owner, you need the number of *people* whose data is gone:

| Line in the log | Counts? |
|---|---|
| `/parcel?no=7` 200 | yes |
| `/parcel?no=8` 200 | yes |
| `/parcel?no=8` 200 | no, it's the same one again |
| `/parcel?no=9` 404 | no, there was no such parcel |

Four requests, and two parcels. In Python it's a set (5o): add the number of every line with status 200, then take `len`. In a spreadsheet: filter, then **Data > Remove Duplicates**, in a copy.

Why did the website answer at all? Somebody asked for numbers one after another, and WEB01 never checked whether this visitor may see that page. That's 3e again: nobody asked the second question, *what may you do?*

**4. A line of a timeline is a fact.** It has a time in UTC, a system, and what happened. No source? Then it belongs to "what we think". And the log knows only accounts: "the account `lena` logged in" is a fact, and "Lena logged in" is a guess.

## Demo

**Where:** this lesson's folder. **Goal:** see how two clocks become one timeline. Open [`demo.py`](demo.py) in VS Code, read it, then run it:

```powershell
cd courses\course10-capstone\10c_what_happened
py demo.py
```

**You should see:**

```text
2026-05-04 07:58:10 door    card 17 opens the door
2026-05-04 07:59:00 camera  a person in a red coat walks in
2026-05-04 08:03:40 door    card 17 opens the door
2026-05-04 08:04:15 camera  nobody in sight
2026-05-04 08:20:05 door    card 22 opens the door
2026-05-04 08:21:00 camera  two people walk in

times the door opened: 3
different cards:       2
```

At 08:03 a card opened the door, and the camera saw nobody. Interesting! As written, the camera's line says 09:59, and nobody would have put the two next to each other.

`TO_UTC` has one `timedelta` for each clock. Your logs write their times in other ways, so you also need other patterns for `strptime`: `%d/%b/%Y:%H:%M:%S` for the web log, and `%b %d %H:%M:%S` for a log like `Mar  4 09:15:00` (it has no year: Python fills in 1900, and `.replace(year=2026)` repairs that).

## More examples

More practice with another client, if you want it: the made-up Larch Library. Its people log in on a jump server called DOOR, and go on to BOOKS.

**1. A story that runs backwards.** As written in the logs:

| System | Written | The clock is | In UTC |
|---|---|---|---|
| BOOKS | 09:12 list printed | right | 09:12 |
| DOOR | 10:05 login | 60 minutes ahead | 09:05 |

As written, somebody prints the list 53 minutes *before* they come in. In UTC, they come in and print it seven minutes later. The story didn't need a second visitor. It needed one subtraction.

**2. One line can be many people.** The library's web page `/readers?page=1` shows 50 readers at once. The visitor got these answers:

```python
answers = [(1, 200), (2, 200), (2, 200), (3, 200), (4, 404)]
pages = {page for page, status in answers if status == 200}
print("pages:", len(pages))
print("at most", len(pages) * 50, "readers")
```

```text
pages: 3
at most 150 readers
```

Why "at most"? The last page may not be full. So look at it, and count: if page 3 has 12 names, it's 112. Always ask what *one* line stands for, before you give the owner a number of people.

**3. Fact, or story?**

| Sentence | Which is it? |
|---|---|
| "At 09:12 UTC, the account `desk2` printed the list of readers." | a fact: time, system, account |
| "The visitor wanted to sell the list." | a guess: no log knows what somebody wants |
| "Nobody else has the list." | a guess: you'd have to look everywhere in the world |
| "We found no second print of the list on BOOKS between 1 and 5 May." | a fact: it says where you looked, and for which time |

The last two sound alike. Only one of them can stand in a report.

**4. Now you.** Two people worked from home on the same morning. BOOKS shows the inside address of DOOR for both. All times are in UTC already. Who changed the prices?

```
DOOR   08:58  login   ines   from 192.0.2.17
DOOR   09:01  login   omid   from 198.51.100.8
BOOKS  09:03  login   omid   from 10.4.0.2
BOOKS  09:04  login   ines   from 10.4.0.2
BOOKS  09:20  omid   prices changed
DOOR   09:25  logout  ines
```

<details><summary>Answer</summary>

The account `omid` changed them. The address 10.4.0.2 can't tell you that: it's DOOR's, and it's the same for both. The account can. And through DOOR's log, you get to the address outside: `omid` came from 198.51.100.8.

If it was Omid himself, the log doesn't know. Is that the address of his home? That's the next question, and one phone call answers it.

</details>

## Your turn

You need `web-access.log`, `remote-auth.log` and `records-app.csv` in [`case-a/evidence`](../case-a/evidence/), and your answers of 10b.

**Part 1: count.** Answer the questions in [`answers_a.txt`](answers_a.txt). They lead you through the case, so take them in order.

**Part 2: the timeline.** Fill in [`timeline_a.csv`](timeline_a.csv). The eight events are there already, in the order of the alphabet:

| event | Which moment is it? |
|---|---|
| `first_visit` | the first line of the attacker's address in the web log |
| `remote_login` | their login that worked on REMOTE01 |
| `app_login` | the first login that worked on REC01, with the same account |
| `export` | the list of clients (or customers) is exported |
| `pages_first` | the first invoice (or order) that they really got: status 200 |
| `pages_last` | the last one that they really got |
| `remote_logout` | the end of their session on REMOTE01 |
| `reported` | the first time that anybody at the client heard of it ([`mail.txt`](../case-a/mail.txt)) |

* `time_utc`: in **UTC**, like `2026-05-04 07:58:10`. For `reported`, the seconds are `00`.
* `system`: `WEB01`, `REMOTE01`, `REC01` or `phone`.
* `account`: the account, or `-` when the source doesn't name one.
* At the end, put the lines in the order of time. Edit it in VS Code: a spreadsheet changes the way times are written.

Save, and check from the main course folder: `py check.py 10c`.

**For your mentor (not graded):** keep the program that you wrote, in this folder, as `investigate.py`. And update your three lists: what do you know now, what do you still assume, and what would you ask?

For a retake: `case-b`, `answers_b.txt` and `timeline_b.csv`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the login on REC01 comes before the one on REMOTE01 | a clock isn't in UTC yet | go back to 10b, q2 and q3 |
| `ValueError: time data ... does not match format` | the pattern for `strptime` doesn't fit this log | compare it with one line, sign by sign |
| the day is wrong by one | around midnight, local time and UTC have different dates | subtract with `timedelta`: it changes the day too |
| your count of pages is a bit too high | repeated pages, or 404s | part 3 of "The idea" |
| your timeline names a person | the log knows an account, and not who was typing | write "with the account ..." |

If you've been at this for more than five hours, stop and ask your mentor. That's information, and not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py 10c`.

## Explain it back
Leo says: "But the one with the hundreds of errors is the hacker, right?" Explain it to him in three sentences.

<details><summary>One good answer</summary>That address tried hundreds of pages, but we looked at every answer, and it got nothing except pages that everybody may see. It was a program that knocks on every door of the internet. The one who really got something made almost no noise, and that's exactly why nobody noticed.</details>

## Stop point
✅ Good place to stop, or carry on with [10d: risks, fixes and proof](../10d_risks_and_fixes/README.md).

## Optional challenge
Draw a chart for the owner: the number of requests per hour on the website, with the loud address in one color and the attacker in another. Would it have helped somebody to notice? (Not graded.)

---
← [10b: checking the evidence](../10b_evidence/README.md) · Next: **[10d: risks, fixes and proof →](../10d_risks_and_fixes/README.md)**
