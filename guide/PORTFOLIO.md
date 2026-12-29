# Your portfolio: showing what you can do

[README](../README.md) › [Start here](START-HERE.md) › **Your portfolio**

A **portfolio** is a small collection of your best work that you can show to somebody: for a job, an internship, a school, or a club. A certificate says that you passed an exam. A portfolio shows how you think.

You already have most of it. This page helps you to choose, clean up and present it. **When:** after your first project, or at the end. Three good pieces are better than ten.

```mermaid
flowchart LR
    C["<b>choose</b><br>3 to 5 pieces"] --> K["<b>clean</b><br>no secrets,<br>no real people"] --> S["<b>show</b><br>one public<br>repository"] --> T["<b>talk</b><br>two minutes<br>for each piece"]
```

In words: first choose a few pieces, then clean them, then put them in one public repository, and at last practice talking about them.

## What you already have

| Piece | From | It shows that you can |
|---|---|---|
| Network diagnosis: a short report about one ticket | [2j](../courses/course2-networks/2j_diagnosis/README.md) | find a problem step by step |
| Security review of a bicycle shop, one page | [3m](../courses/course3-securityFoundations/3m_security_review/README.md) | explain risks to an owner |
| Investigation in the history of a webshop | [6l](../courses/course6-git/6l_project/README.md) | use Git to find out who changed what |
| The wrong bank account: report and timeline | [7k](../courses/course7-practicalSecurity/7k_project/README.md) | put logs and mails together |
| Investigation of a server | [8n](../courses/course8-linux/8n_project/README.md) | find your way around Linux |
| What I repaired on a server, and how I know (see [below](#a-piece-to-add-what-i-repaired)) | [8m](../courses/course8-linux/8m_hardening/README.md) | make a system safer, and prove it |
| Reports from logs with PowerShell | [F5](../courses/trackF-powershell/F5_report/README.md), [F6](../courses/trackF-powershell/F6_logs/README.md) (optional track) | automate boring work on Windows |
| A monthly security report made by a Python program | [9n](../courses/course9-dataAutomation/9n_monthly_report/README.md) (course9) | write a program that others can use |
| A website with holes, repaired | [D10](../courses/trackD-webSecurity/D10_shop/README.md) (trackD, an optional track) | read and repair somebody else's code |
| A 3D world of blocks, without a game engine | [L16](../courses/trackL-gamesAndGraphics/L16_milocraft/README.md) (trackL, an optional track) | put many small, tested parts together into one program |
| **The capstone**: a whole case, with a report and an appendix | [course10](../courses/course10-capstone/README.md) | do all of it, from the scope to the talk |

A good first choice: the capstone, one with a program in it, and one that you enjoyed.

## A piece to add: what I repaired

In 8m you made a server safer. Nobody sees that, unless you write it down. Write `server-remediation.md`, half a page to one page:

```markdown
# Making an old server safer

*Practice with a made-up server from a course. No real company.*

**The question:** what was wrong, what did I change, and how do I know that it worked?

| What I found | Why it matters | What I changed | How I checked it |
|---|---|---|---|
| ... | ... | ... | ... |

**What I left as it was, and why:** ...

**What I'd do next:** ...
```

Three or four rows are enough. The last column is the one that people remember: not "I changed the setting", but "I tried again, and it was refused". (Not graded.)

## Clean it before you show it

A public repository can be read by everybody, forever: [6j](../courses/course6-git/6j_secrets/README.md) showed you why "I'll delete it later" doesn't work. Before each piece:

- [ ] **No secrets**: no passwords, keys, codes or tokens, not even old ones. Also look in pictures.
- [ ] **No real people**: no names, addresses or numbers of friends, family or clients. The companies of this course are made up, so you may show them. A real company is only for its own eyes, unless its owner says yes in writing.
- [ ] **Nothing of your own computer** that nobody needs: your address, the name of your account, a list of your programs.
- [ ] **It says what it is.** One line at the top: *"An exercise with made-up data."*
- [ ] **It's yours.** Copy your own texts and programs, and not the pages or exercise files of this course. If somebody or an AI helped you, say so in one line.
- [ ] Somebody who doesn't know the course understands the first paragraph.

Look at it once more on github.com, without logging in (a private window of your browser). That's what others see.

## Where to put it

Use the repository that you made in 6l, or make a new public one called `portfolio`:

```text
portfolio/
  README.md                      who you are, and a list with one line for each piece
  capstone/report.md
  capstone/appendix.md
  git-investigation/webshop-investigation.md
  log-report/README.md           what the program does, and how to run it
  log-report/report.py
```

The `README.md` is the front door. Two sentences about you, then the list. For each piece: what was the question, what did you do, what came out?

> **[A stranger in the clinic](https://example.com/)**: a made-up clinic, three logs with different clocks, and a report of one page for the owner. *Python, Linux logs, writing.*

Don't write down more about yourself than you'd tell a stranger on a train.

## Honest words

| Not like this | But like this |
|---|---|
| "I investigated a breach at a veterinary clinic." | "I investigated a made-up case, with logs from a course." |
| "Expert in Python and network security" | "I write small Python programs that read logs and make reports." |
| "I found several critical vulnerabilities." | "In a practice website, I found and repaired five holes. For each one, I show the test." |
| "Experienced with incident response" | "I've worked through three practice incidents, from the first call to the report." |

The honest version is stronger. It says exactly what you can do, and it holds up when somebody asks.

## Talking about it

In an interview, somebody will point at a piece and say: "Tell me about this one." Take two minutes, in this order:

1. **The question:** "A client of a clinic got a strange call, and the owner wanted to know what had happened."
2. **What was hard:** "The clocks of the three servers didn't agree."
3. **What you did, and why:** one decision, not every step.
4. **What came out,** and what you still don't know.
5. **What you'd do differently today.** There's always something, and people like to hear it.

Practice it out loud with your mentor. Then let them ask "how do you know?" three times. If you don't know something, say so, and say how you'd find out.

---
Back to the [README](../README.md) · [Start here](START-HERE.md) · [the course list](../courses/README.md)
