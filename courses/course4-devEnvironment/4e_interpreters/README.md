# 4e: Interpreters and extensions

[README](../../../README.md) › [Courses](../../README.md) › [course4](../README.md) › **4e: interpreters and extensions**

**Time:** 35–50 min · **Before you start:** [4d: run a program](../4d_run_a_program/README.md)

**Ready?** Can you run a program from its own folder in the terminal? If not, reread [4d](../4d_run_a_program/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 4d: you press VS Code's Run button. In which folder does the program look for its files?
   <details><summary>Answer</summary>In the terminal's current folder. The button doesn't go to the program's folder.</details>
2. From 0e: what does least privilege mean?
   <details><summary>Answer</summary>Give everybody and every program only the rights they need, so that a mistake or an attack does less damage.</details>
3. From 1f: the shell finds two programs called <code>py</code>. Which one does it start?
   <details><summary>Answer</summary>The first one it finds, going through the folders of PATH in order.</details>

## Why it matters
"It works in the terminal, but not with the button" has one usual cause: two different Pythons. And the second half of this lesson is about trust. An extension for your editor is a program from a stranger, which can read everything you can read. There have been malicious ones.

## You will be able to
- say which Python runs your program, and choose another one
- install an extension from the right publisher
- say what an extension may do on your PC

## New words
- **[interpreter](../../course0-computerFoundations/GLOSSARY.md#interpreter)**: a program that reads source code and does what it says.
- **[extension](../../course0-computerFoundations/GLOSSARY.md#extension-vs-code)**: an add-on for VS Code, made by Microsoft or by anybody else.

## The idea

**1. The interpreter runs your text.** Your `.py` file does nothing by itself (4a). `python.exe` reads it and does it, line by line. That program is the **interpreter**. It's an ordinary installed program, so there can be several on one PC: 3.8 from an old project, 3.14 from last week.

The version matters, because new versions understand things that old ones don't. This course needs **3.12 or newer**. Careful when you compare: 3.12 is *newer* than 3.9. It's version "three, twelve", not a number with a decimal point.

**2. Who chooses?** That's the point: *two* places choose.

| You start it with | The interpreter is |
|---|---|
| `py demo.py` in the terminal | the one that `py` picks by default |
| the **Run** button | the one that VS Code has selected |

```mermaid
flowchart LR
    F["your program<br>demo.py"] --> T["terminal: py"] --> A["Python 3.14<br><i>the default of py</i>"]
    F --> R["VS Code: Run button"] --> B["Python 3.8<br><i>shown at the bottom right</i>"]
```

In words: the same file goes to two different interpreters. On this example PC, the terminal uses 3.14, and VS Code has an old 3.8 selected. A program can then work in one place and fail in the other.

How you see it:
* `py --version` shows the version that `py` starts.
* `py -0` (a zero) shows *all* Pythons that `py` knows, one per line. The one with the star `*` is the default.
* In VS Code, open a `.py` file and look at the **bottom right**: there's the version of the selected interpreter.

How you change it in VS Code: click on that version, or open the command palette and choose **Python: Select Interpreter**. Then pick 3.12 or newer from the list. (In the terminal, `py -3.12 demo.py` uses that version just once.)

(On a Mac or Linux there's no `py`. Use `python3 --version` there.)

**3. Extensions teach VS Code new things.** VS Code itself knows little about Python. The **Python** extension by Microsoft brings the Run button, the choice of the interpreter, the red underlines and the debugger. To install one: click the icon with the squares on the left (**Ctrl+Shift+X**), search, look at it closely, and press **Install**.

"Look closely", because an extension runs **with your rights**. It's not in a cage. It can read and change every file that you can, start programs, and send data over the internet. It's software from the internet, like in 0c, only with a friendlier button.

**4. Check before you install.** Search for a name, and you find ten things with nearly the same name and the same picture. Anybody can call their extension "Python". So look at:

* the **identifier**: `publisher.name`, for example `ms-vscode.powershell`. It's the exact one, letter by letter (lookalikes, 0b and 3h);
* the **publisher**, and the **blue check mark** next to it. The mark proves that this publisher owns the domain name that is shown. It does *not* say that anybody tested the extension, or that it's safe;
* the number of **installs**, its age and the reviews. Millions of installs over years are a good sign. "New, and 300 installs" isn't proof of anything bad, but why be the one who tries it?
* whether it **fits**: does it do things that its job doesn't need?

And the best question comes first: *do I need it?* Every extension is one more door (attack surface, 3c). For this course, the ones that VS Code suggests when you open the folder are enough.

An extension can also *become* bad later, with an update, when somebody buys it or steals the publisher's account. If a colleague's extension suddenly does strange things: turn it off, uninstall it, and tell somebody (3h).

## Try it

**Where:** the terminal, in this lesson's folder: `cd courses\course4-devEnvironment\4e_interpreters`.

```powershell
py --version
py -0
py demo.py
py version_check.py
```

**You should see** your version, then a list, and then the interpreter introducing itself. On an example PC, `demo.py` printed:

```
I'm Python 3.12.10
My program file is C:\Users\milo\AppData\Local\Programs\Python\Python312\python.exe
```

Now open [`demo.py`](demo.py) and press the **Run** button. Are both lines the same as before? If not, you've found two Pythons. Select the one that you want in VS Code.

`version_check.py` tells you a code word if your Python is new enough.

Then open the extensions view (**Ctrl+Shift+X**) and type `@installed`. Click on **Python**, and find its identifier and its publisher.

## Your turn

1. Read [`pythons.txt`](pythons.txt): Ben's program works in one place, and not in the other.
2. Read [`extensions.txt`](extensions.txt): four extensions, and not all of them deserve your trust.
3. Answer the questions in [`answers.txt`](answers.txt), save, and check from the main course folder: `py check.py 4e`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| no version at the bottom right | no `.py` file is open, or the Python extension is missing | open one. If it's still not there, install the extension |
| `py` is not recognized | Python isn't installed, or the terminal is older than the installation | open a new terminal (1f), then run the setup check (4f) |
| "3.9 is newer than 3.12" | versions aren't decimal numbers | compare the part after the dot as a whole number: 12 is more than 9 |
| the list of interpreters is empty | VS Code hasn't found one | command palette → **Developer: Reload Window**, and look again |

If you've been at this for more than 100 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A colleague says: "It has the blue check mark, so it's safe." What do you answer?

<details><summary>One good answer</summary>The mark only says who the publisher is: they own that domain name. It doesn't say what the extension does. It still runs with your rights, so also look at the installs, the reviews and whether you need it.</details>

## Stop point
✅ Good place to stop, or carry on with [4f: is everything set up?](../4f_setup_check/README.md).

## Optional challenge
Go through your installed extensions. Is there one that you don't use? Uninstall it. One door less. (Not graded.)

---
← [4d: run a program](../4d_run_a_program/README.md) · Next: **[4f: is everything set up? →](../4f_setup_check/README.md)**
