# 8n: Project: somebody was on the server

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8n: project: somebody was on the server**

**Time:** 75–120 min · **Before you start:** [8m: making a server safer](../8m_hardening/README.md)

**Ready?** Can you find a login in `auth.log` that isn't normal? If not, reread [8k](../8k_logs/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8m: what's the order when you change a server?
   <details><summary>Answer</summary>A backup, one change, a test, then the next one.</details>
2. From 3k: what are the first two things in an incident?
   <details><summary>Answer</summary>Contain it, so it doesn't get worse. And secure the evidence.</details>
3. From 8j: where can a program hide so it always comes back?
   <details><summary>Answer</summary>In the scheduled tasks, the services and the timers.</details>

## Why it matters
In 7k you had mails and logs, in 6l a history. Here you have a whole server. An attacker who gets in once, builds ways to come back. Finding *one* of them isn't enough.

## You will be able to
- follow an attacker through a server
- find the ways back in, and close them
- write a report that others can use

## The idea

> 🎫 **From Omar, 12 December, 08:20:** "Mia's account was logged in last night, and Mia was asleep. I took the server off the network, and made a copy of the disk. Can you find out what happened?"

Omar did the right thing: first **contain** (off the network), then **secure the evidence** (a copy). You work on the copy.

```mermaid
flowchart LR
    A["<b>1. how did they<br>get in?</b><br>auth.log"] --> B["<b>2. what did<br>they do?</b><br>the minutes after"] --> C["<b>3. how do they<br>come back?</b><br>accounts, keys, tasks"] --> D["<b>4. close it</b><br>all of it"] --> E["<b>5. report</b><br>and what's still open"]
```

In words: find the login, read what came after it, look for every way back, close them all, and write it down.

**The ways back.** You know all of these places:

| Place | What would be strange? |
|---|---|
| `etc/passwd` | an account that nobody knows, or a second one with the number 0 (8e) |
| `etc/group` | somebody in `sudo` who doesn't need it |
| `home/*/.ssh/authorized_keys` | a key that isn't from that person (8l) |
| `etc/cron.d` | a task that downloads something (8j) |
| services, programs in odd places | 8g, 8i |

The log often gives you the names. But an attacker with root can also *change* logs. So look at the places, even if the log says nothing.

**On a real server** you'd do one more thing: install it again. Somebody was root there. You found the ways back that you know. Can you be sure that there isn't another one? What you find out here is still worth a lot: it tells you which backup is clean, and which hole to close before the new server goes online.

## Try it

In Ubuntu: `cd ~/course/courses/course8-linux`, `python3 linux_lab.py start 8n`, and go there with the `cd` line that you see.

```bash
ls etc home var/log
wc -l var/log/auth.log
grep Accepted var/log/auth.log
```

**You should see** a small server, a log of one day, and a handful of logins that worked.

## Your turn

**Part 1: investigate.** Answer q1 to q9. Don't change anything yet.

**Part 2: repair.** Close every way back, and also the hole that they came in through. Then look at who has sudo: Mia's own notes, in `home/mia/todo.txt`, help you there. Omar's key and the nightly backup have to go on working. **Never touch the log.**

**Check the folder** as often as you like, from inside it: `../check`. When everything has an `x`, you get a code.

**Part 3: think.** The last questions. Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8n`.

**For your portfolio (not graded).** In the repository that you made in 6l, write `server-investigation.md`, one page:

> * **Summary:** three sentences for Ruth, the director, without technical words
> * **Timeline:** the time (UTC and local), what happened, and which line or file shows it
> * **Ways back in** that you found, and how you closed them
> * **What we don't know:** did they copy anything? How did they know Mia's name?
> * **What has to change,** in order of importance

The company and the addresses are made up, so you can show it to anybody. Commit it in steps. **Bring it to your mentor.**

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| you found the strange account, and stopped | there's more | go through the whole table |
| you deleted the lines of the attacker in the log | that was the evidence | `python3 linux_lab.py again 8n` |
| Omar can't log in any more | you removed both keys | one line per key: look at the comment at the end |

## Explain it back
Mia feels guilty: "It was my password." What do you say?

<details><summary>One good answer</summary>The password was guessed, and that was possible because the server accepted passwords at all, and because an account that only changes prices had sudo. Those are mistakes of the system, and we repair them. And it's good that it was noticed the next morning.</details>

## Stop point
✅ Good place to stop, or carry on with [8o: the assessment](../8o_assessment/README.md).

## Optional challenge
Write a script that prints the most important places for the next investigation: users with number 0, members of sudo, files in `etc/cron.d`, and all `authorized_keys`. (Not graded.)

---
← [8m: making a server safer](../8m_hardening/README.md) · Next: **[8o: the assessment →](../8o_assessment/README.md)**
