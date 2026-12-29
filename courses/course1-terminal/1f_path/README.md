# 1f: PATH, and why a command is "not recognized"

[README](../../../README.md) › [Courses](../../README.md) › [course1](../README.md) › **1f: PATH**

**Time:** 20–30 min · **Before you start:** [1e: running programs](../1e_run_programs/README.md)

**Ready?** Can you run `secret.py` from its own folder? If not, reread [1e](../1e_run_programs/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 1e: a program opens <code>clue.txt</code> by its plain name. Where does it look?
   <details><summary>Answer</summary>In the shell's current folder, not the program's own folder.</details>
2. From 1c: what do <code>.</code> and <code>..</code> mean in a path?
   <details><summary>Answer</summary><code>.</code> is this folder; <code>..</code> is the folder above.</details>

## Why it matters
"Not recognized" is the most common message on a new computer. PATH is also a security topic: if a harmful program called `py` comes first in the list, that's the one that runs.

## You will be able to
- explain what PATH is and how the shell finds programs
- fix "not recognized" / "command not found" in the most common cases
- run a program that's in the current folder

## New words
- **[PATH](../../course0-computerFoundations/GLOSSARY.md#path-environment-variable)**: a list of folders the shell searches when you type a command's name.

## The idea

**1. How does `py` work from any folder?** When you type `py`, PowerShell doesn't search your whole disk. It looks through a
**list of folders** called **PATH**, in order, for a program called `py`. The first match runs. Installers add their folder
to PATH so their programs work from anywhere. See your PATH:

```powershell
$env:PATH -split ';'          # one folder per line; on Windows the folders are separated by ;
Get-Command py                # where does "py" actually live?
```

```mermaid
flowchart TD
    T["You type: py"] --> A{"Is py in the<br>1st PATH folder?"}
    A -->|yes| R["Run it, stop looking"]
    A -->|no| B{"In the 2nd?"}
    B -->|yes| R
    B -->|no| C{"... in the last one?"}
    C -->|yes| R
    C -->|no| N["py is not recognized"]
```

In words: the shell checks the PATH folders one by one and runs the first match. If it reaches the end of the list without a match, it says "not recognized".

**2. "Not recognized" means "not found on PATH".** The usual causes, most likely first:
1. a **typo** in the command name;
2. you just installed it and the terminal is **old**: terminals read PATH when they start, so **close it and open a new one**;
3. it **isn't installed**, or its installer didn't add it to PATH.

**3. Programs in the current folder need `.\`.** For safety, PowerShell does **not** look in the current folder for commands
(that stops a planted file named like a real command from running by accident). To run a program that's right here, say so:
`.\hello.cmd`. In Git Bash and Linux it's `./hello.sh`. This is why a command can work in one place and not another.

## Demo

**Where:** any folder. **Goal:** make the shell fail on purpose, and read what it says.

```powershell
Get-Command notepad     # found: the Source column shows the folder
Get-Command notepat     # a typo: "is not recognized"
```

**You should see** a path that ends in `notepad.exe`, and then a red message. The message is the point: nothing is broken, and there's nothing to undo.

## More examples

If the list of drawers is clear, go on. If not, here's a small made-up PATH with three folders, in this order:

```text
C:\Windows\System32     has: ping.exe, whoami.exe
C:\Tools                has: scan.exe, ping.exe
C:\Git\cmd              has: git.exe
```

**1. Walk the list.**

| You type | What the shell does |
|---|---|
| `scan` | not in the first folder, found in the second: runs `C:\Tools\scan.exe` |
| `ping` | found in the *first* folder: runs that one. The `ping.exe` in `C:\Tools` never gets a turn |
| `gti` | not in the first, second or third: "is not recognized" |

**2. `.\` means *here*, and only here.** `report.cmd` is in `C:\work`. You go somewhere else and use the same command:

```text
PS C:\work> .\report.cmd
Report made.
PS C:\work> cd ..
PS C:\> .\report.cmd
The term '.\report.cmd' is not recognized ...
```

The file is still where it was. *You* moved. From `C:\`, type its path: `.\work\report.cmd`.

**3. Why the safety rule exists.** Somebody sends you a zip file, and one of the unpacked files is called `git.cmd`. You `cd` into that folder and type `git`. PowerShell takes the real one from the list and doesn't even mention the other. The stranger's file only runs if you type `.\git.cmd` yourself. That's a choice, not an accident.

**4. Now you.** A colleague installed a new version of a tool called `shrink`, and still sees the old version number, also in a new terminal. What could be going on, and which command shows it?

<details><summary>Answer</summary>

Probably both versions are there, and the folder of the *old* one comes first in PATH, so the first match wins. `Get-Command shrink` shows which file really runs.

</details>

## Your turn

1. `cd` into `courses\course1-terminal\1f_path`.
2. Try `hello.cmd` (it fails: read the message), then `.\hello.cmd`. (Mac/Linux: `sh hello.sh`.)
3. Run `$env:PATH -split ';'` and `Get-Command py` and look at the output. (Your folders will differ from anyone else's.)
4. Open [`answers.txt`](answers.txt), answer every question, save, then check from the main course folder: `py check.py 1f`

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `hello.cmd : The term 'hello.cmd' is not recognized` ... `Suggestion: ... type ".\hello.cmd"` | PowerShell found it here but won't run it without `.\` | type `.\hello.cmd` |
| `... cannot be loaded because running scripts is disabled` | Windows blocks `.ps1` scripts by default | not needed in this lesson; Setup showed the one-window fix (`Set-ExecutionPolicy -Scope Process Bypass`) |

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Explain PATH to somebody with a picture from everyday life.

<details><summary>One good answer</summary>It's like a list of drawers where you look for the scissors. You open them in order, and take the first pair you find. If they're in none of the drawers on the list, you say "we don't have any", even if they're on the table in front of you.</details>

## Stop point
✅ Good place to stop, or carry on with [1g: different shells](../1g_shells/README.md).

## Optional challenge
Run `Get-Command git`, `Get-Command code` and `Get-Command notepad`. Which folder does each come from? (Not graded.)

---
← [1e: running programs](../1e_run_programs/README.md) · Next: **[1g: different shells →](../1g_shells/README.md)**
