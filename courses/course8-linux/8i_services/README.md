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

## More examples

Here are three more services to diagnose on paper. They're made up, in the format that you'll see.

**1. Two answers in one status.**

```
printer-hub.service - Shows the queue of the printers
     Loaded: loaded (/etc/systemd/system/printer-hub.service; disabled; preset: enabled)
     Active: active (running) since Tue 2026-03-10 08:14:02 UTC; 2h ago
```

`Active` is about *now*: it runs. In the line `Loaded`, after the file, stands `disabled`: it won't start by itself after the next restart. (Ignore `preset`: that's what Ubuntu would do by default.) Everything looks fine today, and that's why nobody notices, until somebody restarts the server.

**2. It can't find its program.** The unit file says `ExecStart=/usr/bin/printer-hbu`. The status shows `code=exited, status=203/EXEC`. EXEC means that systemd couldn't start the program behind `ExecStart`. Then ask: is the path right, letter by letter? (`ls -l` with that path answers it.) Is there an `x` on the file (8d)? Here it's the first one: `hbu` in place of `hub`.
After the repair: `sudo systemctl daemon-reload`, then `start`, then `status` again.

**3. Read the ports.**

```
State   Recv-Q  Send-Q  Local Address:Port  Peer Address:Port
LISTEN  0       511     0.0.0.0:80          0.0.0.0:*
LISTEN  0       244     127.0.0.1:5432      0.0.0.0:*
```

Only look at the column *Local*. The first line is a web server on port 80, open for everybody: that's its job. The second one (a database) only talks to programs on this same computer. The `0.0.0.0:*` on the right stands in every line and doesn't say "open to the world". That's the column that people read by mistake.

**4. Now you.** Rosa installed a small calendar service. `curl http://localhost:7100` on the server shows the page. From her own PC, the browser can't reach it. `systemctl status` says `active (running)`, and `ss -tln` has the line `127.0.0.1:7100`. What's the reason? And is it a mistake?

<details><summary>Answer</summary>

The service only listens on 127.0.0.1, so only the server itself can reach it. It runs, and there's nothing to restart. A setting of the calendar program would have to change its address.

Whether it's a mistake depends on what they want. If everybody in the office should use it, yes. But opening it is a decision: who may see the calendar, and does it ask for a password? Think first, then open the door.

</details>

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
