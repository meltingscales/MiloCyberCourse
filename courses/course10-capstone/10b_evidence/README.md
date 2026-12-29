# 10b: Checking the evidence

[README](../../../README.md) › [Courses](../../README.md) › [course10](../README.md) › **10b: checking the evidence**

**Time:** 75–120 min · **Before you start:** [10a: the assignment](../10a_assignment/README.md)

**Ready?** Can you calculate the hash of a file on your PC? If not, reread [7e](../../course7-practicalSecurity/7e_did_it_change/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 10a: a colleague of the client offers you a password, to save time. What do you do?
   <details><summary>Answer</summary>Say thank you, and don't use it. The paper with the permission decides, and only the person who signed it can change it.</details>
2. From 7e: what are the three kinds of differences between a baseline and today's list?
   <details><summary>Answer</summary>Changed (another hash), gone (only in the old list) and new (only in the new list).</details>
3. From 8l: a server's SSH accepts only keys, and no passwords. What happens to all those guessed passwords?
   <details><summary>Answer</summary>They're useless. Nobody can get in with a password, not even with the right one.</details>

## Why it matters
If a file isn't what you think it is, every number that you take from it is wrong, and so is your report. Checking takes an hour. Explaining to a client that you were wrong takes longer.

## You will be able to
- say for each file: it's all right, changed, missing, or not on the list
- see that a part of a log is missing
- find out how wrong a clock is
- check what somebody claimed, and say "we can't know" when that's the truth

## New words
- **[manifest](../../course0-computerFoundations/GLOSSARY.md#manifest)**: a list of what should be in a package, often with a hash for each file.

## The idea

**1. The list and the folder.** Amir made a **manifest** before he gave the files away: every file with its hash. It's 7e's baseline, but now for evidence. You compare in both directions:

| In the list? | In the folder? | The hashes | Status |
|---|---|---|---|
| yes | yes | the same | `ok` |
| yes | yes | different | `changed` |
| yes | no | | `missing` |
| no | yes | | `extra` |

A different hash says only that this isn't the same file any more. It doesn't say who, why, or what. Most of the time it's something innocent: somebody opened a file in a spreadsheet, and saved it. You still can't use it, because you can't know what else is different. So ask for the original again.
And that's why you work on copies.

**2. The hole that nobody mentions.** A file can be the right one, with the right hash, and still not tell you everything. Ask two things about every log:

* **From when to when?** The first and the last line tell you. Before and after, the log knows nothing.
* **Is there a hole in it?** Look for something that comes regularly, and for the moment when it doesn't come:

![A line of time from midnight to six o'clock. A dot every ten minutes, from a program that says that it's alive. Between 02:40 and 04:30 there are no dots.](hole.svg)

In words: this program writes a line every ten minutes, like a heartbeat. Between 02:40 and 04:30 there's nothing. So the log doesn't know what happened in that time. Maybe the server was off, or somebody deleted lines, or the disk was full.

"There's nothing in the log" and "nothing happened" are two different sentences. Write the first one.

**3. What does each clock say?** In 7j, somebody told you how wrong each clock was. Here you find it out. Somebody looked at all the clocks at the same moment, and wrote it down:

> On my phone it was 14:00:00 UTC. The server showed 16:03:00.

This server is 2 hours and 3 minutes ahead: 123 minutes. So a line that says 09:33 was written at 07:30 UTC. You can guess the reason (a time zone of 2 hours, and a clock that is 3 minutes fast), but for your timeline you only need the 123 minutes.

One danger: this was measured *today*. Was the clock just as wrong on the night of the incident? Probably. Put it on your list of assumptions.

**4. True, false, or we can't know.** A claim in an old report can be checked like everything else. Ask: *which of my files would show that?*

```mermaid
flowchart LR
    C["a claim"] --> F{"is there a file that<br>could show it?"}
    F -->|"no"| U["<b>unknown</b>"]
    F -->|"yes"| L{"what does<br>it show?"}
    L -->|"the same"| T["<b>true</b>"]
    L -->|"something else"| X["<b>false</b>"]
```

In words: take one claim. If none of your files could show whether it's right, the answer is "unknown", and that's a result too. If there's a file, look at it, and the answer is true or false.

In a file with settings, watch out for `#`: a line that starts with it is only a note, and does nothing.

An old report was perhaps right on the day when it was written. Yours is about now.

## Demo

**Where:** this lesson's folder. **Goal:** compare hashes with Python, as a start for your own program.

```powershell
cd courses\course10-capstone\10b_evidence
py demo_check.py
```

**You should see:**

```text
door.log     list 0f921dca   now 0f921dca   ok
rooms.csv    list 37640e92   now 37640e92   ok
settings.txt list 56b0bdaf   now 6fbdb259   CHANGED
```

The new part is one line: `hashlib.sha256(path.read_bytes()).hexdigest()`. Read it from the inside out: take the bytes of the file, calculate the hash, and write it in the way that you know (`hexdigest`). `hashlib` comes with Python.

The demo walks through the *list*. So it stops with an error when a file on the list is missing, and it never sees a file that isn't on the list. For your case, you need both.

## More examples

Four small cases from another client, the made-up Larch Library. They're optional, and they say nothing about your own case.

**1. Two texts that look the same.** The library's list of opening days, once saved on Linux and once on Windows:

```python
import hashlib

linux = b"day,open\nMonday,10:00\n"
windows = b"day,open\r\nMonday,10:00\r\n"
print(linux.decode().split() == windows.decode().split())
print(hashlib.sha256(linux).hexdigest()[:8])
print(hashlib.sha256(windows).hexdigest()[:8])
```

```text
True
5c5a2e6f
b9281d98
```

The words are the same (`True`), and the hashes aren't. Windows programs often end a line with two signs (`\r\n`), and Linux with one. Nobody lied, and nobody attacked. It's still another file, so you ask for the original.

**2. Missing, and extra: the same file?** Your comparison says:

| File | Hash in the list | Hash in the folder | Status |
|---|---|---|---|
| `loans.csv` | `5e1b07c4` | | `missing` |
| `loans (1).csv` | | `5e1b07c4` | `extra` |

Look at the hashes: they're equal. So it's the right content under another name. ` (1)` is what a browser adds when it downloads a file for the second time. Both lines are still correct in your table, and you write the explanation next to them.

**3. A clock that's behind.** At 14:00:00 UTC, the door system of the library showed 13:20:00. That's 40 minutes too early, so you *add* 40 minutes. Its line `4 May 23:50` was really at 00:30 UTC on **5** May. Test your direction with the pair that you know: 13:20 + 40 minutes = 14:00. If that doesn't come out, you've turned it round.

**4. Now you.** The log of the return box writes a line when somebody returns a book. There's no line between 19:10 and 08:55. The library closes at 19:00. Is that a hole? And what would you need, to be sure?

<details><summary>Answer</summary>

You can't tell from this log. At night nobody returns books, so silence is normal here. But a log that was switched off looks the same. There's nothing in it that comes regularly, like a heartbeat.

You could look at the other nights (is it always silent then?), or for a second source, like the computer that the box is connected to. In the report: "no line between 19:10 and 08:55, which is usual for the night", if you checked that it's usual.

</details>

## Your turn

The evidence is in [`case-a/evidence`](../case-a/evidence/). The manifest is [`manifest.csv`](../case-a/evidence/manifest.csv) (it isn't on its own list, of course).

1. **The files.** Fill in [`evidence_a.csv`](evidence_a.csv): behind each file, write `ok`, `changed`, `missing` or `extra` in place of `FILLMEIN`. Do it with your own program, or with a command: `py desk.py hashes ..\course10-capstone\case-a\evidence` in the folder of course7, or `Get-FileHash`.
2. **The second copy.** For one file, you got another copy, in `evidence-again`. Check that one too, and use it from now on. What's different in the other one? Look, and write it on your list.
3. **The rest.** Answer the questions in [`answers_a.txt`](answers_a.txt): the clocks ([`server-checks.txt`](../case-a/server-checks.txt)), the hole, the website's files, and the six claims S1 to S6 of [`earlier-report.txt`](../case-a/earlier-report.txt).

   For S4 you need [`programs.csv`](../case-a/programs.csv) and [`warnings.csv`](../case-a/warnings.csv).

Edit the CSV in VS Code. Save, and check from the main course folder: `py check.py 10b`.

**For your mentor (not graded):** add to your `questions.md` what you now want to ask Amir and Leo. How do you tell Leo about his "tidied" list without making him feel bad?

For a retake: `case-b`, `evidence_b.csv` and `answers_b.txt`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the grader says that a file isn't the one that the client sent | *your* copy changed: a spreadsheet saved it | GitHub Desktop: right-click the file, **Discard changes** |
| `FileNotFoundError` in your program | that file is on the list, and not in the folder. That's a result! | `if path.exists():` before you calculate the hash |
| you search 1,500 lines for the hole by eye | slow, and easy to miss | only look at the lines with `/health`. They come like a clock |
| an old claim "sounds right", so you write true | that's a feeling | which file shows it? None? Then it's `unknown` |

If you've been at this for more than four hours, stop and ask your mentor. That's information, and not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py 10b`.

## Explain it back
"There's a hole of three hours in the log. So the attacker deleted it!" What do you answer?

<details><summary>One good answer</summary>That's possible, but the hole doesn't say why it's there. Amir told us that he had to start the server again that day, so that may be the reason. We write: lines are missing between these two times, the reason isn't sure, and we can't say what happened in between.</details>

## Stop point
✅ Good place to stop, or carry on with [10c: what happened?](../10c_what_happened/README.md).

## Optional challenge
Make your program find the hole by itself: read the times of all lines, and print the longest pause between two of them. (Not graded.)

---
← [10a: the assignment](../10a_assignment/README.md) · Next: **[10c: what happened? →](../10c_what_happened/README.md)**
