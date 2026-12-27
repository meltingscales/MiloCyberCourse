# 1g: Different shells: PowerShell, Command Prompt, Git Bash, WSL, Linux

[README](../../../README.md) › [Courses](../../README.md) › [course1](../README.md) › **1g: different shells**

**Time:** 15–25 min · **Before you start:** [1a](../1a_meet_the_terminal/README.md)–[1f](../1f_path/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 1f: what does <code>'hello' is not recognized</code> usually mean?
   <details><summary>Answer</summary>The shell didn't find a program called <code>hello</code> in any folder on PATH (or the name has a typo).</details>
2. From 0a: name two operating systems.
   <details><summary>Answer</summary>Any two of Windows, macOS, Linux, Android, iOS.</details>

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

## Your turn

Open [`answers.txt`](answers.txt), answer every question using the tables above, save, then check: `py check.py 1g`

## Stop point
🎉 That's the end of course1. **Mentor checkpoint:** go over course0 and course1 with your mentor before starting the next course.
Want more PowerShell straight away? The optional [trackF: PowerShell for Windows](../../trackF-powershell/README.md) opens now.

## Optional challenge
If you installed Git (Setup did), open **Git Bash** from the Start menu, and try `pwd`, `ls` and `cd /c/Users`. Notice the different
prompt and slashes. (Not graded.)

---
← [1f: PATH](../1f_path/README.md) · Back to **[course1 →](../README.md)**
