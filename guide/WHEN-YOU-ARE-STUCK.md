# When you're stuck

[README](../README.md) › [Start here](START-HERE.md) › **When you're stuck**

The grader can tell you *that* something is wrong, but not always *what kind* of wrong.
Go down this list in order: the early checks are quick and catch most problems. Each one says how to recognise it and what to do.

**Stuck on one question?** Get a hint, one step at a time: `py check.py 0b --hint` (use your lesson's name; [how it works](CHECKING-YOUR-WORK.md#hints-one-step-at-a-time)).

**Rule of thumb:** if you've been stuck for more than twice the lesson's estimated time, stop and ask your mentor.
That means the course skipped a step, and telling us is how it gets fixed.

## 1. Is it a setup problem?

**Signs:** it fails *before* your code runs. Messages like `'py' is not recognized`, `command not found`,
`No module named pytest`, `No such file or directory: ...MiloCyberCourse-solutions`, or the same failure on every lesson at once.

**Try:**
* Run the setup check from the main course folder: `py scripts\check_setup.py`. It tests each tool and says what to do about anything marked `FIX`.
* Close the terminal and open a new one, or restart VS Code. New installs often only show up in new windows.
* Check the two folders are side by side as in [Setup step 3](SETUP.md#3-install-github-desktop-and-download-your-copy).
* Run the checks in [Setup step 5](SETUP.md#5-check-it-worked). If they fail, it's setup, not you: ask your mentor.

## 2. Are you in the right folder?

**Signs:** `can't open file`, `No such file or directory`, or the grader finds no tests (`no tests ran`, `0 selected`).

**Try:** look at the [prompt](../courses/course0-computerFoundations/GLOSSARY.md#prompt). It shows the
[current folder](../courses/course0-computerFoundations/GLOSSARY.md#current-folder).
Run the grader from the main `MiloCyberCourse` folder. Run a lesson's program either from there with its full path
(`py courses\...\file.py`), or with VS Code's ▶ button, which handles the folder for you.

## 3. Is it a typo or a syntax error?

**Signs:** `SyntaxError`, `IndentationError`, `NameError: name '...' is not defined`, or the program stops on the very first line.

**Try:** read the [error message](../courses/course0-computerFoundations/GLOSSARY.md#error-message) from the bottom up.
The last line says what went wrong, and the line above it gives the file and line number. Look at that line *and the one before it*
for a missing `)`, `:` or quote, a misspelled name, or uneven indentation. VS Code underlines many of these in red.

## 4. Did you misread the lesson?

**Signs:** your program runs fine, but the grader says FAIL with a hint like `should be 50` or `expected output ...`.

**Try:** re-read the lesson's "Your turn" section word by word. Output usually has to match *exactly*: spaces, capital letters, punctuation, the order of lines.
Run your program yourself on the input from the hint and compare the result with what the hint expected.

## 5. Is a concept missing?

**Signs:** you can't even start, or you don't know what a word in the lesson means.

**Try:** look up the word in the [Glossary](../courses/course0-computerFoundations/GLOSSARY.md), and re-read the lessons listed in "Before you start". Under each word are related words and the lesson that teaches it.
If the lesson uses something no earlier lesson taught, **that's the course's fault, not yours.** Tell your mentor, or write it down with `py feedback.py 0a` (use your lesson's name).

**You knew it once, but it's gone?** That's normal. `py review.py --status` shows which lessons are worth rereading, and `py review.py` brings the ideas back a few at a time ([how it works](CHECKING-YOUR-WORK.md#your-daily-review-5-minutes)).

## 6. Is it just too advanced right now?

**Signs:** you've done all of the above and still have no idea.

**Try:** stop. Note down where you got stuck with `py feedback.py 0a` (use your lesson's name; [how it works](CHECKING-YOUR-WORK.md#tell-us-how-the-lesson-went-1-minute)), and bring it to your next mentor session.
Don't skip ahead on your own: on the beginner path, later lessons build on earlier ones.

## Asking for help (works for mentors and for the internet)

Say:
1. which lesson, and what you were trying to do,
2. what you typed or ran,
3. what happened: copy the **whole** error message or grader row, not just "it doesn't work",
4. what you've already tried from the list above.

## Learning more on your own

Good, free places to read more about a topic after a lesson has introduced it:

* [W3Schools](https://www.w3schools.com/python/), short Python examples you can run in the browser
* [Python's official tutorial](https://docs.python.org/3/tutorial/)
* Free university material, like [MIT OpenCourseWare](https://ocw.mit.edu/)
* YouTube tutorials (pick recent, well-liked ones) and No Starch Press books
* A web search for the **last line of your error message**, in quotes

---

← [Checking your work](CHECKING-YOUR-WORK.md) · Next: **[Getting updates →](GETTING-UPDATES.md)**
