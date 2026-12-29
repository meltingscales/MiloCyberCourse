# 8m: Making a server safer

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8m: making a server safer**

**Time:** 45–70 min · **Before you start:** [8l: your own SSH server](../8l_ssh_server/README.md)

**Ready?** Can you read `/etc/passwd` and `/etc/group`? If not, reread [8e](../8e_users_and_sudo/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8l: why should root not log in directly?
   <details><summary>Answer</summary>Everybody knows that name, and the log couldn't say which person it was.</details>
2. From 3d: what is defense in depth?
   <details><summary>Answer</summary>Several layers. If one fails, the next one still holds.</details>
3. From 8i: what does <code>0.0.0.0</code> in front of a port mean?
   <details><summary>Answer</summary>It listens on every address: everybody who can reach the computer can reach the port.</details>

## Why it matters
Most break-ins don't need a genius. They use an old account, an open port, or a file that everybody can change. Looking for those things takes an afternoon. It's called **hardening**, and you know every piece of it already.

## You will be able to
- check a server with a list of questions
- find files that everybody can change
- change one thing at a time, and test it

## New words
- **[hardening](../../course0-computerFoundations/GLOSSARY.md#hardening)**: making a system safer by closing what nobody needs.

## The idea

**1. Fewer doors, better locks, a good alarm.** Hardening doesn't make a break-in impossible. It takes away the easy ways, and makes the rest slower and louder. (3d again: layers.)

```mermaid
flowchart LR
    A["<b>doors</b><br>ports, services"] --> B["<b>keys</b><br>accounts, sudo, SSH"] --> C["<b>rooms</b><br>permissions, secrets"] --> D["<b>repairs</b><br>updates"] --> E["<b>alarm</b><br>logs, baseline, backup"]
```

In words: who can come near, who may come in, what they can reach inside, whether known holes are closed, and whether you'd notice it.

**2. The list of questions.**

| Question | Look with | Lesson |
|---|---|---|
| Which ports are open? Who needs them? | `sudo ss -tlnp` | 8i |
| Who can log in? Are they all still here? | `/etc/passwd` | 8e |
| Who has sudo? | the line `sudo` in `/etc/group` | 8e |
| Does SSH take passwords? Root? | `/etc/ssh/sshd_config` | 8l |
| What can *everybody* change? | `find . -type f -perm -o=w` | 8d |
| What runs by itself, as root? Who can change it? | `/etc/cron.d`, services | 8j |
| Are secrets or copies lying around? | `/var/www`, `/tmp`, old backups | 6j |
| Are updates waiting? | `apt list --upgradable` | 8f |

`find . -type f -perm -o=w` is new: files (`f`) from here down, where the others (`o`) have the `w`.

**3. The order.** A server that's safe and doesn't work isn't a success.

1. A **backup** first, or Git for your settings (course6).
2. **One** change. Then test. Then the next one.
3. Write down what you changed, and why.
4. At the end, make a **baseline** (7e): the list of ports, users and hashes from a good day. Next month you compare.

## More examples

Another server, another list: the one in the office kitchen. These cases are made up, and reading them is optional.

**1. One open port, four questions.** `sudo ss -tlnp` shows `0.0.0.0:631`, with the program `cupsd`.

| Question | Answer |
|---|---|
| What is it? | the service for printers |
| Who can reach it? | everybody who can reach this computer (`0.0.0.0`) |
| Who needs it? | nobody. The printer moved to another room last year |
| So? | `sudo systemctl disable --now cups`, and write it down |

It isn't a *bad* program, and it had no known hole. It's a door that nobody uses. That's reason enough.

**2. The `find` command from part 2, with a result.**

```
$ find . -type f -perm -o=w
./etc/menu.conf
$ ls -l etc/menu.conf
-rw-rw-rw- 1 nina kitchen 2 Mar 10 09:12 etc/menu.conf
```

Everybody can change the settings of the menu program. The smallest repair that solves it is `chmod o-w etc/menu.conf`. Then run the same `find` again. It prints nothing now, and *that's* your test. (`chmod 600` would also make it silent, but perhaps the program can't read its own file then.)

**3. One change, one test.** Nina switches off the printer service, changes the SSH settings, and removes an old account. She does it all at once, and then restarts. The menu doesn't open any more. Which of the three was it? She has to undo all of them to find out. With a test after each one, she'd know: the old account was the one that the menu program ran under. The backup of `/etc` from this morning saves her day.

**4. Now you.** You have time for *one* of these before the weekend. Which one do you choose, and what do you say about the other two?

* A: an update for a drawing program, no security update.
* B: the web server has a hole that attackers are using right now. The repaired version is there since Tuesday.
* C: the file `/var/www/menu.html` could be read by everybody.

<details><summary>Answer</summary>

B. Everybody on the internet can reach a web server, and attackers already know how to use the hole (7i). The repair takes a few minutes: a backup, `apt update`, `apt upgrade`, and a look if the website still works.

A can wait for the normal round of updates. C isn't a problem at all: it's a web page, and everybody *should* read it. Not every line in a long list of findings needs a repair. Saying "this one is fine, because ..." is part of the job, too.

</details>

## Try it

On your own Ubuntu, only looking:

```bash
sudo ss -tlnp
grep sudo /etc/group
sudo find /etc /opt /srv -type f -perm -o=w
```

**You should see** a few open ports (or none), only yourself behind `sudo`, and nothing at all from the last command. That's how it should be: a fresh Ubuntu is quite tidy. Servers get untidy over the years.

## Your turn

**Tidy up the shop's old server.** You work on a copy of its disk: the folder `server` stands for `/`.

1. In Ubuntu: `cd ~/course/courses/course8-linux`, `python3 linux_lab.py start 8m`, and go there with the `cd` line that you see. One folder up is `listening.txt`: the open ports. Answer q1 to q3.
2. Go through the list in part 2, and repair what you find. You don't need sudo: these files are yours. What Omar tells you:
   * Sam left the company. **I** still need sudo.
   * All of us have an SSH key. Nobody needs passwords there, and nobody logs in as root.
   * `backup-job` is an account for a program.
   * The backup has to go on running every night.
   * The database settings are only for the owner and the group.
   * Whatever you find on the website that doesn't belong there: move it to `var/backups`, don't delete it.

**Check the folder** as often as you like, from inside it: `../check`. When everything has an `x`, you get a code.

Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8m`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| you repair everything at once, and then something doesn't work | you don't know which change it was | one change, one test |
| Omar has no sudo any more | you deleted the whole line | only take out the name that has to go. If you lose the last sudo account of a real server, that's a bad day |
| `grep` finds the setting, but the line starts with `#` | that's a comment. It does nothing | change the line without the `#` |

## Explain it back
Your boss says: "The server is hardened now, so we don't need backups." What do you answer?

<details><summary>One good answer</summary>Hardening makes a break-in less likely, not impossible. And a broken disk doesn't care about it. The backup is for the day when everything else has failed.</details>

## Stop point
✅ Good place to stop, or carry on with [8n: project: somebody was on the server](../8n_project/README.md).

## Optional challenge
Look up the *CIS Benchmark* for Ubuntu: a list like yours, with hundreds of points. Read ten of them. How many do you understand? (Not graded.)

---
← [8l: your own SSH server](../8l_ssh_server/README.md) · Next: **[8n: project: somebody was on the server →](../8n_project/README.md)**
