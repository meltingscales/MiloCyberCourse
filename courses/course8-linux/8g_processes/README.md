# 8g: Processes, and how to stop them

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8g: processes, and how to stop them**

**Time:** 30–45 min · **Before you start:** [8f: installing programs](../8f_packages/README.md)

**Ready?** Can you search in a command's output with `grep`? If not, reread [8c](../8c_pipes/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8f: why does apt look at a signature?
   <details><summary>Answer</summary>To be sure that the list of packages really comes from Ubuntu, and nobody changed it.</details>
2. From 0d: how do you unmask a fake <code>svch0st.exe</code>?
   <details><summary>Answer</summary>The name is nearly right, and it runs from the wrong folder.</details>
3. From 8d: what does the <code>x</code> of a file allow?
   <details><summary>Answer</summary>Running it as a program.</details>

## Why it matters
The server is slow, or something runs there that nobody knows. On Windows you opened the Task Manager. Here you ask with two commands, and you can say who started it, from where, and end it.

## You will be able to
- list the running programs
- tell a real part of the system from a false one
- stop a program, first friendly, then not

## New words
- **[signal](../../course0-computerFoundations/GLOSSARY.md#signal)**: a short message to a process, like: please stop.

## The idea

**1. Processes have parents.** Every running program is a process with a number, the PID (0d). And each one was started by another one:

```mermaid
flowchart TD
    S["systemd (PID 1)"] --> C["cron"] & W["web server"] & L["login"]
    L --> B["bash"] --> P["ps"]
```

In words: number 1 is `systemd`, which starts at boot, and starts the rest. When you type `ps`, your shell is its parent. So for a strange process, ask: *who started it?* If you only stop the child, the parent may start it again.

**2. Looking.**

```bash
ps aux                    # everything that runs, of all users
ps aux | grep cron        # only the lines with "cron"
top                       # live, the busiest one on top. q to leave
```

The columns of `ps aux` that matter most:

| USER | PID | %CPU | %MEM | COMMAND |
|---|---|---|---|---|
| under which account | its number | how busy | how much memory | what runs, often with the path |

Names in square brackets, like `[kworker/0:1]`, are parts of the kernel. They belong to root, and have **no path**. Real programs of the system are in `/usr/bin` or `/usr/sbin`. So: a name that *looks* like the system, with a path in somebody's home, in `/tmp`, or in a hidden folder? That's 0d's trick again.

**3. Stopping.** `kill` sends a **signal**:

```bash
kill 4711          # "please stop". The program can save its work first
kill -9 4711       # ends it at once. The program isn't asked
```

Try the first one first. If it's still there after some seconds, use `-9`. You can only stop your own processes, and with `sudo` all of them. And look twice at the number: `kill` doesn't ask.

## More examples

Optional: lines from `ps aux` on another server, made up and shortened to the columns that matter.

```
USER       PID %CPU %MEM COMMAND
root         1  0.0  0.1 /usr/lib/systemd/systemd
root       612  0.0  0.0 /usr/sbin/cron -f
www-data   840  0.3  1.2 /usr/sbin/nginx
rosa      2210 97.4  2.0 gzip photos-2025.tar
rosa      2315  0.1  0.6 python3 /home/rosa/menu.py
```

**1. Busy isn't bad.** PID 2210 uses nearly the whole processor. Before you stop it, read the line: `gzip` makes files smaller, Rosa started it, and the file has photos in its name. That takes long and then it's over. One question to Rosa, and you're done. A high number tells you where to look first, and not what it is.

**2. The first word isn't everything.** PID 2315 is "python3". That's only the interpreter (4e). *What* it runs comes after it: `/home/rosa/menu.py`. If you only write "a python3 process was running" in a report, the important half is missing.

**3. Which one do I stop?** You want to end Rosa's `menu.py`, and search:

```
rosa      2315  0.1  0.6 python3 /home/rosa/menu.py
tim       2377  0.1  0.6 python3 /home/tim/menu.py
tim       2402  0.0  0.0 grep menu.py
```

Three lines. The last one is your own search. The second is Tim's program, with the same name. So the right one is 2315: compare the *user* and the *path*, and only then type `kill 2315`. Search again afterwards, to see that it's gone.

**4. Now you.** Two hours later, one line is new. What do you notice, and what do you do *before* you stop it?

```
www-data  3120  0.4  0.3 /tmp/nginx
```

<details><summary>Answer</summary>

It's called `nginx`, like the web server, but the real one is in `/usr/sbin`. This one is in `/tmp`, where everybody may write. It runs under `www-data`, the account of the web server. So perhaps somebody got in through the website.

First write down the whole line with the time, and look at the file (`ls -l /tmp/nginx`), without running it. Then tell somebody, and stop it. If you kill it first, you lose what you could have learned.

</details>

## Try it

Make the practice folder. In Ubuntu:

```bash
cd ~/course/courses/course8-linux
python3 linux_lab.py start 8g
```

The last lines tell you where it is. Go there with the `cd` line that you see.

This started three small programs. They only sleep, so your PC doesn't notice them.

```bash
ps aux | head -5
ps aux | grep 8g
```

**You should see** the first processes of the system, and then the lines of the programs from this lesson (and your own `grep`, because it has `8g` in its line too).

## Your turn

Omar says: *"Two programs run here for the shop: `price-sync` and `stock-watch`. I don't know the third one."*

1. Find the third one. What does it pretend to be? From where does it run?
2. Stop it. The other two have to go on.

**Check the folder** as often as you like, from inside it: `./check`. When everything has an `x`, you get a code.

Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8g`.

When you're done, end the other two: `python3 linux_lab.py stop 8g`, in `~/course/courses/course8-linux`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `grep` always finds one line too many | that's `grep` itself | look at the last column |
| `Operation not permitted` | it's the process of another user | is it really the right one? Then `sudo` |
| the process has gone, and comes back | something starts it again | find that: a service (8i), or a scheduled task (8j) |
| you stopped the wrong one | that happens | `python3 linux_lab.py again 8g` |

## Explain it back
Before you stop an unknown process on a real server, what do you write down?

<details><summary>One good answer</summary>Its name, the whole path, the user, the time it started, and its parent. After the kill, that's gone, and you may need it as evidence (3k).</details>

## Stop point
✅ Good place to stop, or carry on with [8h: variables and a first script](../8h_variables_and_scripts/README.md).

## Optional challenge
`ps aux --forest` draws the family tree. Can you find your own `bash`, and what's above it? (Not graded.)

---
← [8f: installing programs](../8f_packages/README.md) · Next: **[8h: variables and a first script →](../8h_variables_and_scripts/README.md)**
