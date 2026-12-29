# F1: Your first script

[README](../../../README.md) › [Courses](../../README.md) › [trackF](../README.md) › **F1: your first script**

**Time:** 30–45 min · **Before you start:** [course1](../../course1-terminal/README.md) ([1d](../../course1-terminal/1d_build/README.md), [1f](../../course1-terminal/1f_path/README.md))

**Ready?** Can you go into a lesson's folder with `cd`, and back again? If not, reread [1b](../../course1-terminal/1b_look_around/README.md) first.

## Remember?
Answer in your head first, then open the answer. Pulling an old idea back out is what makes it stick.

1. In 1f, why did you type `.\hello.cmd` and not just `hello.cmd`?
   <details><summary>Answer</summary>The current folder isn't on PATH, so the shell doesn't look there. <code>.\</code> means "the one in this folder".</details>
2. Which course1 command makes a folder?
   <details><summary>Answer</summary><code>mkdir</code>. In PowerShell it's a short name for <code>New-Item -ItemType Directory</code>.</details>
3. From 0e: what does *least privilege* mean?
   <details><summary>Answer</summary>Give a person or a program only the access it needs, nothing more.</details>

## Why it matters
The tenth new project folder this month, and again somebody forgot the `docs` folder. A script makes the same folders every time, in one second.

## You will be able to
- write a script and run it from the terminal
- use a variable so one change updates the whole script
- explain what the execution policy is, and what it isn't

## New words
- **[script](../../course0-computerFoundations/GLOSSARY.md#script)**: a text file of commands that runs them all, top to bottom.
- **[variable](../../course0-computerFoundations/GLOSSARY.md#variable)**: a name that holds a value, like `$ProjectName`.
- **[execution policy](../../course0-computerFoundations/GLOSSARY.md#execution-policy)**: the Windows setting that decides which scripts may run.

## The idea

**1. A script is commands you'd type, saved in a file.** In 1d you made folders by typing `mkdir` again and again. A script
saves those commands so one line runs them all. PowerShell scripts end in `.ps1`.

**2. A variable is a named box for a value.** Write the project name once, at the top, and use it everywhere:
```powershell
$ProjectName = "lighthouse"
New-Item -ItemType Directory -Force -Path "$ProjectName\docs"
```
Inside double quotes, `$ProjectName` is replaced by its value, so this makes `lighthouse\docs`. Change the first line and
every folder name changes with it. `-Force` means "don't complain if it already exists", so the script can run twice.

```mermaid
flowchart LR
    V["$Name = #quot;garden#quot;<br>(written once)"] --> A["#quot;$Name\docs#quot;"] --> A1["garden\docs"]
    V --> B["#quot;$Name\photos#quot;"] --> B1["garden\photos"]
    V --> C["#quot;Files of $Name#quot;"] --> C1["Files of garden"]
```

In words: the name is written in one place. Everywhere else is `$Name`, and PowerShell puts the value in. Change `garden` to `kitchen`, and all three change.

**3. Writing text into a file:** `Set-Content -Path <file> -Value <text>` makes the file (or replaces it) with that text.
`Write-Output <text>` prints a line. `| Out-Null` after a command throws away what it would print, to keep the output tidy.

**4. The execution policy.** By default Windows refuses to run *any* script, with an error like
`running scripts is disabled on this system`. Allow your own scripts once, in any PowerShell window (no admin needed):
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```
Answer `Y`. **RemoteSigned** means: scripts you write run, and scripts *downloaded from the internet* must be signed
by their author. It's a seatbelt against running a downloaded script by accident, not a security wall: anyone can still type the
same commands by hand. (That's why attackers who get a PowerShell prompt don't care about it. Remember that in course7.)

```mermaid
flowchart TD
    S["you run a script"] --> Q{"where is<br>it from?"}
    Q -->|"you wrote it"| R["it runs"]
    Q -->|"downloaded"| G{"signed by<br>its author?"}
    G -->|"yes"| R
    G -->|"no"| N["PowerShell refuses"]
```

In words: with RemoteSigned, your own scripts run. A downloaded script only runs if its author signed it.

## More examples

These are extra: skip them if the idea is clear. To try one, save it as `try.ps1` in this lesson's folder, and run `.\try.ps1`.

**1. Two variables in one text.** A text can use as many variables as you like.

```powershell
$Room = "B12"
$Device = "printer"
Write-Output "The $Device is in room $Room."
```

```text
The printer is in room B12.
```

**2. The name that swallows too much.** You want `mill_report`, but this comes out:

```powershell
$Client = "mill"
Write-Output "Folder: $Client_report"
```

```text
Folder:
```

The report is gone, and there's no error. An underscore can be part of a variable's name, so PowerShell looked for a variable called `$Client_report`. It doesn't exist, so it's empty.
A hyphen or a `\` can't be in the name, so there the name ends where you expect it:

```powershell
$Client = "mill"
Write-Output "Folder: $Client-report"
```

```text
Folder: mill-report
```

**3. `Set-Content` replaces, it doesn't add.** Two people at a help desk use the same script to leave a note for the next shift:

```powershell
Set-Content -Path "handover.txt" -Value "Room B12: printer is broken"
Set-Content -Path "handover.txt" -Value "Room C04: new screen arrives Friday"
cat handover.txt
```

```text
Room C04: new screen arrives Friday
```

Only one line. The first note is gone, without a warning or an error. When a script writes a file, ask first: is there something in it that I still need? One way out is a file name for each room, like `"handover-$Room.txt"`.

**4. Now you.** The client's name changes in line 3. What do the last two lines print?

```powershell
$Client = "harbor"
$Folder = "$Client\2026"
$Client = "mill"
Write-Output "Client: $Client"
Write-Output "Folder: $Folder"
```

<details><summary>Answer</summary>

```text
Client: mill
Folder: harbor\2026
```

A script runs from top to bottom. In line 2, PowerShell put in the value of that moment, and `$Folder` has been a finished text since then. So set your names at the top, before the lines that use them.

</details>

## Try it
In the VS Code terminal, go to this lesson's folder and run one command by hand first:
```powershell
cd courses\trackF-powershell\F1_first_script
$ProjectName = "test"
"I am making $ProjectName"
```
The last line prints `I am making test`: a variable inside double quotes.

## Your turn
Open [`make-project.ps1`](make-project.ps1) and replace every placeholder. The comment at the top says exactly what it must
make and print. Then run it **from this folder**, with `.\` as in 1f:
```powershell
.\make-project.ps1
```
Look at the `lighthouse` folder it made (in VS Code's file list, or with `ls lighthouse`). Then check it from the main course folder:
`py check.py F1`. The grader also runs your script with a different project name, so use `$ProjectName` everywhere.

## Common errors
| You see | It means | Fix |
|---|---|---|
| `running scripts is disabled on this system` | the execution policy | run the `Set-ExecutionPolicy` line above, once |
| `The term 'make-project.ps1' is not recognized` | you left out `.\` (1f) | type `.\make-project.ps1` |
| `The term 'FILLMEIN' is not recognized` | a placeholder is still there | the error says which line; replace it |
| the folder is called `$ProjectName` | you used single quotes `'...'` | variables only work inside double quotes `"..."` |

If you've been at this for more than 90 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py F1`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why is it better to put the project's name in a variable than to write it in every line?

<details><summary>One good answer</summary>You write it once. When it changes, you change one line, and you can't forget one of the others.</details>

## Stop point
✅ Good place to stop. You've written a real script.

## Optional challenge
Add a fourth folder, `$ProjectName\backups`, and change the message to match. (The grader would then say your output is different:
undo it before you check, or try it on a copy.)

---
← [trackF](../README.md) · Next: **[F2: objects and the pipeline →](../F2_pipeline/README.md)**
