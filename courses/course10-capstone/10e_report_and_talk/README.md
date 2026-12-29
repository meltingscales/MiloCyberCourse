# 10e: The report and the talk

[README](../../../README.md) › [Courses](../../README.md) › [course10](../README.md) › **10e: the report and the talk**

**Time:** 120–200 min, in two sittings · **Before you start:** [10d: risks, fixes and proof](../10d_risks_and_fixes/README.md)

**Ready?** Can you name the three most important things that you found, without looking? If not, look at your answers of [10c](../10c_what_happened/README.md) and [10d](../10d_risks_and_fixes/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 10d: somebody changed a setting and says "it's fixed". When is that proven?
   <details><summary>Answer</summary>When the bad thing was tried again and refused, also by another way, and the good things still work.</details>
2. From 3m: how do you tell a shop owner about a risk?
   <details><summary>Answer</summary>In the owner's language: say what can happen, not the technical words. And give one first step.</details>
3. From 6j: a password was in a file that others could read. What has to happen first?
   <details><summary>Answer</summary>Change the password. Then it doesn't matter any more who has the old one.</details>

## Why it matters
Your client never sees your programs and your tables. They see one page, and you. The best investigation in the world is worth nothing if the owner doesn't know what to do on Monday morning.

## You will be able to
- write one page that an owner can act on
- write an appendix that another specialist can check
- tell it in ten minutes, and answer questions

## New words
- **[finding](../../course0-computerFoundations/GLOSSARY.md#finding)**: one thing that you found, with its evidence, how bad it is, and what to do about it.

## The idea

**1. Two readers, two texts.** Dana has five minutes and a clinic to run. Amir has to repair things, and wants to check your work. One text can't serve both:

```mermaid
flowchart LR
    W["your work<br>of 10a to 10d"] --> R["<b>the report</b><br>one page for Dana:<br>what, how bad,<br>what now"]
    W --> A["<b>the appendix</b><br>for Amir: times, files,<br>findings, proof"]
    R -.->|"every sentence can<br>be looked up there"| A
```

In words: the same work becomes two texts. The report is one page for the owner. The appendix is for the technical people. Everything that the report says has its evidence in the appendix.

**Begin with the end.** A story goes from the beginning to the end. A report starts with the result. Whoever reads only the first three sentences must know what happened, how bad it is, and what to do.

**2. Words that somebody can use.**

| Not like this | But like this | Why |
|---|---|---|
| "An unauthorized actor leveraged legacy credentials." | "Somebody used the account of a person who had left." | short words |
| "The data was probably stolen by a former employee." | "The account of a former employee was used. We don't know by whom." | only what you know |
| "Your IT was careless." | "Nobody had the job of switching off old accounts." | what to change, and not who to blame |
| "Many records were affected." | "The names and phone numbers of 240 clients were copied." | a number says more than "many" |
| "Security should be improved." | "Switch off old accounts (owner: Sam, by: 2026-05-08)" | somebody can do it |

**3. What doesn't belong in it.** A report gets mailed, printed and forgotten in a drawer. So: no passwords, not even old ones. No names of the client's clients. No links that somebody could click by mistake (7a).
What does belong in it: **what you don't know**. It isn't a weakness. It tells the reader how far they can trust the rest.

**4. The talk.** Ten minutes, and then questions:

| Minutes | What |
|---|---|
| 1 | the three sentences of "In short" |
| 3 | the story, in the order of time, without computer names |
| 3 | the three most important steps, and why in this order |
| 1 | what you don't know |
| 2 | "What questions do you have?" Then be quiet |

Practice it twice out loud, once with a clock. Don't read it from the page. When you don't know an answer, say *"I don't know, and I'll find out by tomorrow."* When somebody is angry, they're usually afraid. Answer the fear: say what's safe now, and what happens next.

## An example, from another company

A bicycle club had a problem with its list of members. This is the beginning of the report:

> **In short.** On 4 May, somebody with an old key card copied the paper list of 240 members. The card still works, so it has to be blocked today. The members should hear it from us before they hear it from others.
>
> **What to do.**
> - Block card 17 (owner: Sam, by: 2026-05-08)
> - Write to the members, two honest paragraphs (owner: Lena, by: 2026-05-11)

Count: 40 words, and you know everything that matters. Notice what it doesn't say: who it was.

## Your turn

**Part 1: the report.** Open [`report_a.md`](report_a.md), and write in place of every `FILLMEIN`. It's for Dana. Keep the five headings and the line that says that the company is made up. The grader can check a few things:

* at most **450 words** in all, and at most **90** under "In short"
* the two numbers from 10c: how many people were on the copied list, and how many different invoices were opened
* "What to do": at least 3 steps, and each ends like this: `(owner: Sam, by: 2026-05-08)`
* "What we don't know": at least 2 points
* none of these words, because Dana doesn't use them: SSH, IP, UTC, hash, port, 404, WEB01, REMOTE01, REC01
* no password, and no link that starts with `http`

**Part 2: the appendix.** Open [`appendix_a.md`](appendix_a.md). It's for Amir and for the next specialist. Technical words are welcome here:

* **Scope and method:** who allowed it, what you did, and what you didn't do
* **The evidence:** which files, what was changed or missing, how wrong the clocks were, and the hole
* **Timeline:** a table with the time in UTC, what happened, and the source. At least six of your eight events, in order. Also name the account and the address somewhere
* **Findings:** at least three of the risks of 10d, with their number (`R1`) and score
* **Fixes and proof:** at least three of the checks, with their number (`T1`) and your result

Lists start with `- `. To see how it looks, press `Ctrl+Shift+V` in VS Code. Save, and check from the main course folder: `py check.py 10e`.

> The grader sees numbers and headings. It can't see if your report is *good*. That's what part 3 is for.

**Part 3: the talk.** Meet your mentor, who plays Dana. Bring the report and nothing else. Talk for ten minutes, and answer the questions. Then your mentor stops being Dana, and you go through the report together. At the end, sign off on your PC:

```powershell
py mentor.py 10e
```

That's four things: can you explain why, is it right, did you stay within the paper, and could somebody act on it? "Not yet" is a normal result. You change the report, and do it again.

For a retake with fresh material: `case-b`, `report_b.md` and `appendix_b.md`.

## Before you show it to anybody
- [ ] Somebody who knows nothing about computers understands "In short".
- [ ] Every number is in 10c or 10d too.
- [ ] Every "probably" is marked as one, and nobody is accused.
- [ ] The first step can be done today, by somebody with a name.
- [ ] You read it aloud once, and repaired every sentence that made you stumble.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| it begins with "On 9 March we received 9 files" | that's your story, and not the client's | start with what happened to *them* |
| 700 words, and everything is important | you haven't chosen yet | move half of it to the appendix |
| the grader misses a number | it's written as a word, or it's another number | write digits: `1,234` and `1234` are both fine |
| the grader says that a step needs a person and a day | the end of the step has another form | `(owner: Sam, by: 2026-05-08)`, with the brackets |
| "What we don't know" is empty | nobody will believe the rest | the hole in the log, the time before the first line, the files that never came |

If you've been at this for more than six hours, stop and ask your mentor. That's information, and not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py 10e`.

## Explain it back
Why do you write down what you don't know, when the client pays you for answers?

<details><summary>One good answer</summary>Because they'll decide things with this page. If I hide a gap, they build on it, and it comes back as a surprise. If I name it, they can ask somebody, or be careful there. And they can trust the rest.</details>

## Stop point
✅ This is the end of the beginner path. You started with "what is a file?", and you've just explained a break-in to somebody who had to understand it.

Rest a bit. Then read [Your portfolio](../../../guide/PORTFOLIO.md): this report is probably the best piece in it.

## Optional challenge
Do the talk again with somebody who has never heard of computer security. Ask them afterwards: "What would you do first?" If they know it, it was a good talk. (Not graded.)

---
← [10d: risks, fixes and proof](../10d_risks_and_fixes/README.md) · Next: **[your portfolio →](../../../guide/PORTFOLIO.md)**, or an optional track from the [course list](../../README.md)
