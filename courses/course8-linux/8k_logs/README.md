# 8k: Reading a server's logs

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8k: reading a server's logs**

**Time:** 40–60 min · **Before you start:** [8j: scheduled tasks](../8j_scheduled_tasks/README.md)

**Ready?** Can you count the lines with a word, and find the most frequent one? If not, reread [8c](../8c_pipes/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8j: in which two places are the system's scheduled tasks?
   <details><summary>Answer</summary>In <code>/etc/crontab</code>, and in the folder <code>/etc/cron.d</code>.</details>
2. From 7j: why do servers write their logs in UTC?
   <details><summary>Answer</summary>Then the times of all computers fit together. For people, you calculate the local time.</details>
3. From 3j: which four questions does a good log line answer?
   <details><summary>Answer</summary>Who, what, when, and from where.</details>

## Why it matters
Every server on the internet gets hundreds of failed logins a day. That's the noise of the internet. Your job is to find the *one* line in it that isn't noise.

## You will be able to
- find the right log
- read a line of auth.log
- tell a noisy attacker from a successful one

## New words
- **[journal](../../course0-computerFoundations/GLOSSARY.md#journal)**: the log of systemd, that all services write to.

## The idea

**1. Two places.** Text files are in `/var/log`. And systemd keeps its own **journal**:

| Question | Command |
|---|---|
| Who logged in, or tried to? | `sudo less /var/log/auth.log` |
| What was installed? | `less /var/log/apt/history.log` |
| What does one service say? | `journalctl -u cron` |
| Only errors, since the last start | `journalctl -b -p err` |
| Since when? | `journalctl --since "1 hour ago"` |
| Live, while it happens | `journalctl -f` (`Ctrl+C` ends it) |

On newer systems, `auth.log` may be missing. Then it's all in the journal: `journalctl -t sudo`, for example.

**2. Reading a line.**

![A line of auth.log, cut into its parts: the time, the server, the program with its process number, the message, the account and the address](auth-line.svg)

In words: when (with `+00:00`, so in UTC), on which server, which program (and its PID), what happened, with which account, and from where. Those are 3j's four questions.

Three messages to know:

| Message | Means |
|---|---|
| `Failed password for ...` | somebody typed a wrong password. `invalid user`: this account doesn't even exist |
| `Accepted password for ...`, `Accepted publickey for ...` | **they're in**, with a password or with a key |
| `sudo: ... COMMAND=...` | somebody ran this command as root |

**3. Loud isn't dangerous.** You know it from 7g: the biggest number isn't the biggest problem. Turn the question around:

```mermaid
flowchart LR
    A["all lines with<br><b>Accepted</b>"] --> B{"address, time,<br>and way as always<br>for this person?"}
    B -->|"yes"| O["normal"]
    B -->|"no"| C["everything from this<br>address, and what the<br>account did afterwards"] --> D["incident (3k)"]
```

In words: begin with the few logins that worked, and not with the thousands that failed. Is one of them different from what's normal for this person? Then collect everything from that address, and read what the account did next.

## More examples

Optional: single lines from a made-up log of an office. Its people work from 192.0.2.40, and all times are UTC.

**1. A robot at the door.**

```
2026-03-10T04:12:07+00:00 office sshd[2210]: Failed password for invalid user oracle from 198.51.100.9 port 40112 ssh2
2026-03-10T04:12:09+00:00 office sshd[2213]: Failed password for invalid user test from 198.51.100.9 port 40150 ssh2
2026-03-10T04:12:11+00:00 office sshd[2216]: Failed password for invalid user admin from 198.51.100.9 port 40188 ssh2
```

`invalid user`, three times: these accounts don't exist here. Two seconds apart, and always another name. This is a program that goes through a list, and it does the same with thousands of other servers. It knows nothing about this office.

**2. What sudo writes.**

```
2026-03-10T09:31:44+00:00 office sudo: rosa : TTY=pts/0 ; PWD=/home/rosa ; USER=root ; COMMAND=/usr/bin/apt upgrade
```

Read it like this: `rosa` was in the folder `/home/rosa` (PWD), and ran `/usr/bin/apt upgrade` as `root` (USER). It's easy to mix up: `USER=root` isn't who typed it. The name after `sudo:` is.

**3. A key, and still a question.**

```
2026-03-11T13:05:50+00:00 office sshd[3344]: Accepted publickey for tim from 203.0.113.140 port 51800 ssh2: ED25519 SHA256:...
```

A key is much better than a password. But this isn't the office's address. Did Tim work from home? Then it's fine. Or was his laptop stolen? A key proves that somebody has the *key file* (6k). So "it was a key" doesn't end the check: address, time and way have to fit the person, all three.

**4. Now you.** Your boss reads the log of example 1 and says: "Block 198.51.100.9, and then we're safe!" What do you answer? And which search do you do first?

<details><summary>Answer</summary>

First `grep Accepted` with the address: did it get in? If there's no such line, it only knocked. You can block the address, and it does no harm. But tomorrow the next robot comes from another one, so it doesn't make you safe. What helps for good is to switch off passwords, and only allow keys. Then all this guessing leads nowhere (you do that in 8l).

</details>

## Try it

Make the practice folder. In Ubuntu:

```bash
cd ~/course/courses/course8-linux
python3 linux_lab.py start 8k
```

The last lines tell you where it is. Go there with the `cd` line that you see.

```bash
wc -l auth.log
head -3 auth.log
grep CRON auth.log | wc -l
grep -o "for .* from [0-9.]*" auth.log | head -3
grep -o "from [0-9.]*" auth.log | sort | uniq -c
```

**You should see** a day of the shop's server. `grep -o` shows only the part of the line that fits: here, `from` and an address (`[0-9.]*` means digits and dots). That's easier than counting spaces. The last line counts all addresses, whether they got in or not.

## Your turn

Omar says: *"The log of 9 December is so long. I think somebody was knocking on the door. But that's normal, right?"*

Find out if it was only knocking. Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8k`.

Then write three sentences to Omar, on paper or in a text file: what happened, how you know it, and what has to happen *now*. (Not graded. Compare with 3k.)

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `Permission denied` for the real auth.log | logs can hold secrets, so not everybody may read them | `sudo less`, on your own system |
| you stop at the address with the most failures | it's loud, and never got in | search for `Accepted` |
| the time doesn't fit the shop's opening hours | the log is in UTC | calculate the local time (7j) |

## Explain it back
A colleague shows you a chart: "9,000 failed logins, it's getting worse!" What do you ask?

<details><summary>One good answer</summary>Did one of them work? From where, for whom, and what did that account do next? And: are passwords still allowed at all? With keys only, those 9,000 don't matter.</details>

## Stop point
✅ Good place to stop, or carry on with [8l: your own SSH server](../8l_ssh_server/README.md).

## Optional challenge
On your own Ubuntu: `journalctl -t sudo --since today`. Everything that you did as root is there. Would you have remembered it all? (Not graded.)

---
← [8j: scheduled tasks](../8j_scheduled_tasks/README.md) · Next: **[8l: your own SSH server →](../8l_ssh_server/README.md)**
