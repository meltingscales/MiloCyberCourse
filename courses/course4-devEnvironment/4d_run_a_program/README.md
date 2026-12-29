# 4d: Run a program from the editor

[README](../../../README.md) › [Courses](../../README.md) › [course4](../README.md) › **4d: run a program from the editor**

**Time:** 35–50 min · **Before you start:** [4c: make, save and find files](../4c_files_in_the_editor/README.md)

**Ready?** Can you go into a lesson's folder with <code>cd</code>, and back? If not, reread [1b](../../course1-terminal/1b_look_around/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 4c: what does a dot on a file's tab in VS Code mean?
   <details><summary>Answer</summary>The last changes aren't saved: they're on the screen, but not on the disk.</details>
2. From 1e: why can the same program work in one folder, and fail in another?
   <details><summary>Answer</summary>When it opens a file by its plain name, it looks in the current folder: the one that the terminal is in.</details>
3. From 1a: which keys stop a command that doesn't end?
   <details><summary>Answer</summary>Ctrl+C.</details>

## Why it matters
A program that "suddenly" can't find its file, or one that hangs, looks broken. Usually it isn't. If you know which folder it runs in and how to stop it, you stay in charge.

## You will be able to
- run a program in two ways, and say what's the same about them
- repair the "it can't find its file" problem
- stop a program, and keep its output in a file

## New words
You need no new ones. The [current folder](../../course0-computerFoundations/GLOSSARY.md#current-folder) does all the work here.

## The idea

**1. Two ways, one thing.** With a `.py` file open, you can
* press the **Run** button (the triangle, top right), or
* type `py` and the file's name in the terminal, like in 1e.

The button is a shortcut that *types a command into the terminal for you*. Look at it once. It's long, but it has the same two parts: the path of the Python program, and the path of your file. The output shows up in the terminal in both cases.

One small difference: the button saves the file first. When you type `py`, Python reads what's on the disk, so save it yourself (4c).

**2. Both run in the terminal's folder.** The button does *not* go to the folder of your program. If the terminal is in the main course folder, it stays there. That's fine for most programs. It isn't for one that opens a file by its plain name (1e again).

```mermaid
flowchart TD
    P["menu.py opens the file prices.txt<br>both are in the folder C:\cafe"]
    P --> A["terminal in C:\ <br>Run button, or py cafe\menu.py"] --> A2["looks for C:\prices.txt"] --> A3["FileNotFoundError"]
    P --> B["terminal in C:\cafe<br>Run button, or py menu.py"] --> B2["looks for C:\cafe\prices.txt"] --> B3["works"]
```

In words: the program is the same, and the way you start it doesn't matter. What counts is the terminal's folder. In `C:\` it looks for `C:\prices.txt`, which isn't there. In `C:\cafe`, it works.

So go to the program's folder first. Two ways:
* `cd` to it, as always, or
* right-click the folder in the explorer → **Open in Integrated Terminal**. You get a new terminal that's already there.

And when you're done, `cd` back to the main folder for the grader (or close that terminal with the trash can icon).

**3. Stopping a program.** Some programs take long, and some never end: they wait for something, or go round in circles. The prompt doesn't come back. Click into the terminal and press **Ctrl+C**. A Python program then ends with an error called `KeyboardInterrupt`. That's no mistake in the program. It means: "somebody pressed keys to stop me".

If even that doesn't help, click the trash can icon of the terminal. That ends the terminal and everything in it.

**4. The output is gone, unless you keep it.** What a program prints is only on the screen. It isn't saved anywhere, and running a program never changes its source code. To keep the output, send it into a file with `>`, as you did with `echo` in 1d:

```powershell
py menu.py > lunch.txt
```

Now the terminal stays empty, because everything went into the file. Each run writes the file *new*, so the old content is gone.

## Demo

**Where:** the terminal, in this lesson's folder: `cd courses\course4-devEnvironment\4d_run_a_program`. **Goal:** stop a program in the middle.

[`demo.py`](demo.py) prints one line, sleeps for 60 seconds, and prints another one. Start it with `py demo.py`, and press **Ctrl+C** before the minute is over. **You should see** something like this:

```
I'm going to sleep for a minute.
Traceback (most recent call last):
  File "C:\...\4d_run_a_program\demo.py", line 4, in <module>
    time.sleep(60)
KeyboardInterrupt
```

`Good morning!` never comes, because the program never got to that line. It was stopped in line 4.

(`import time` in the program means "I want to use the toolbox called time". `time.sleep(60)` is the tool that waits 60 seconds.)

## More examples

Extra cases about the terminal's folder. Read the ones you're unsure about.

**1. Where does the new file land?** The terminal's folder counts for writing too:

| Terminal is in | You type | The file is then |
|---|---|---|
| `C:\cafe` | `py menu.py > today.txt` | `C:\cafe\today.txt` |
| `C:\` | `py cafe\menu.py > today.txt` | `C:\today.txt` |
| `C:\` | `py cafe\menu.py > cafe\today.txt` | `C:\cafe\today.txt` |

In the second row, the program is in `cafe`, but the list isn't. "It wrote no file!" often means: it's in the folder where you were.

**2. You forgot the file's name.** You type only `py` and press Enter. The prompt changes to `>>>`, and commands like `cd` give strange errors. Nothing is broken: you're now talking to Python itself, and it waits for Python lines. Type `exit()` and press Enter, and the normal prompt is back.
(**Ctrl+C** doesn't help here. Python only says `KeyboardInterrupt` and goes on waiting.)

**3. No error, and still wrong.** The folder `C:\cafe` has `menu.py` and `prices.txt`. A folder in it, `C:\cafe\2019`, has an old `prices.txt`. The terminal is in `C:\cafe\2019`, and somebody types `py ..\menu.py`.
The program starts, finds *a* `prices.txt` where it looks, and prints the menu, with the prices of 2019. This is worse than `FileNotFoundError`, because nobody warns you. Before you send a result to somebody, look at the prompt.

**4. Now you.** A log checker prints 200 lines, and you want to give them to a colleague in a file. You type `py logcheck.py > monday.txt`, and on Tuesday the same command again. How many lines are in the file on Tuesday evening if it printed 150 that day, and what would you do differently?

<details><summary>Answer</summary>

150. The second run writes the file new, so Monday's 200 lines are gone. Use another name for each day: `py logcheck.py > tuesday.txt`.

</details>

## Your turn

[`order.py`](order.py) calculates an order. It reads the customer's name from the file `customer.txt`.

1. Go back to the main course folder with `cd ..\..\..`. Open `order.py` and press the **Run** button. Read the last line of the error.
2. Go to this lesson's folder again, and run it there. Now it works.
3. The customer wants 45 boxes. Change that number in `order.py`, save, and run it again.
4. Keep the output in the folder `out`, which is inside this lesson's folder: `py order.py > out\order.txt`. Open that file and look.
5. Run [`slow_backup.py`](slow_backup.py). It gets stuck after a few seconds. Stop it.

Answer the questions in [`answers.txt`](answers.txt), save, go back to the main course folder, and check: `py check.py 4d`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `FileNotFoundError: ... 'customer.txt'` | the terminal is in another folder than the program | `cd` to this lesson's folder, and run it there |
| you typed a command and nothing happens | the last program is still running | **Ctrl+C**, then type it again |
| **Ctrl+C** does nothing | the cursor isn't in the terminal | click into the terminal first |
| `out\order.txt` is empty | the program stopped with an error, so it printed nothing | run it without `>` to see the error |
| `Could not find a part of the path` | there's no folder `out` where you are | go to this lesson's folder first |

If you've been at this for more than 100 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

"With the Run button it can't find `prices.txt`, but the file is right next to the program!" What do you say?

<details><summary>One good answer</summary>The program looks in the terminal's folder, not in its own. Go to the folder of the program in the terminal, and run it there.</details>

## Stop point
✅ Good place to stop, or carry on with [4e: interpreters and extensions](../4e_interpreters/README.md).

## Optional challenge
Start `slow_backup.py`, open the Task Manager (0d), and find the Python process on the **Details** tab. Stop the program, and look again. (Not graded.)

---
← [4c: make, save and find files](../4c_files_in_the_editor/README.md) · Next: **[4e: interpreters and extensions →](../4e_interpreters/README.md)**
