# 1d: Making, copying and moving: mkdir, cp, mv

[README](../../../README.md) › [Courses](../../README.md) › [course1](../README.md) › **1d: making, copying and moving**

**Time:** 25–40 min · **Before you start:** [1c: paths](../1c_paths/README.md)

**Ready?** Can you write the path of a file that is one folder up? If not, reread [1c](../1c_paths/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 1c: you're in <code>C:\Users\milo</code>. Where is <code>Documents\notes.txt</code>?
   <details><summary>Answer</summary><code>C:\Users\milo\Documents\notes.txt</code>: a relative path starts where you are.</details>
2. From 1a: what does the Tab key do in the terminal?
   <details><summary>Answer</summary>It finishes a file or folder name you've started typing.</details>

## Why it matters
Moving forty files by hand takes ten minutes, and one goes to the wrong place. Typed commands do the same thing every time, and later you can save them as a script.

## You will be able to
- make folders and small text files from the terminal
- copy and move files, and know the difference
- undo mistakes safely

## The idea

| Command | Does | Example |
|---|---|---|
| `mkdir <name>` | **m**a**k**e a **dir**ectory (folder) | `mkdir my_project` |
| `cp <from> <to>` | **c**o**p**y: the original stays where it was | `cp inbox\todo.txt my_project\docs\` |
| `mv <from> <to>` | **m**o**v**e: the original is gone from where it was | `mv inbox\report.txt my_project\docs\` |
| `echo <text> > <file>` | write text into a new file | `echo hello > notes.txt` |

These work in PowerShell, Git Bash, macOS and Linux. `mv` also **renames**: `mv old.txt new.txt`.

When the *to* is a folder (ending in `\` makes it clear), the file keeps its name and goes inside that folder.

![cp leaves a.txt in the first folder and adds one in the second; mv takes it out of the first folder](cp-and-mv.svg)

In words: after `cp` the file is in both folders. After `mv` it's only in the second one.

**This folder is a practice area.** Nothing here is important. If you make a mess, GitHub Desktop can undo it: right-click
the changed files → **Discard changes**. That puts this folder back to how it was.

## Demo

**Where:** this lesson's folder. From the main course folder: `cd courses\course1-terminal\1d_build`. **Goal:** one file that you copy, and one that you rename.

```powershell
mkdir practice                 # make a folder
echo hi > practice\a.txt       # make a file in it
cp practice\a.txt practice\b.txt   # copy: now a.txt AND b.txt
mv practice\b.txt practice\c.txt   # rename b.txt to c.txt
ls practice                    # a.txt, c.txt
```

**You should see** `a.txt` and `c.txt`, and no `b.txt`. (To start over, or when you're done, delete the folder with `rm practice -Recurse` in PowerShell, or `rm -r practice` in Git Bash.
**Be careful with `rm`: it doesn't use the Recycle Bin.**)

## More examples

A few cases that surprise people. They're optional, and you can try them in a `practice` folder like the one from the demo.

**1. A copy with another name.** You want to change a list, and keep the old one to be safe:

```text
cp list.txt list-old.txt
```

The *to* isn't a folder here, but a new file name. So you now have two files next to each other. Change `list.txt`, and `list-old.txt` stays as it was.

**2. The folder that wasn't there.** You type `cp list.txt archive`, but you never made a folder called `archive`. There's no error! `ls` shows:

```text
archive
list.txt
```

`archive` is now a *file*, a copy of the list with a strange name. The shell couldn't know that you meant a folder. The repair:

```text
rm archive
mkdir archive
cp list.txt archive\
```

This is why it helps to write the `\` at the end: with `archive\`, PowerShell gives an error if the folder doesn't exist.

**3. Two files, one name.** At work, Kim and Sam each made a `report.txt`. You collect them in the folder `all`:

```text
cp kim\report.txt all\
cp sam\report.txt all\
```

Now `all` has *one* `report.txt`, and it's Sam's. The second copy took the place of the first, without asking. Give them names while you copy: `cp kim\report.txt all\report-kim.txt`, and the same for Sam.

**4. Now you.** There's a folder `done`. What does this do, and what's still in the current folder?

```text
mv photo1.jpg done\beach.jpg
```

<details><summary>Answer</summary>

Two things at once: the file moves into `done`, *and* gets the name `beach.jpg`. In the current folder, `photo1.jpg` is gone. It's still one file, not two.

</details>

## Your turn: tidy the inbox

In this lesson's folder (`1d_build`) there's an `inbox` folder with three files: `report.txt`, `photo.jpg` and `todo.txt`.
Using only the terminal, from inside `1d_build`, make this:

```
1d_build\
├── inbox\
│   └── todo.txt            <- stays here (you COPY it, not move it)
└── my_project\
    ├── notes.txt           <- a new file that contains the word: hello
    ├── docs\
    │   ├── report.txt      <- MOVED here from inbox
    │   └── todo.txt        <- a COPY of inbox\todo.txt
    └── images\
        └── photo.jpg       <- MOVED here from inbox
```

1. `cd` into `courses\course1-terminal\1d_build` (check with `pwd`).
2. Make the folders, move and copy the files, and create `notes.txt`. Check your work with `ls` and `ls my_project\docs`.
3. Open [`answers.txt`](answers.txt), answer the questions, and set `built: yes`. Save.
4. Go back to the main course folder and check: `py check.py 1d`

Every folder you make must contain at least one file, because Git (and so GitHub's grader) ignores empty folders.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `report.txt` is still in `inbox` | you used `cp` instead of `mv` | `rm inbox\report.txt` (now that the copy exists) or Discard changes and redo |
| `Could not find a part of the path` | the folder you're copying into doesn't exist yet | `mkdir` it first |
| `my_project\docs\todo.txt` is missing | the copy went somewhere else | `ls` to find it; `mv` it into place |
| grader: `notes.txt should contain hello` | the file is empty or has other text | `echo hello > my_project\notes.txt` (this replaces its contents) |

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py 1d`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You have one copy of an important file. Do you use `cp` or `mv` to put it in another folder, and why?

<details><summary>One good answer</summary><code>cp</code>: then the original is still there if something goes wrong. Check the copy first. Only then remove the original, if you need to.</details>

## Stop point
✅ Good place to stop, or carry on with [1e: running programs](../1e_run_programs/README.md).

## Optional challenge
Rename `my_project\notes.txt` to `my_project\README.txt` and back again, using `mv` both times. (Not graded.)

---
← [1c: paths](../1c_paths/README.md) · Next: **[1e: running programs →](../1e_run_programs/README.md)**
