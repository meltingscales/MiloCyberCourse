# 3j: Logs: what happened?

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3j: logs: what happened?**

**Time:** 30–45 min · **Before you start:** [3i: updates and backups](../3i_patches_and_backups/README.md)

**Ready?** Can you read an error message from the last line up? If not, reread [0f](../../course0-computerFoundations/0f_reading_errors/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3i: why should at least one backup be disconnected?
   <details><summary>Answer</summary>Ransomware encrypts everything that it can reach, also a connected backup disk.</details>
2. From 3e: what does authentication mean?
   <details><summary>Answer</summary>Proving who you are.</details>
3. From 2b: is <code>10.20.5.31</code> a private or a public address?
   <details><summary>Answer</summary>Private: it starts with 10.</details>

## Why it matters
When somebody asks "were we hacked, and what did they take?", the log is the only witness. Reading logs is a large part of a first job in security.

## You will be able to
- find who, what, when and from where in a log
- tell a typo from an attack by the pattern
- say what makes a log useful, and what doesn't belong in it

## New words
- **[log file](../../course0-computerFoundations/GLOSSARY.md#log-file)**: a list of what happened, line by line, with the time.
- **[event](../../course0-computerFoundations/GLOSSARY.md#event)**: one thing that happened: one line in a log.

## The idea

**1. A log answers four questions.** A program writes a line for every **event**. A good line says:

```
2026-11-03 08:01:12  login ok      user=mia    from=10.20.5.31
└── when ─────────┘  └── what ──┘  └── who ─┘  └── from where ─┘
```

In words: *when* it happened, *what* happened, *who* did it, and *from where*.

"Who" is the **account**, not the person. If somebody stole Mia's password, the log still says `mia`. That's why everybody needs their own account: when twelve people share one, the log can't tell you who it was.

**2. One line says little, the pattern says a lot.** Compare these two:

| What you see | What it probably is |
|---|---|
| one failed login, then a good one 12 seconds later, from an office PC at 08:03 | a typo |
| six failed logins in half a minute, from an unknown address, at 22:47 | somebody is guessing |
| ...and then a good one | **somebody guessed right** |

So ask: how many, how fast, from where, at what time, and *what happened next*? The line after the failures is the important one.

```mermaid
flowchart LR
    F["many failed<br>logins"] --> O["login ok"] --> N["new account<br>made"] --> R["files read"] --> C["log cleared"]
```

In words: this is what a break-in often looks like in a log. Someone guesses, gets in, makes a second account to be able to come back, takes what they want, and wipes the traces.

To see what's strange, you have to know what's normal. That's why people who read logs also look at quiet days.

**3. Keep logs somewhere else.** Whoever gets in can also delete the log. So companies send every line right away to *another* computer, where the attacker isn't. They also keep them for months, because many break-ins are found late. And all clocks have to be right, or the lines of two computers can't be put in order.

**4. Some things don't belong in a log:** passwords, card numbers, private messages. Many people can read a log, so it would become a leak by itself.

## More examples

Some more lines to read, all made up. Office PCs here have addresses that start with 10.7.2. Optional.

**1. What a line doesn't say.**

```text
2026-09-14 13:22:50  file deleted  user=eva    from=10.7.2.18   file=draft-v1.docx
```

When, what, who, from where: it's all there. But it doesn't say *why*. And it doesn't say that Eva did it, only her account, at one PC in the office. Write "the account eva deleted draft-v1.docx", and ask her about the rest.

**2. Many failures, no attack.**

```text
2026-09-15 01:00:00  login failed  user=copyjob  from=10.7.2.5
2026-09-15 01:15:00  login failed  user=copyjob  from=10.7.2.5
2026-09-15 01:30:00  login failed  user=copyjob  from=10.7.2.5
2026-09-15 01:45:00  login failed  user=copyjob  from=10.7.2.5
```

Exactly every 15 minutes, always the same account, from inside. A guesser is faster than that. This looks like a *program* that still has an old password, because somebody changed it yesterday. It isn't an attack, but it still needs a repair: that program copies nothing right now.

**3. Two clocks.** The door says that Eva came in at 08:02. The PC says:

```text
2026-09-16 09:06:10  login ok      user=eva    from=10.7.2.18
```

A whole hour between the door and the desk? Then you find out that the PC's clock is one hour fast. So the login was really at 08:06, four minutes after the door. Check the clocks before you invent a story.

**4. Now you.** It's Monday. You find this line of yesterday, a Sunday. No failed logins before it. Is it an attack? What do you look up?

```text
2026-09-20 07:55:02  login ok      user=ravi   from=10.7.2.33
```

<details><summary>Answer</summary>

You can't tell yet. It's from an office PC, so somebody was inside, or a program logged in by itself. Look at earlier Sundays: if this line is there every week, it's normal. Look at the door's log, look at what the account did next, and ask Ravi. "Strange" always means "different from normal", so first find out what normal is.

</details>

## Try it

Windows keeps logs too. Press the Windows key, type **Event Viewer** and open it. Go to **Windows Logs → System**, and click on a few lines. Can you find when, what, and which program?

You'll see red "errors" there. Every healthy PC has some, so don't worry about them. (And if somebody ever calls you to show you these errors as proof of a virus: that's a well-known scam. Hang up.)

Then read **[`log.txt`](log.txt)**, from top to bottom. Tell yourself the story of that day before you look at the questions.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 3j`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| jumping on the first failed login | people make typos all day | look for how many, how fast, and what comes next |
| stopping at "login ok" | that's where the attack begins | read on: what did the account do? |
| "Tom did it" | it was Tom's *account* | check the address and the time, and ask Tom |

## Explain it back
Why is a successful login sometimes more alarming than a hundred failed ones?

<details><summary>One good answer</summary>The failed ones didn't get in. One that works, right after many failures or from a strange address, means that somebody may be inside now.</details>

## Stop point
✅ Good place to stop, or carry on with [3k: when it goes wrong: incident response](../3k_incident_response/README.md).

## Optional challenge
If you've done [trackF](../../trackF-powershell/README.md) or [trackG](../../trackG-sql/README.md): F6 and G10 let a script or a query find this same pattern in a much longer log. (Not graded.)

---
← [3i: updates and backups](../3i_patches_and_backups/README.md) · Next: **[3k: when it goes wrong: incident response →](../3k_incident_response/README.md)**
