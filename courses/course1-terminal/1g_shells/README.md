# 1g: Different shells: PowerShell, Command Prompt, Git Bash, WSL, Linux

[README](../../../README.md) › [Courses](../../README.md) › [course1](../README.md) › **1g: different shells**

**Time:** 15–25 min · **Before you start:** [1a](../1a_meet_the_terminal/README.md)–[1f](../1f_path/README.md)

**Ready?** Can you run `pwd`, `ls` and `cat` without looking them up? If not, reread [1b](../1b_look_around/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 1f: what does <code>'hello' is not recognized</code> usually mean?
   <details><summary>Answer</summary>The shell didn't find a program called <code>hello</code> in any folder on PATH (or the name has a typo).</details>
2. From 0a: name two operating systems.
   <details><summary>Answer</summary>Any two of Windows, macOS, Linux, Android, iOS.</details>

## Why it matters
Instructions on the internet don't always say which shell they're for. If you recognize it, you know why a command doesn't work, and how to say the same thing in yours.

## You will be able to
- tell which shell you're in from its prompt
- translate the basic commands between them
- know which shell to use for what

## The idea

There are several shells, and you'll meet all of them in tutorials and at work. They do the same job with slightly different
commands. The prompt tells you which one you're in:

| Shell | Prompt looks like | Where you'll meet it |
|---|---|---|
| **PowerShell** | `PS C:\Users\milo>` | Windows' modern shell; the default in VS Code and Windows Terminal. **This course uses it.** |
| **Command Prompt** (cmd) | `C:\Users\milo>` | Windows' old shell (no `PS`). Still in lots of old instructions. |
| **Git Bash** | `milo@laptop MINGW64 ~/Documents $` | comes with Git for Windows; Linux-style commands on Windows |
| **Linux / WSL** (bash) | `milo@laptop:~$` | Linux servers, macOS (zsh, very similar), and WSL: Linux inside Windows (trackB uses it) |

Not sure which one is in front of you? Look at the prompt:

```mermaid
flowchart TD
    P["Look at the prompt"] --> A{"Starts with PS?"}
    A -->|yes| PS["PowerShell"]
    A -->|no| B{"Ends with > ?"}
    B -->|yes| CMD["Command Prompt"]
    B -->|no| C{"Says MINGW64?"}
    C -->|yes| G["Git Bash"]
    C -->|no| L["Linux, WSL or macOS"]
```

In words: `PS` at the start means PowerShell. No `PS` but a `>` at the end means Command Prompt. `MINGW64` means Git Bash. Anything else is most likely Linux, WSL or macOS.

The same everyday jobs in each:

| Job | PowerShell | cmd | Git Bash / Linux / macOS |
|---|---|---|---|
| where am I? | `pwd` | `cd` | `pwd` |
| list files | `ls` (or `dir`) | `dir` | `ls` |
| show a file | `cat` | `type` | `cat` |
| go up | `cd ..` | `cd ..` | `cd ..` |
| your `C:\Users\milo` folder | `C:\Users\milo` or `~` | `C:\Users\milo` | Git Bash: `/c/Users/milo` · WSL: `/mnt/c/Users/milo` |
| run a program here | `.\hello.cmd` | `hello.cmd` | `./hello.sh` |

PowerShell borrowed `ls`, `cat`, `pwd`, `cp`, `mv` and `rm` from Linux on purpose, so what you learned in 1b–1d works in both.

**Which to use?** PowerShell for this course on Windows. Git Bash or WSL when a tutorial gives Linux commands. Command Prompt
only when old instructions insist.

## More examples

Some practice in translating, if you want it. Otherwise, the tables above are all that you need.

**1. Read a whole prompt.** A prompt tells more than which shell it is:

```text
kim@frontdesk MINGW64 /d/club/posters $
```

`kim` is the user, `frontdesk` is the computer, `MINGW64` means Git Bash, and `/d/club/posters` is the current folder: `D:\club\posters` in Windows' way. When somebody sends you a screenshot, those four things are worth reading first.

**2. One small job, three shells.** Old instructions for cmd say: go to `D:\club`, see what's there, and read `list.txt`.

| cmd | PowerShell | Git Bash |
|---|---|---|
| `cd /d D:\club` | `cd D:\club` | `cd /d/club` |
| `dir` | `ls` | `ls` |
| `type list.txt` | `cat list.txt` | `cat list.txt` |

(cmd needs that extra `/d` to change to another drive. The others don't.)

**3. Git Bash and WSL look the same, and aren't.** This works in Git Bash, and fails in WSL:

```text
cd /d/club
```

WSL is a real Linux. There, your Windows drives are under `/mnt`, so it's `cd /mnt/d/club`. When a path "doesn't exist" although you can see the folder in File Explorer, check the prompt first.

**4. Now you.** A web page says:

```text
$ ./check.sh notes.txt
```

For which shells is this? What exactly do you type? And will it work in PowerShell?

<details><summary>Answer</summary>

The `$` and the `/` point to Git Bash, Linux or macOS. Type `./check.sh notes.txt`, without the `$`. Not in PowerShell: a `.sh` file is a script for those other shells. So open Git Bash, and go to the folder with the file.

</details>

## Your turn

Open [`answers.txt`](answers.txt), answer every question using the tables above, save, then check: `py check.py 1g`

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| you type `PS C:\Users\milo>` as well | that's the prompt, not a part of the command | type only what comes after it |
| `$` at the start of a command in a Linux tutorial | also a prompt | leave it out |
| `C:\Users\milo` doesn't work in Git Bash | it writes paths with `/` | `/c/Users/milo` |

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You find a command in a blog, and it doesn't work in PowerShell. What do you check first?

<details><summary>One good answer</summary>For which shell it was written. A <code>$</code> prompt and paths with <code>/</code> mean Linux or Git Bash. Then look for the same job in your own shell, or open Git Bash.</details>

## Stop point
🎉 That was the last new topic of course1. Take a break, ideally a day, and then do [1h: the assessment](../1h_assessment/README.md).
Want more PowerShell straight away? The optional [trackF: PowerShell for Windows](../../trackF-powershell/README.md) opens now.

## Optional challenge
If you installed Git (Setup did), open **Git Bash** from the Start menu, and try `pwd`, `ls` and `cd /c/Users`. Notice the different
prompt and slashes. (Not graded.)

---
← [1f: PATH](../1f_path/README.md) · Next: **[1h: the assessment →](../1h_assessment/README.md)**
