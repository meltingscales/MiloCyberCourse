# 3k: When it goes wrong: incident response

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3k: when it goes wrong: incident response**

**Time:** 30–45 min · **Before you start:** [3j: logs: what happened?](../3j_logs/README.md)

**Ready?** Can you find a row of failed logins in a log? If not, reread [3j](../3j_logs/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3j: which four things should a log line tell you?
   <details><summary>Answer</summary>When, what, who, and from where.</details>
2. From 3h: you typed your password on a false website. What do you do first?
   <details><summary>Answer</summary>Report it right away, and change the password.</details>
3. From 0f: what do you do with an error message, before you try to fix anything?
   <details><summary>Answer</summary>Read all of it, and find out which kind of problem it is.</details>

## Why it matters
Nobody thinks clearly at the moment that everything goes wrong. A plan that was made on a quiet day does the thinking for you. You already work with procedures and checklists, and this is one of the best places for them.

## You will be able to
- put the steps of an incident in the right order
- decide what to do first
- write a timeline that others can use

## New words
- **[incident](../../course0-computerFoundations/GLOSSARY.md#incident)**: something that harms security, or is about to: a stolen account, malware, a lost laptop.
- **[incident response](../../course0-computerFoundations/GLOSSARY.md#incident-response)**: the planned way to deal with one.
- **[containment](../../course0-computerFoundations/GLOSSARY.md#containment)**: stopping it from getting worse.

## The idea

**1. Six steps.** You'll see slightly different names in different books, but the order is the same:

```mermaid
flowchart TD
    P["<b>1. prepare</b><br>phone list,<br>backups, practice"] --> D["<b>2. detect</b><br>something is<br>wrong: what?"] --> C["<b>3. contain</b><br>stop it from<br>spreading"] --> E["<b>4. remove<br>the cause</b><br>malware, extra<br>accounts, the hole"] --> R["<b>5. recover</b><br>restore, and<br>back to work"] --> L["<b>6. learn</b><br>what do we<br>change?"]
    L --> P
```

In words: prepare before anything happens. When something does, find out what it is, stop it from spreading, remove the cause, get back to work, and learn from it. What you learn makes you better prepared for next time.

It's like a kitchen fire. First you turn off the gas (contain). You don't start by painting the wall (recover), and you talk about the frying pan (learn) when everybody is safe.

Two mistakes happen again and again:
* **Recovering before the cause is gone.** You restore the files, the hole is still open, and next week it happens again.
* **Skipping the last step**, because everybody is tired and glad that it's over.

**2. While you work:**
* **Report early.** "I'm not sure, but..." at 09:14 is worth more than certainty at 17:00.
* **Take it off the network, but don't wipe it.** Unplug the cable, or turn off the Wi-Fi. The computer itself holds **evidence**: what ran, what was opened, how they got in. Turning it off or reinstalling it destroys some of that.
* **Write everything down, with the time.** Who saw what, who did what. In two days nobody remembers whether it was ten or eleven o'clock.
* **Facts, no blame.** "09:06 Mia opened the link", not "Mia was careless". If reporting gets people punished, the next one won't report.
* **Know who decides.** Can you take the webshop offline by yourself? Who talks to customers? In many countries the law also says that you must report a leak of personal data within days. A plan has those names and numbers in it, *on paper*: the file server may be what's broken.

**3. A timeline** is the heart of the report: one line per event, with the time and only what you know for sure. You'll make one in the project (3m).

## Try it

Read **[`incident.txt`](incident.txt)**: one morning at a company where things went *well*. Put a finger on each line, and say which of the six steps it is.

Then ask yourself: what would have happened if Mia had waited until the afternoon?

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 3k`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| wiping the PC right away | the evidence is gone, and you don't know how they got in | contain first, look, then clean |
| fixing it alone and in silence | others may have the same problem right now | report early, even if you're not sure |
| "it's solved" after the restore | the cause may still be there | how did they get in, and is that closed? |

## Explain it back
Why does "contain" come before "remove the cause"?

<details><summary>One good answer</summary>Finding and removing the cause takes time. As long as it isn't contained, it keeps spreading, and there's more to clean up every minute.</details>

## Stop point
✅ Good place to stop, or carry on with [3l: the law and the rules](../3l_law_and_ethics/README.md).

## Optional challenge
Make a plan for "my phone is lost or stolen". Which three things do you do first, on which device, and which numbers do you need? Print it. (Not graded.)

---
← [3j: logs: what happened?](../3j_logs/README.md) · Next: **[3l: the law and the rules →](../3l_law_and_ethics/README.md)**
