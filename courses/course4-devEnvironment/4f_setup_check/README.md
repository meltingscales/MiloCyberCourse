# 4f: Is everything set up?

[README](../../../README.md) › [Courses](../../README.md) › [course4](../README.md) › **4f: is everything set up?**

**Time:** 35–50 min · **Before you start:** [4e: interpreters and extensions](../4e_interpreters/README.md)

**Ready?** Can you say which Python version <code>py</code> starts on your PC? If not, reread [4e](../4e_interpreters/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 4e: what may a VS Code extension do with your files?
   <details><summary>Answer</summary>Everything that you may do. It runs with your rights.</details>
2. From 4b: in which folder does VS Code's terminal start?
   <details><summary>Answer</summary>In the folder that's open in VS Code: the name at the top of the explorer.</details>
3. From 0c: what's the difference between downloading and installing?
   <details><summary>Answer</summary>Downloading only puts a file on your disk. Installing runs it, copies its parts to the right places and makes the program ready to use.</details>

## Why it matters
A setup problem looks exactly like "I'm too stupid for this", and it isn't. The setup check tells the two apart in ten seconds. Help desks work the same way: check the basics in a fixed order, *before* anybody guesses.

## You will be able to
- read the setup check, and repair what it finds in the right order
- say what a package is, and where the course's list of packages is
- explain why a package can be installed, and still be missing

## New words
- **[package](../../course0-computerFoundations/GLOSSARY.md#package)**: code by somebody else, which you can install and use in your programs.
- **[requirements.txt](../../course0-computerFoundations/GLOSSARY.md#requirementstxt)**: a list of the packages that a project needs.

## The idea

**1. The setup check goes through a list, from the top.** You used it on your first day. Now you can read it. This is one entry:

```
[ FIX  ] Git: not found
         what it's for: GitHub Desktop and the grader use it to track your work
         next step: install GitHub Desktop and Git (guide/SETUP.md), then open a NEW terminal
```

Four things: a mark, what was tested and what it found, why you need it, and *one* next step. The marks:

| Mark | It means |
|---|---|
| `OK` | it's there |
| `FIX` | it's missing or wrong, and you need it. Do the next step |
| `skip` | it's missing or not found, but the check passes without it |

And what it tests, in this order:

| | Why |
|---|---|
| Python 3.12 or newer | runs your programs and the grader (4e) |
| the terminal is in the main course folder | all commands on these pages start there (4b) |
| Git | keeps the history of your files (course6) |
| your own copy (fork) of the course | the place on GitHub where your work goes |
| pytest | a package: the grader is built with it |
| the reference solutions, next to the course | the grader compares your results with them |
| VS Code (`skip` is possible) | the check only looks for the *command* `code`. VS Code can work without it |

**Repair from the top, one at a time.** The upper things carry the lower ones: without the right Python, the packages can't be right either.

```mermaid
flowchart LR
    C["run the check"] --> Q{"any FIX?"}
    Q -->|"no"| D["All set."]
    Q -->|"yes"| F["do the next step<br>of the TOP one"] --> N["open a new terminal"] --> C
```

In words: run the check. If something says `FIX`, do the next step of the first one, open a new terminal, and run the check again. Go round until it says "All set."

Why the new terminal? A terminal reads PATH when it starts (1f). An old one doesn't know about programs that were installed after that.

**2. Packages, and the shopping list.** Python comes with a lot, but not with everything. People publish **packages** on a public website, PyPI. **pip** is the program that gets them and installs them. This course has a shopping list for pip, the file `requirements.txt` in the main folder:

```
pytest>=8
pandas>=2.2
matplotlib>=3.8
openpyxl>=3.1
```

One package per line. `>=` means "this version or newer". This command installs everything on the list, and skips what's there already:

```powershell
py -m pip install -r requirements.txt
```

`-r` means "read the list from this file". (Every program here is one that you know: `py` starts Python, and `-m pip` tells it to run pip.)

A package is code from the internet, and it runs with your rights, like an extension (4e). There are attackers who publish packages with *nearly* the right name, and wait for typos. So copy the names, or use a list like this one. Never "try out" a spelling.

**3. A package belongs to one Python.** Each installed Python has its own packages. If you install a new Python, it starts empty. pip installs for the Python that you call it with, so `py -m pip` is always for the one that `py` starts.

When a program says `ModuleNotFoundError: No module named 'pandas'`, it has one of two causes. The package isn't installed at all, or it's installed for *another* Python than the one that runs your program (4e).

(Some projects have a **[virtual environment](../../course0-computerFoundations/GLOSSARY.md#virtual-environment)**, a folder `.venv` with packages for that project only. On Linux, this course uses one. On Windows, you don't need it here.)

## More examples

A few more messages to read, if you want the practice.

**1. One entry, taken apart.** Lea's check shows this:

```
[ FIX  ] Reference solutions, next to the course: looked in C:\work\MiloCyberCourse\.solutions, C:\work\MiloCyberCourse-solutions
         what it's for: the grader compares your results with them (don't open them!)
         next step: clone meltingscales/MiloCyberCourse-solutions into C:\work (guide/SETUP.md, step 3)
```

After the name stands *where it looked*. Lea has the solutions, but in `C:\Users\lea\Documents`. So they aren't missing, they're in another place. She moves the folder to `C:\work`, and the mark becomes `OK`. Reading the detail saved her a download.

**2. Is my version enough?** `>=` compares versions as in 4e, not as decimal numbers:

| The list says | You have | Enough? |
|---|---|---|
| `pandas>=2.2` | 2.10.0 | yes: 10 is more than 2 |
| `openpyxl>=3.1` | 3.0.10 | no: 0 is less than 1. The 10 doesn't count any more |
| `matplotlib>=3.8` | 4.0.1 | yes: 4 is more than 3 |

**3. A tip from a forum.** "Just run `py -m pip install colour-prnt`, it fixes everything." Go through it slowly. Who wrote the package? You don't know. Is the name spelled right? It looks as if a letter is missing. What may it do on your PC? Everything that you may. And do you need it? Your problem was a red `FIX`, and the check already told you the next step. So: don't run it.

**4. Now you.** The check says "All set." In the terminal, `py chart.py` draws a chart. With the Run button, the same file stops with `No module named 'matplotlib'`. Is something wrong with the setup check?

<details><summary>Answer</summary>

No. The check was run with `py`, so it looked at the Python that `py` starts, and that one has matplotlib. The Run button uses the Python that VS Code has selected (4e), and that's another one, without the package. Compare the version at the bottom right with `py --version`, and select the same one.

</details>

## Try it

**Where:** the main course folder.

```powershell
py scripts\check_setup.py
py -m pip list
```

**You should see** seven entries, and a last line that says how many things there are to fix, or that everything is fine. The second command lists all packages of your Python. Can you find `pytest`?

Now make it fail on purpose: go one folder up with `cd ..`, and run `py MiloCyberCourse\scripts\check_setup.py`. Which mark changed? Go back with `cd MiloCyberCourse`.

## Your turn

1. Run the check on your own PC, and repair what it finds.
2. Read the checks of three colleagues: [`setup-ana.txt`](setup-ana.txt), [`setup-ben.txt`](setup-ben.txt) and [`setup-cleo.txt`](setup-cleo.txt).
3. Somebody typed a shopping list by hand, and pip doesn't like it. Read [`pip-messages.txt`](pip-messages.txt), and repair [`practice-requirements.txt`](practice-requirements.txt). There are two mistakes. Only repair the file, don't install from it. Delete the line with `FILLMEIN` when you're done.
4. Answer the questions in [`answers.txt`](answers.txt), save, and check: `py check.py 4f`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the same `FIX` again, after installing | the terminal is older than the installation | close it, open a new one, run the check again |
| `Could not open requirements file` | the terminal isn't in the main course folder | `cd` there first |
| `pip` is not recognized | pip isn't on PATH | use `py -m pip` in place of `pip` |
| `No module named 'pytest'`, but it's installed | it belongs to another Python | `py -m pip install -r requirements.txt` installs it for the right one |

If you've been at this for more than 100 minutes, stop and ask your mentor; that's information, not failure. For setup problems, ask even earlier.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why do you repair the top `FIX` first, and not the easiest one?

<details><summary>One good answer</summary>The lower ones depend on the upper ones. If I install the packages first and the new Python afterwards, the new Python doesn't have them, and I do it twice.</details>

## Stop point
✅ Good place to stop, or carry on with [4g: error messages](../4g_error_messages/README.md).

## Optional challenge
Open `scripts\check_setup.py`. You can't read all of it yet. But can you find the line that asks for version 3.12? (Not graded. Don't change it.)

---
← [4e: interpreters and extensions](../4e_interpreters/README.md) · Next: **[4g: error messages →](../4g_error_messages/README.md)**
