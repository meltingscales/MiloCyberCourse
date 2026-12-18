# 1b: Looking around: pwd, ls, cd

[README](../../../README.md) › [Courses](../../README.md) › [course1](../README.md) › **1b: looking around**

**Time:** 25–40 min · **Before you start:** [1a: meet the terminal](../1a_meet_the_terminal/README.md)

## You will be able to
- find out which folder the shell is in
- list what's in a folder
- move into and out of folders, and read a text file, all without the mouse

## New words
- **[current folder](../../course0-computerFoundations/GLOSSARY.md#current-folder)** (working directory): the folder the shell is "in" right now.

## The idea

**1. The shell is always *somewhere*.** Like File Explorer, the shell always has one folder open: the current folder.
The prompt shows it, and commands look for files there first.

**2. Three commands to move around.** They work the same in PowerShell, Git Bash, macOS and Linux:

| Command | Means | Example |
|---|---|---|
| `pwd` | **p**rint **w**orking **d**irectory: where am I? | `pwd` |
| `ls` | **l**i**s**t what's here | `ls` |
| `cd <folder>` | **c**hange **d**irectory: go into a folder | `cd courses` |
| `cd ..` | go **up** one level, to the folder that contains this one | `cd ..` |
| `cat <file>` | show what's inside a text file | `cat notes.txt` |

(`dir` also lists in PowerShell and cmd; `Get-Location` and `Get-ChildItem` are PowerShell's long names for `pwd` and `ls`.)

**3. Use Tab.** Type the start of a folder name and press **Tab**: the shell finishes it. If nothing happens, there's no match:
you're probably in the wrong folder, so run `ls` and look.

## Demo

```powershell
pwd                         # e.g.  C:\Users\milo\Documents\GitHub\MiloCyberCourse
ls                          # courses, grader, guide, README.md, ...
cd courses                  # go in
ls                          # course0-computerFoundations, course1-terminal, ...
cd ..                       # back up
pwd                         # ...\MiloCyberCourse again
```

## Your turn: find the treasure

There's a small maze of folders in this lesson: `1b_look_around\maze`. Somewhere inside it is a file called `treasure.txt`.

1. In the VS Code terminal, go into the maze. From the main course folder:
   ```powershell
   cd courses\course1-terminal\1b_look_around\maze
   ```
   (Tip: type `cd cour`, press Tab, type `course1`, Tab, and so on.)
2. Use only `ls`, `cd <folder>`, `cd ..` and `cat <file>` to find `treasure.txt` and read it. Other notes in the maze give clues.
   No clicking in the file explorer: the point is to practise moving around by typing.
3. Open [`answers.txt`](answers.txt), answer every question, and save.
4. Go back to the main course folder (`cd ..` a few times, checking with `pwd`), then check: `py -m pytest -k test_1b`

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `Cannot find path ... because it does not exist` | that folder isn't inside the current one | run `ls` to see what's actually here; check spelling |
| `cat : Cannot find path` | the file isn't in the current folder | `ls` first, then `cat` a name you can see |
| `no tests ran` / `0 selected` from pytest | you ran it from inside the maze | `cd ..` back to the main course folder first |

## Stop point
✅ Good place to stop, or carry on with [1c: paths](../1c_paths/README.md).

## Optional challenge
From the main course folder, run `ls courses\course1-terminal\1b_look_around\maze -Recurse` (PowerShell) or
`ls -R courses/course1-terminal/1b_look_around/maze` (Git Bash, Linux). It lists the whole maze at once. (Not graded.)

---
← [1a: meet the terminal](../1a_meet_the_terminal/README.md) · Next: **[1c: paths →](../1c_paths/README.md)**
