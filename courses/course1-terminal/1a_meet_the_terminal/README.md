# 1a: Meet the terminal

[README](../../../README.md) › [Courses](../../README.md) › [course1](../README.md) › **1a: meet the terminal**

**Time:** 20–30 min · **Before you start:** [course0](../../course0-computerFoundations/README.md)

**Ready?** Can you explain what a program does when it "runs"? If not, reread [0d](../../course0-computerFoundations/0d_processes/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 0f: which way do you read a long error message?
   <details><summary>Answer</summary>From the bottom up: the last line says <em>what</em> went wrong, the lines above say <em>where</em>.</details>
2. From 0d: when you open a terminal window, what does the operating system start?
   <details><summary>Answer</summary>A process: a running copy of the shell program, with its own PID.</details>

## Why it matters
The servers that run websites, and most security tools, have no buttons at all. Typing is how you talk to them.

## You will be able to
- open a terminal and read its prompt
- run a command, and tell the command from its arguments
- use the four keys that make the terminal much less painful: ↑, Tab, Ctrl+C and Enter

## New words
- **[terminal](../../course0-computerFoundations/GLOSSARY.md#terminal)**: a window where you control the computer by typing.
- **[shell](../../course0-computerFoundations/GLOSSARY.md#shell)**: the program inside it that runs your commands. On Windows: **PowerShell**.
- **[prompt](../../course0-computerFoundations/GLOSSARY.md#prompt)**: the text the shell shows when it's waiting for you.
- **[command](../../course0-computerFoundations/GLOSSARY.md#command)** and **[argument](../../course0-computerFoundations/GLOSSARY.md#argument)**: the program to run, and the extra words that tell it what to work on.

## The idea

**1. Why type when you can click?** Typing commands is faster for repeated jobs, can be saved and re-run, works on servers that
have no screen at all, and is how most security tools are used. Every later course uses the terminal.

**2. Opening it.** You've already used one: the terminal panel in VS Code (**Ctrl+\`**). You can also open
**Windows Terminal** or **PowerShell** from the Start menu. They're the same shell, PowerShell, in different windows.

**3. The prompt.** PowerShell's prompt looks like this:

```
PS C:\Users\milo\Documents>
```

`PS` means PowerShell. `C:\Users\milo\Documents` is the folder you're in right now (lesson 1b is all about that). `>` means
"type here". You type after the `>` and press **Enter**.

**4. Commands and arguments.** The first word is the command (the program to run). The rest are **arguments**, separated by spaces:

```
py add.py --verbose
^^ ^^^^^^ ^^^^^^^^^
|  |      second argument (an option, often starting with -- or -)
|  first argument (the file to run)
command (the program: the Python launcher)
```

What happens after you press Enter:

```mermaid
sequenceDiagram
    participant You
    participant Shell as Shell (PowerShell)
    participant Program as Program (py)
    You->>Shell: type a command, press Enter
    Shell->>Program: start it and hand over the arguments
    Program-->>You: print the result
    Program-->>Shell: finished
    Shell-->>You: show the prompt again
```

In words: you give the shell a command. The shell starts that program and passes it the arguments. The program prints its result in the same
window, and when it's finished the shell shows a new prompt. **No prompt yet means the program is still running.**

**5. Four keys to remember.**
| Key | Does |
|---|---|
| **↑** (up arrow) | brings back the previous command, so you can run it again or fix a typo in it |
| **Tab** | finishes a file or folder name for you. Type `cour` then Tab → `courses` |
| **Ctrl+C** | stops a command that's running (or stuck). In a terminal it does **not** copy |
| **Enter** | runs what you typed |

## Demo

**Where:** the VS Code terminal, in any folder. **Goal:** see that a command answers, with and without an argument. Try these one at a time:

```powershell
echo "hello terminal"     # prints its argument back
Get-Date                  # prints today's date and time (no arguments)
whoami                    # prints your computer name and user name
```

**You should see** your text, the date, and a name like `laptop\milo`, each followed by a new prompt. Nothing on your PC changes, so there's nothing to undo.

Press **↑** a few times to see them again. Lines starting with `#` are comments for you; you don't type those.

## More examples

Four small ones, if you want to see more before the questions. You can type them all: they change nothing.

**1. Cut it at the spaces.** `Get-Date -Format yyyy` has one command and two arguments:

```text
Get-Date      the command
-Format       first argument: an option, "I want it in a certain form"
yyyy          second argument: the form, a year with four digits
```

It prints only the year. The same command without arguments printed the whole date.

**2. Quotes keep words together.** Without quotes, each word is an argument of its own, and `echo` prints each on its own line:

```text
PS C:\Users\sam> echo good morning
good
morning
PS C:\Users\sam> echo "good morning"
good morning
```

So quotes mean: "this is *one* thing, spaces included". You'll need that for files with a space in their name.

**3. One space too many.** On the phone, a colleague reads a command to you, and you type `Get -Date`. The shell answers:

```text
The term 'Get' is not recognized ...
```

Look at the word between the quotes: `Get`. The shell cut your line at the space, so it looked for a command called `Get`, with the argument `-Date`. Press **↑**, take the space out, and press Enter. A message like this tells you *how the shell read your line*, and that's often the whole answer.

**4. Now you.** How many arguments does this command have, and how many lines does it print?

```text
echo "blue bike" helmet
```

<details><summary>Answer</summary>

Two arguments: `blue bike` and `helmet`. So it prints two lines. (Not three: the quotes hold the first two words together.)

</details>

## Your turn

Open [`answers.txt`](answers.txt), answer every question (try each command yourself first), save, then check:

```powershell
py check.py 1a
```

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `The term 'Get-Dat' is not recognized` | a typo in the command name | press ↑, fix it, Enter |
| `>>` appears and nothing happens | you opened a quote `"` and didn't close it | press Ctrl+C and type the command again |
| Ctrl+C didn't copy text | in a terminal, Ctrl+C means "stop" | select text with the mouse; right-click (or Ctrl+Shift+C in some terminals) copies |

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What's the difference between the terminal, the shell and the prompt?

<details><summary>One good answer</summary>The terminal is the window. The shell is the program in it that runs your commands. The prompt is the text the shell shows when it's your turn.</details>

## Stop point
✅ Good place to stop, or carry on with [1b: looking around](../1b_look_around/README.md).

## Optional challenge
Run `Get-Help Get-Date`. Every PowerShell command has built-in help like this. (Not graded. Press `q` if it shows a long page.)

---
← [course1](../README.md) · Next: **[1b: looking around →](../1b_look_around/README.md)**
