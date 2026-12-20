# 1e: Running programs from the terminal

[README](../../../README.md) › [Courses](../../README.md) › [course1](../README.md) › **1e: running programs**

**Time:** 20–30 min · **Before you start:** [1d: making, copying and moving](../1d_build/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 1d: after <code>mv inbox\report.txt my_project\docs</code>, is <code>report.txt</code> still in <code>inbox</code>?
   <details><summary>Answer</summary>No. <code>mv</code> moves; <code>cp</code> would have left the original.</details>
2. From 0f: what are the four kinds of problem behind most beginner errors?
   <details><summary>Answer</summary>Setup, folder (wrong place), typo, and permission.</details>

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

## Stop point
✅ Good place to stop, or carry on with [1f: PATH and "not recognized"](../1f_path/README.md).

## Optional challenge
Open `secret.py` in VS Code. Even without knowing Python, can you find the line that reads `clue.txt`, and the line that checks for `--shout`? (Not graded.)

---
← [1d: making, copying and moving](../1d_build/README.md) · Next: **[1f: PATH →](../1f_path/README.md)**
