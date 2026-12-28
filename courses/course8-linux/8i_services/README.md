# 8i: Services and ports

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8i: services and ports**

**Time:** 45–70 min · **Before you start:** [8h: variables and a first script](../8h_variables_and_scripts/README.md)

**Ready?** Can you find a running program with `ps`? If not, reread [8g](../8g_processes/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8h: who can see a variable after <code>export</code>?
   <details><summary>Answer</summary>Programs that you start from this shell. Not another window.</details>
2. From 2e: what does it mean when a program listens on a port?
   <details><summary>Answer</summary>It waits for connections with that number.</details>
3. From 8e: why does a web server have its own account?
   <details><summary>Answer</summary>If somebody breaks into it, they only get what that account may do.</details>

## Why it matters
A website has to run at three in the night, when nobody is logged in, and again after a restart. Such a program is a **service**. When a customer says "the site is down", these are the commands that you type first.

## You will be able to
- start, stop and enable a service
- find out why one doesn't start
- see which ports are open, and for whom

## New words
- **[service](../../course0-computerFoundations/GLOSSARY.md#service)**: a program that runs in the background, without a person. Also: daemon.
- **[systemd](../../course0-computerFoundations/GLOSSARY.md#systemd)**: the part of Linux that starts services and looks after them.

## The idea

**1. systemd looks after them.** You talk to it with `systemctl`:

| Command | Does |
|---|---|
| `systemctl status cron` | is it running? With the last lines of its log |
| `sudo systemctl start cron`, `stop`, `restart` | **now** |
| `sudo systemctl enable cron`, `disable` | **at every start** of the computer |

Those are two different questions! A service can run now, and be gone after the next restart. Or the other way round.

What to start is in a small text file, a **unit**, in `/etc/systemd/system`:

```
[Service]
ExecStart=/usr/bin/bell-counter --port 7000
User=bell
```

In plain words: start this program, under this account. When you change such a file, tell systemd: `sudo systemctl daemon-reload`.

**2. It doesn't start. Why?**

```mermaid
flowchart LR
    A["systemctl status<br><i>what does it say?</i>"] --> B["journalctl -u name<br><i>its own log</i>"] --> C["the unit file:<br>path, user, port"] --> D["repair, daemon-reload,<br>start"] --> A
```

In words: first the status, then the log of this service (`-u` for unit), then the file. Repair one thing, tell systemd, start again, and look again. This is 0f and 2j: read what it says, from near to far.

**3. Who can reach it?** `ss -tln` shows the ports that programs listen on. (t: TCP, l: listening, n: numbers. With `sudo ss -tlnp` also which program.) Look at the address in front of the port:

* `127.0.0.1:7000`: only this computer (2b).
* `0.0.0.0:7000` or `*:7000`: **everybody** who can reach this computer.

A database that only the website on the same server needs belongs on 127.0.0.1. Then there's no door at all.

## Try it

```bash
systemctl status cron
systemctl list-units --type=service --state=running
ss -tln
```

**You should see** `active (running)` in green, a list of everything that runs in the background, and the open ports. (`q` leaves the first two. No cron? `sudo apt install cron`.)

## Your turn

**Put the shop's website online,** in your own Ubuntu. Omar wrote the unit file, and it has a mistake.

1. In Ubuntu: `cd ~/course/courses/course8-linux`, `python3 linux_lab.py start 8i`, and go there with the `cd` line that you see.
2. Copy the page to its place:
   ```bash
   sudo mkdir /srv/bikeshop
   sudo cp index.html /srv/bikeshop/
   ```
3. Give the unit file to systemd, and start it:
   ```bash
   sudo cp bikeshop.service /etc/systemd/system/
   sudo systemctl daemon-reload
   sudo systemctl start bikeshop
   ```
4. It fails. Find out why (part 2), and answer q1 and q2. Repair it in `/etc/systemd/system/bikeshop.service`, with `sudo nano`.
5. When it runs: `curl http://localhost:8090`. Open the same address in your browser in Windows, too. Then let it start by itself after every restart.

**Check the folder** as often as you like, from inside it: `./check`. When everything has an `x`, you get a code.

Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8i`.

**Clean up,** when you have your code: `sudo systemctl disable --now bikeshop`, and `sudo rm /etc/systemd/system/bikeshop.service`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| you repaired the file, and nothing changed | systemd still has the old version, or you changed the copy in your practice folder | change the one in `/etc/systemd/system`, then `daemon-reload` and `start` |
| `Address already in use` | another program has this port | `sudo ss -tlnp`: which one? |
| in WSL, your service is gone after a while | WSL stops when no window uses it | open Ubuntu again: what's enabled, starts |

## Explain it back
Mia says: "The website worked yesterday. Tonight the server restarted, and now it's gone." What do you suspect?

<details><summary>One good answer</summary>The service was started, but not enabled. <code>systemctl status</code> shows both: active or not, and enabled or disabled.</details>

## Stop point
✅ Good place to stop, or carry on with [8j: scheduled tasks](../8j_scheduled_tasks/README.md).

## Optional challenge
Run `systemd-analyze security bikeshop`. It gives a score for how well a service is locked in. Which lines do you understand already? (Not graded.)

---
← [8h: variables and a first script](../8h_variables_and_scripts/README.md) · Next: **[8j: scheduled tasks →](../8j_scheduled_tasks/README.md)**
