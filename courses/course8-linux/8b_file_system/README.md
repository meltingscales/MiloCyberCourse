# 8b: Where everything is

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8b: where everything is**

**Time:** 30–45 min · **Before you start:** [8a: Linux on your own PC](../8a_first_steps/README.md)

**Ready?** Can you open Ubuntu, and go to `~/course`? If not, reread [8a](../8a_first_steps/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8a: where is your Windows disk, when you're in WSL?
   <details><summary>Answer</summary>Under <code>/mnt/c</code>.</details>
2. From 1c: what's the difference between an absolute and a relative path?
   <details><summary>Answer</summary>An absolute path starts at the top, and works from everywhere. A relative one starts in the current folder.</details>
3. From 0b: how can a file's name lie to you?
   <details><summary>Answer</summary>With a double extension, like <code>invoice.pdf.exe</code>, or an extension that Windows hides.</details>

## Why it matters
A program doesn't start, a disk is full, an attacker left something behind: in all three cases, the first question is *where do I look?* On Linux, there's a good answer, and it's the same on nearly every server.

## You will be able to
- find settings, logs and home folders
- see hidden files
- find a file by its name

## New words
- **[file system](../../course0-computerFoundations/GLOSSARY.md#file-system)**: all the folders and files of a computer, and how they're ordered.

## The idea

**1. One tree.** Windows has a tree for every disk: `C:\`, `D:\`. Linux has only **one**, and it starts at `/`. Other disks appear as folders in it, like `/mnt/c`.

```mermaid
flowchart TD
    R["/"] --> E["etc"] & H["home"] & V["var"] & U["usr"] & T["tmp"]
    H --> K["kim"] & A["alex"]
    V --> LO["log"] & W["www"]
    U --> BI["bin"]
```

In words: everything is somewhere under `/`. The path `/var/log` means: from the top, into `var`, then into `log`.

Three differences from Windows: paths use `/` and not `\`. **Capitals count**: `Report.txt` and `report.txt` are two files. And the end of a name means little: a program doesn't need `.exe`.

**2. Where to look.**

| Folder | What's in it | Compare with Windows |
|---|---|---|
| `/etc` | settings, as text files | the registry, but readable |
| `/home/kim` or `~` | Kim's own files | `C:\Users\Kim` |
| `/root` | the home folder of root | |
| `/var/log` | logs | the Event Viewer |
| `/var/www` | often: a website | |
| `/usr/bin` | programs | `C:\Program Files` |
| `/tmp` | temporary files. Everybody may write here | `Temp` |

Because everybody may write in `/tmp`, attackers like that folder too.

**3. Tools for looking.**

| Command | Does |
|---|---|
| `ls -l` | a list with details |
| `ls -a` | also the **hidden** files: names that start with a dot |
| `less long.txt` | read a long file. Arrows, `/word` to search, `q` to leave |
| `find . -name notes.txt` | search from here (`.`) down, by name |
| `man ls` | the manual of a command. `q` to leave |

And the best trick: type the first letters of a name, and press **Tab**. The shell completes it. If nothing happens, press Tab twice, and it shows what's possible.

## Try it

On the real system:

```bash
ls /
ls -l /etc
less /etc/passwd
ls -a ~
```

**You should see** the folders from the picture, then a long list of settings, then a file (`q` to leave), and then hidden files like `.bashrc` in your home. Reading is always allowed here, and changing isn't: as a normal user, you can't break anything in `/etc`.

## Your turn

**A copy of a server.** Omar gives you a small copy of the disk of the shop's server. The folder `server` stands for `/`, so `server/etc` is the server's `/etc`.

In Ubuntu: `cd ~/course/courses/course8-linux`, `python3 linux_lab.py start 8b`, and go there with the `cd` line that you see.

Look around with the tools from part 3. Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8b`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `No such file or directory`, but you see the file | a capital letter, or you're in another folder | use Tab, and `pwd` |
| `cat etc/hostname` and `cat /etc/hostname` give something different | the first one is relative: the copy. The second one is your own Ubuntu | in this exercise, without the first `/` |
| the terminal is "stuck" in a text | you're in `less` or `man` | `q` |

## Explain it back
On an unknown Linux server, a program behaves strangely. Which two folders do you look in first?

<details><summary>One good answer</summary><code>/etc</code> for its settings, and <code>/var/log</code> for what it said.</details>

## Stop point
✅ Good place to stop, or carry on with [8c: small commands, put together](../8c_pipes/README.md).

## Optional challenge
`man hier` describes every folder. What's `/dev/null` for? (Not graded.)

---
← [8a: Linux on your own PC](../8a_first_steps/README.md) · Next: **[8c: small commands, put together →](../8c_pipes/README.md)**
