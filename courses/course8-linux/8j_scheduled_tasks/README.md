# 8j: Scheduled tasks

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8j: scheduled tasks**

**Time:** 30–45 min · **Before you start:** [8i: services and ports](../8i_services/README.md)

**Ready?** Can you make a script executable, and run it? If not, reread [8h](../8h_variables_and_scripts/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8i: what's the difference between <code>start</code> and <code>enable</code>?
   <details><summary>Answer</summary>Start is now. Enable is at every start of the computer.</details>
2. From 3i: why isn't one backup from last year enough?
   <details><summary>Answer</summary>Everything since then would be lost. It has to happen regularly, by itself.</details>
3. From 8c: what does <code>&gt;&gt;</code> do?
   <details><summary>Answer</summary>It adds the output at the end of a file. <code>&gt;</code> replaces the file.</details>

## Why it matters
Backups, reports, cleaning up: at night, a server does what nobody wants to do by hand. Attackers use the same tool, so their program comes back every five minutes.

## You will be able to
- read a line of a crontab
- let a script run every night
- find a task that doesn't belong there

## New words
- **[cron](../../course0-computerFoundations/GLOSSARY.md#cron)**: the service that starts commands at fixed times. Its list is a crontab.

## The idea

**1. Five fields and a command.** The service `cron` looks at its lists every minute:

![A crontab line, 15 22 star star 5, followed by a command. The five fields are the minute, the hour, the day of the month, the month and the day of the week](cron.svg)

In words: minute, hour, day of the month, month, day of the week (0 or 7 is Sunday, 1 is Monday). A `*` means "every". So this line runs on Fridays at 22:15.

| Line | When |
|---|---|
| `0 6 * * *` | every day at 06:00 |
| `30 8 1 * *` | on the 1st of every month, at 08:30 |
| `*/10 * * * *` | every 10 minutes |

The mistake that everybody makes once: **the minute comes first.** `6 0` is six minutes past midnight.

**2. Your own list.** `crontab -e` opens it in an editor, `crontab -l` shows it. Two things to know:

* cron doesn't start in your folder, and has a short PATH. So write the **whole path**: `/home/kim/bin/report.sh`.
* Nobody sees the output. Let the script write to a file, so you know if it worked.

The lists of the *system* are in `/etc/crontab` and in the folder `/etc/cron.d`. They have one more field: the **user** who runs it, before the command.

**3. The wrong kind of regular.** You stop a strange process, and it's back in five minutes (8g). Then something starts it again. After a break-in, always look at all the places:

```mermaid
flowchart TD
    Q["it comes back.<br>Who starts it?"] --> A["crontab -l<br><i>for every user</i>"] & B["/etc/crontab<br>/etc/cron.d"] & C["services<br><i>systemctl</i>"] & D["systemctl<br>list-timers"]
```

In words: the lists of the users, the lists of the system, the services, and systemd's own timers, which are a newer way to do the same. A line that downloads something and runs it as root is nearly always wrong.

## More examples

More lines to translate, in both directions. You can skip these if the five fields are clear.

**1. From the line to a sentence.** Say the fields out loud, from left to right.

| Line | In words |
|---|---|
| `5 14 * * 2` | minute 5, hour 14, any day, any month, day 2: Tuesdays at 14:05 |
| `0 7 15 6 *` | minute 0, hour 7, on the 15th, in month 6: once a year, on 15 June at 07:00 |
| `0 */6 * * *` | minute 0 of every 6th hour: at 00:00, 06:00, 12:00 and 18:00 |

**2. The star that was too much.** Tim wants a report every day at seven, and writes `* 7 * * *`. The next morning, there are **60** mails. The first star means *every* minute, as long as the hour is 7: 07:00, 07:01, 07:02 and so on until 07:59. He needs `0 7 * * *`. If you know the hour, the minute is never a star.

**3. It works by hand, and cron does nothing.** Rosa's script has the line `cp menu.txt backup/`. She goes to the folder, starts it, and all is well. Her line in the crontab is right too, and in the morning there's no copy. cron doesn't start in her folder, so there's no `menu.txt` where it looks. That's the current folder again (1b, 4d). With whole paths it works from everywhere:

```
cp /home/rosa/kitchen/menu.txt /home/rosa/kitchen/backup/
```

**4. Now you.** This line is in a file in `/etc/cron.d`. (Made up.) When does it run, as whom, and what do you ask about it?

```
30 1 * * 6 root /home/tim/bin/tidy.sh
```

<details><summary>Answer</summary>

Every Saturday at 01:30, as root. (Here the sixth field is the user.)

The question: why does root run a script that's in Tim's home folder? Tim can change that file whenever he likes, and so can anybody who gets into Tim's account. On Saturday, root does what's in it. A script for root belongs in a folder that only root can change. Tim doesn't have to be a bad person for this to be a problem.

</details>

## Try it

```bash
crontab -l
cat /etc/crontab
ls /etc/cron.d
systemctl list-timers
```

**You should see** `no crontab for ...` (you don't have one yet), and then the lists of the system. On the last one: when does Ubuntu look for updates? (`q` to leave.)

## Your turn

1. In Ubuntu: `cd ~/course/courses/course8-linux`, `python3 linux_lab.py start 8j`, and go there with the `cd` line that you see. There's a script, `disk-note.sh`: it writes in a log how full the disk is.
2. Run it by hand first. What's in `disk.log`?
3. Let it run **every night at 03:45**. (`crontab -e`. The first time, it asks for an editor: choose nano.)
4. `server-crontab.txt` is the list of the shop's server. One line there isn't from Omar. Answer q1 to q5.

**Check the folder** as often as you like, from inside it: `./check`. When everything has an `x`, you get a code.

Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8j`.

Afterwards, take your line out again with `crontab -e`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `bad hour`, or `bad minute` | minute and hour are swapped, or a number is too big | minute first, then hour |
| it works by hand, and not in cron | a relative path, or a variable that only your shell knows | whole paths, and set variables in the script |
| it never ran on your PC | WSL only runs while a window uses it | on a real server that isn't a problem |

## Explain it back
Why is a scheduled task a good hiding place for an attacker?

<details><summary>One good answer</summary>It's normal that there are some, few people look at them, and it starts the program again and again, also after a restart. So removing the program alone doesn't help.</details>

## Stop point
✅ Good place to stop, or carry on with [8k: reading a server's logs](../8k_logs/README.md).

## Optional challenge
Write the line for: every working day (Monday to Friday) at 07:55. (The website [crontab.guru](https://crontab.guru/) explains any line.) (Not graded.)

---
← [8i: services and ports](../8i_services/README.md) · Next: **[8k: reading a server's logs →](../8k_logs/README.md)**
