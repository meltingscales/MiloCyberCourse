# course10: Capstone, a whole assignment

[README](../../README.md) › [Courses](../README.md) › **course10: the capstone**

A capstone is the last stone on top of a building. In a course, it's a piece of work that needs everything below it.

You're a junior at **Northgate Review**, a small (made-up) company that helps other companies after something went wrong. Your first client is **Juniper Vets**, a clinic for animals. A stranger phoned one of its clients and knew far too much. What happened, how bad is it, and what has to be done first?

Nobody tells you which lesson to use. The material is what you'd get in real life: useful, incomplete, and not always right. You have two weeks in the story, and as long as you like in real life.

**Before you start:** [course9](../course9-dataAutomation/README.md), and with it the whole beginner path. There are no new tools here.
**Total time:** about 7–12 hours, in at least five sittings.
**With your mentor:** the talk and the sign-off, at the end of 10e.

```mermaid
flowchart LR
    A["<b>10a</b><br>the assignment:<br>what may I do,<br>what's missing?"] --> B["<b>10b</b><br>the evidence:<br>can I trust it?"] --> C["<b>10c</b><br>what happened,<br>and when?"] --> D["<b>10d</b><br>risks, fixes,<br>and proof"] --> E["<b>10e</b><br>the report<br>and the talk"]
    C -.->|"something doesn't fit"| B
```

In words: first you find out what you may do. Then you check if the evidence can be trusted, and only then you look for what happened. After that, you decide what comes first and check if the fixes work. At the end you tell it, on paper and out loud. Going back a step is normal: a good investigator does it all the time.

| # | Lesson | What you deliver | Time |
|---|--------|------------------|------|
| 10a | [The assignment](10a_assignment/README.md) | what's allowed, and a list of questions for the client | 60–90 min |
| 10b | [Checking the evidence](10b_evidence/README.md) | a list of files that you can trust, clocks, a hole, six old claims | 75–120 min |
| 10c | [What happened?](10c_what_happened/README.md) | counts, and a timeline in UTC | 90–150 min |
| 10d | [Risks, fixes and proof](10d_risks_and_fixes/README.md) | a list of risks in order, and a judgment on every fix | 60–100 min |
| 10e | [The report and the talk](10e_report_and_talk/README.md) | one page for the owner, an appendix, ten minutes out loud | 120–200 min |

## How it works

* **All of it is made up**, and it happens on your own PC. Nothing here is a real company, and there's no real system to test. Never try any of this on a real website without written permission (3l).
* **The material** is in [`case-a`](case-a/): the client's papers, a folder `evidence`, and more for later.
* **Your work** goes into the files next to each lesson. Those that end in `_a` belong to case A.
* **Case B** is another company, a bit smaller, with other answers: [`case-b`](case-b/). It's for a retake, or for fun. A part counts as passed when either version is right, and the B files may stay empty.
* **Use what you like**: a spreadsheet, the terminal, your own Python from course9, or all three. The grader looks at results.
* **Look things up.** Your old lessons and the [Glossary](../course0-computerFoundations/GLOSSARY.md) are allowed. That's how everybody works. Hints stop after the second one here, as in every assessment.
* Check a part from the main course folder: `py check.py 10a`.

> **Two rules for the evidence.** Look at it as much as you like, but never save it. And when you want to change something (sort it, delete columns), make a copy first, outside the folder `case-a`.
> Did it happen anyway? In GitHub Desktop: right-click the file, **Discard changes**.

**After this course:** the beginner path is finished. Put your best pieces in your [portfolio](../../guide/PORTFOLIO.md), and choose an optional track from the [course list](../README.md).

## Connects to

* **[course3](../course3-securityFoundations/README.md):** 3l's scope is 10a. 3b's risk score is 10d, now with a guide and with evidence. 3k's order is behind every step in the plan.
* **[course6](../course6-git/README.md):** 6j's leaked secret is lying in one of the files again.
* **[course7](../course7-practicalSecurity/README.md):** hashes and a baseline (7e), patterns in logins (7g), versions (7i), clocks (7j). 7k was the same kind of work with somebody holding your hand.
* **[course8](../course8-linux/README.md):** 8k's log of a server, and 8l's settings of SSH.
* **[course9](../course9-dataAutomation/README.md):** 9c and 9d count what's in the logs. Your own programs from there save you an hour here.
* **[trackG (SQL)](../trackG-sql/README.md):** G10 joins logins to accounts, which is another way to do a part of 10c.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
