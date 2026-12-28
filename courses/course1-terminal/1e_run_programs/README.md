# 1e: Running programs from the terminal

[README](../../../README.md) › [Courses](../../README.md) › [course1](../README.md) › **1e: running programs**

**Time:** 20–30 min · **Before you start:** [1d: making, copying and moving](../1d_build/README.md)

**Ready?** Can you go to a lesson's folder and back with `cd`? If not, reread [1b](../1b_look_around/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 1d: after <code>mv inbox\report.txt my_project\docs</code>, is <code>report.txt</code> still in <code>inbox</code>?
   <details><summary>Answer</summary>No. <code>mv</code> moves; <code>cp</code> would have left the original.</details>
2. From 0f: what are the four kinds of problem behind most beginner errors?
   <details><summary>Answer</summary>Setup, folder (wrong place), typo, and permission.</details>

## Why it matters
"It worked a minute ago!" Very often, nothing is broken: you're only standing in another folder.

## You will be able to
- run a program from the terminal, with and without arguments
- explain why a program can work in one folder and fail in another

## New words
- **[interpreter](../../course0-computerFoundations/GLOSSARY.md#interpreter)**: a program that runs code files. `py` starts the Python interpreter.

## The idea

**1. Running a program is just a command.** `py secret.py` means "run the program `py` (the Python launcher) with the argument
`secret.py`". Python then runs the code in that file. You don't need to understand the code in this lesson: you're only running it.
(On a Mac or Linux the command is `python3` instead of `py`.)

**2. Arguments change what a program does.** `py secret.py --shout` gives the program one more argument, and this program
reacts to it. Many programs have options like this; `--help` often lists them.

**3. The current folder matters.** When a program opens a file by a plain name like `clue.txt`, it looks in the **current
folder**: the shell's folder, not the program's. So the same program can work from one folder and fail from another.
This is behind a lot of "but it worked a minute ago!" moments, and it's the **folder** kind of problem from 0f.

Here `report.py` and the file it needs, `sales.txt`, are both in the folder `C:\work`:

```mermaid
flowchart TD
    A["Shell is in C:\work<br>py report.py"] --> A1["looks for<br>C:\work\sales.txt"] --> A2["found: it works"]
    B["Shell is in C:\<br>py work\report.py"] --> B1["looks for<br>C:\sales.txt"] --> B2["No such file or directory"]
```

In words: it's the same program both times. The first time the shell is in `C:\work`, so the program finds `sales.txt` there.
The second time the shell is in `C:\`, so the program looks for `C:\sales.txt`, which doesn't exist.

## Demo

**Where:** the main course folder. **Goal:** give the same program two different arguments.

```powershell
py check.py 1a          # check.py is a program too, and 1a is its argument
py check.py 0a 0b       # the same program, now with two arguments
```

**You should see** a table each time, with different lessons in it. Checking changes nothing in your answers, so run it as often as you like.

## Your turn

The program [`secret.py`](secret.py) reads the file `clue.txt` and tells you a secret word.

1. `cd` into `courses\course1-terminal\1e_run_programs` and run:
   ```powershell
   py secret.py
   ```
2. Run it again with the argument `--shout`.
3. Go back to the main course folder (`cd ..\..\..`, check with `pwd`) and run the same program from there, using its path:
   ```powershell
   py courses\course1-terminal\1e_run_programs\secret.py
   ```
   Read what it says, and work out why.
4. Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 1e`

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `can't open file '...secret.py': No such file or directory` | Python can't find `secret.py` from where you are | `cd` into the lesson folder, or give the full path |
| `'py' is not recognized` | Python isn't installed or the terminal is old | see [Setup](../../../guide/SETUP.md#5-check-it-worked); reopen the terminal |

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A colleague's program says "No such file", but the file is right next to the program. What do you ask?

<details><summary>One good answer</summary>"In which folder is your terminal?" A program looks in the current folder, and not in its own folder.</details>

## Stop point
✅ Good place to stop, or carry on with [1f: PATH and "not recognized"](../1f_path/README.md).

## Optional challenge
Open `secret.py` in VS Code. Even without knowing Python, can you find the line that reads `clue.txt`, and the line that checks for `--shout`? (Not graded.)

---
← [1d: making, copying and moving](../1d_build/README.md) · Next: **[1f: PATH →](../1f_path/README.md)**
