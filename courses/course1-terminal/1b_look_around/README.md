# 1b: Looking around: pwd, ls, cd

[README](../../../README.md) › [Courses](../../README.md) › [course1](../README.md) › **1b: looking around**

**Time:** 25–40 min · **Before you start:** [1a: meet the terminal](../1a_meet_the_terminal/README.md)

**Ready?** Can you run `whoami` in the terminal, and point at the prompt? If not, reread [1a](../1a_meet_the_terminal/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 1a: in <code>py hello.py --shout</code>, which word is the command and which are arguments?
   <details><summary>Answer</summary><code>py</code> is the command; <code>hello.py</code> and <code>--shout</code> are arguments.</details>
2. From 0b: what's the difference between a file and a folder?
   <details><summary>Answer</summary>A file holds data; a folder holds files and other folders.</details>

## Why it matters
When you investigate a computer, nobody shows you the way. You look, go one step further, and look again.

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

Moving around, starting from the main course folder:

```mermaid
flowchart LR
    M["MiloCyberCourse"] -->|"cd courses"| C["courses"]
    C -->|"cd course1-terminal"| T["course1-terminal"]
    T -->|"cd .."| C
    C -->|"cd .."| M
```

In words: `cd` with a folder's name goes one level down, into that folder. `cd ..` goes one level back up, and it's the same command from any folder.

(`dir` also lists in PowerShell and cmd; `Get-Location` and `Get-ChildItem` are PowerShell's long names for `pwd` and `ls`.)

**3. Use Tab.** Type the start of a folder name and press **Tab**: the shell finishes it. If nothing happens, there's no match:
you're probably in the wrong folder, so run `ls` and look.

## Demo

**Where:** the main course folder. Not sure if you're there? Run `pwd`: the last word should be `MiloCyberCourse`. **Goal:** go in, look, and come back.

```powershell
pwd                         # e.g.  C:\Users\milo\Documents\GitHub\MiloCyberCourse
ls                          # courses, grader, guide, README.md, ...
cd courses                  # go in
ls                          # course0-computerFoundations, course1-terminal, ...
cd ..                       # back up
pwd                         # ...\MiloCyberCourse again
```

**You should see** the prompt change after each `cd`. Lost? Close the terminal and open a new one: VS Code starts it in the main course folder again.

## More examples

For those who like to see it once more. These use a made-up folder, so read along and don't type them:

```text
C:\shop\
├── readme.txt
├── orders\
└── photos\
    └── 2025\
```

**1. Which of these is a folder?** In PowerShell, `ls` prints more than names. Look at the *first* letter of each line:

```text
Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----        12/01/2026     09:14                orders
d-----        12/01/2026     09:16                photos
-a----        12/01/2026     09:20            412 readme.txt
```

`d` stands for directory, so you can `cd` into `orders` and `photos`. `readme.txt` starts with `-`: it's a file, so use `cat`. Only a file has a number under Length, its size.

**2. No going sideways.** You're in `orders` and want to go to `photos`:

```text
PS C:\shop\orders> cd photos
Cannot find path 'C:\shop\orders\photos' because it does not exist.
```

The message shows where the shell looked: *inside* `orders`. The folder `photos` is next to it, not in it. First go up with `cd ..`, and then `cd photos`.

**3. A name with a space.** `cd Old letters` gives an error, because the shell sees two arguments (1a). Put quotes around the name: `cd "Old letters"`. Or type `cd Old` and press **Tab**: PowerShell adds the quotes for you.

**4. Now you.** You're in `C:\shop\photos\2025`, and want to read `readme.txt`, using only `cd ..` and `cat`. What do you type?

<details><summary>Answer</summary>

`cd ..` (now in `photos`), `cd ..` again (now in `shop`), and then `cat readme.txt`. `pwd` shows in between where you are.

</details>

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
4. Go back to the main course folder (`cd ..` a few times, checking with `pwd`), then check: `py check.py 1b`

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `Cannot find path ... because it does not exist` | that folder isn't inside the current one | run `ls` to see what's actually here; check spelling |
| `cat : Cannot find path` | the file isn't in the current folder | `ls` first, then `cat` a name you can see |
| `no tests ran` / `0 selected` from pytest | you ran it from inside the maze | `cd ..` back to the main course folder first |

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How do you find a file on a computer that you've never seen, with only three commands?

<details><summary>One good answer</summary><code>pwd</code> to see where you are, <code>ls</code> to see what's there, <code>cd</code> to go further or back. Repeat until you find it.</details>

## Stop point
✅ Good place to stop, or carry on with [1c: paths](../1c_paths/README.md).

## Optional challenge
From the main course folder, run `ls courses\course1-terminal\1b_look_around\maze -Recurse` (PowerShell) or
`ls -R courses/course1-terminal/1b_look_around/maze` (Git Bash, Linux). It lists the whole maze at once. (Not graded.)

---
← [1a: meet the terminal](../1a_meet_the_terminal/README.md) · Next: **[1c: paths →](../1c_paths/README.md)**
