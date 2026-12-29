# 8h: Variables and a first script

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8h: variables and a first script**

**Time:** 40–60 min · **Before you start:** [8g: processes, and how to stop them](../8g_processes/README.md)

**Ready?** Can you make a file executable with `chmod`? If not, reread [8d](../8d_permissions/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8g: what's the difference between <code>kill</code> and <code>kill -9</code>?
   <details><summary>Answer</summary>The first one asks the program to stop. The second one ends it at once.</details>
2. From 1f: what is PATH?
   <details><summary>Answer</summary>A list of folders. The shell looks there for the program that you typed.</details>
3. From 6j: why doesn't a password belong in a program?
   <details><summary>Answer</summary>Everybody who can read the program, or its history in Git, has it.</details>

## Why it matters
What you type three times, you can write down once. A script is just that: your commands in a file. Administrators live on them, and attackers too, so you should be able to read one.

## You will be able to
- use and set variables
- write a script of four lines, and run it
- say why quotes matter

## New words
- **[environment variable](../../course0-computerFoundations/GLOSSARY.md#environment-variable)**: a named value that programs can read, like PATH or HOME.

## The idea

**1. A name for a value.**

```bash
city="Rome"            # make one. No spaces around the =
echo $city             # use it: with a $ in front
echo $HOME $USER $PATH # some are there already
```

`echo` shows a text. The shell puts the value in the place of `$city` *before* it runs the command.

**2. Who can see it?** A variable that you make like that belongs only to this shell. With `export`, programs that you start from here get a copy:

```mermaid
flowchart LR
    T["your shell<br>city=Rome<br>export TEAM=blue"] -->|"starts"| P["a program<br>TEAM=blue<br><i>(no city)</i>"]
    N["another window"] -.- X["knows neither"]
```

In words: the program gets a copy of what you exported, and nothing else. Another window knows nothing about it. When you close this one, both are gone. (To keep one, put the line in the file `~/.bashrc`.)

This is how a program gets its settings, and often its secrets (6j): the program is public, and the value is only on this server. It isn't perfect: root, and the same user, can read a process's variables.

**3. A script** is a text file with commands. This one saves your photos to a stick:

```bash
#!/bin/bash
# Copies the holiday photo, with today's date in its name.
mkdir -p "$STICK"
cp photo.jpg "$STICK/photo-$(date +%F).jpg"
echo "Done"
```

* The **first line** says which program reads the rest. It has to be the very first.
* A line with `#` is for people.
* `mkdir -p` makes the folder, and doesn't complain when it's there already.
* `$(date +%F)` is replaced by what that command prints: `2026-12-31`.
* **The quotes.** If `STICK` is `/mnt/my stick`, then without quotes the shell sees *two* names. With `cp`, that's an error. With `rm -r`, it deletes the wrong things. So: always `"$NAME"`.

Give it the `x` (8d), and start it with the variable in front: `STICK=~/stick ./save-photo.sh`.

## More examples

Short scripts to read, if you like. What they print is real.

**1. A typing mistake in a name.** The file `hello.sh`:

```
guest="Nora"
echo "Hello $guest"
echo "Hello $gust"
```

It prints:

```
Hello Nora
Hello
```

There's no variable `gust`, and bash doesn't complain. It puts *nothing* in its place. With `echo` that's harmless. In `rm -r "$folder/old"`, an empty `folder` turns it into `rm -r "/old"`: a different place, right at the top of the tree. So show the value with `echo` before you delete anything with it.

**2. Who can see it?** The script `show.sh` has one line under the `#!/bin/bash`: `echo "The team is $TEAM"`.

| You type | It prints |
|---|---|
| `TEAM=blue`, then `./show.sh` | `The team is ` and nothing after it |
| `export TEAM`, then `./show.sh` | `The team is blue` |

The first time, only your shell knew the name. The script is a program that you *start*, so it only gets what's exported.

**3. Only for this one run.** In a new window, where `TEAM` doesn't exist, you type `TEAM=red ./show.sh`, and then `echo "Here: $TEAM"`:

```
The team is red
Here:
```

Written in front, on the same line, the value belongs only to that one program. Your shell never gets it. That's handy for settings that you want to try once.

**4. Now you.** This script (made up) runs on Monday at 9:00, on Monday at 17:00 and on Tuesday at 9:00. How many files are in `copies` on Tuesday evening, and what is lost?

```
#!/bin/bash
mkdir -p copies
cp orders.txt "copies/orders-$(date +%F).txt"
```

<details><summary>Answer</summary>

Two. `date +%F` only has the day in it, so Monday's second run writes over the file of the first one. Monday morning's version is lost. If you need both, the name needs the time as well. Nothing warns you about this: the script works without an error, all three times.

</details>

## Try it

```bash
echo $HOME
echo $PATH
city="Rome"
echo "I live in $city"
date +%F
echo "Today is $(date +%F)"
```

**You should see** your home folder, a list of folders with `:` between them (1f had `;`), and then two sentences with the values filled in.

## Your turn

1. In Ubuntu: `cd ~/course/courses/course8-linux`, `python3 linux_lab.py start 8h`, and go there with the `cd` line that you see.
2. Write the script `save-notes.sh`. Open it with `nano save-notes.sh` (a small editor: `Ctrl+O` and Enter saves, `Ctrl+X` leaves). It should:
   * make the folder that's in the variable `BACKUP_DIR`,
   * copy `notes.txt` into it, as `notes-` and today's date and `.txt`, like `notes-2026-12-31.txt`,
   * say `Saved` at the end.
3. Make it executable, and try it: `BACKUP_DIR=~/my-backup ./save-notes.sh`, and then `ls ~/my-backup`.

There's no fixed folder in the script: the checker will try it with other folders, and one has a space in its name.

**Check the folder** as often as you like, from inside it: `./check`. When everything has an `x`, you get a code.

Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8h`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `command not found`, for `city = "Rome"` | there are spaces around the `=` | `city="Rome"` |
| `bad interpreter: /bin/bash^M` | the file was saved with Windows line ends | in VS Code, bottom right: CRLF, change it to LF. Or use `nano` |
| `mkdir: cannot create directory ''` | the variable is empty | put `BACKUP_DIR=...` in front, on the same line |
| `Permission denied` | no `x` | `chmod u+x save-notes.sh` |

## Explain it back
You get a script from somebody, and should run it with sudo. What do you do first?

<details><summary>One good answer</summary>Read it: <code>less script.sh</code>. What does it download, what does it delete, and which files does it change? If you can't say what a line does, ask before you run it.</details>

## Stop point
✅ Good place to stop, or carry on with [8i: services and ports](../8i_services/README.md).

## Optional challenge
Let your script also count how many copies there are, with `ls "$BACKUP_DIR" | wc -l`. (Not graded.)

---
← [8g: processes, and how to stop them](../8g_processes/README.md) · Next: **[8i: services and ports →](../8i_services/README.md)**
