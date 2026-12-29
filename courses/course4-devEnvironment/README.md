# course4: Editor and development environment

[README](../../README.md) › [Courses](../README.md) › **course4: editor and development environment**

You've used VS Code and Python since your first day, mostly by following steps. This course explains what you were doing.
At the end you know your workshop: where a program lives, who runs it, why it can't find its file, and how to look inside while it runs.
You don't write programs here. You get them, read them, change a word or a number, and repair them. [course5](../README.md) starts from zero with writing.

**Before you start:** [course3](../course3-securityFoundations/README.md), and a working [setup](../../guide/SETUP.md).
**Total time:** about 6–8 hours, spread over a few sessions.

```mermaid
flowchart LR
    A["4a<br>the text"] --> B["4b, 4c<br>the editor,<br>the files"] --> D["4d<br>run it"] --> E["4e, 4f<br>what runs it,<br>is it all there?"]
    E --> G["4g<br>it stops with<br>an error"] --> H["4h<br>it runs, but it's<br>wrong"] --> I["4i<br>assessment"]
```

In words: first what a program is, then the editor and your files, then running it. After that comes what stands behind it: the interpreter, the extensions and the setup. The last two lessons are for when something is wrong: with an error message, and without one.

## The lessons

| # | Lesson | You'll learn | Time |
|---|---|---|---|
| 4a | [Source code: a program is a text file](4a_source_code/README.md) | plain text, comments, colors and line numbers | 25–40 min |
| 4b | [VS Code: open the folder, find your way](4b_vs_code/README.md) | the parts of the window, the open folder, the command palette | 30–45 min |
| 4c | [Make, save and find files](4c_files_in_the_editor/README.md) | the dot on the tab, three ways to search, the Timeline | 35–50 min |
| 4d | [Run a program from the editor](4d_run_a_program/README.md) | the Run button, the terminal's folder, Ctrl+C, output into a file | 35–50 min |
| 4e | [Interpreters and extensions](4e_interpreters/README.md) | which Python runs it, and whom you let into your editor | 35–50 min |
| 4f | [Is everything set up?](4f_setup_check/README.md) | the setup check, packages, `requirements.txt` | 35–50 min |
| 4g | [Reading Python's error messages](4g_error_messages/README.md) | tracebacks, six kinds of error, seven repairs | 50–80 min |
| 4h | [A first look at the debugger](4h_debugger/README.md) | breakpoints, one line at a time, the values | 40–60 min |
| 4i | [The assessment](4i_assessment/README.md) | two programs to repair and 18 questions, in two versions | 60–90 min |

## How to work

* Open the **main course folder** in VS Code, and leave it open. Check a lesson from there: `py check.py 4a` (change `4a` to the lesson). A hint, one step at a time: `py check.py 4a --hint`.
* Some programs have to run in their own folder. The page says so.
* A line with `FILLMEIN` marks what isn't done yet. In a program that you repair, delete that line at the end.
* Made a mess? GitHub Desktop: right-click the file → **Discard changes**. It goes back to your last commit.
* The short version of all shortcuts is on [the editor page](../../guide/EDITOR.md).

**Next course:** course5, programming from zero (see the [course list](../README.md)).

## Connects to

* **[course1](../course1-terminal/README.md)**: the current folder and PATH come back in 4b, 4d and 4f, now inside the editor.
* **[course0](../course0-computerFoundations/README.md)**: 0f's four kinds of problem become Python's six errors in 4g; 0b's lookalike names come back as extensions and packages in 4e and 4f.
* **[course2](../course2-networks/README.md)**: the checklist of 2j ("the first step that fails") is how you find a wrong line in 4h.
* **[course3](../course3-securityFoundations/README.md)**: an extension is one more door (3c), and it runs with your rights.
* **course5** uses all of this in every lesson, and takes the debugger further, into loops and functions.
* **[course6](../course6-git/README.md)**: a history of your files that beats the Timeline of 4c.
* **[course8](../course8-linux/README.md)**: `which`, `$PATH`, scripts and an editor in the terminal: the same ideas on Linux.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
