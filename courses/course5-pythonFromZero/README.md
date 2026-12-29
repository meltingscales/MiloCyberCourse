# course5: programming from zero (Python)

[README](../../README.md) › [Courses](../README.md) › **course5: programming from zero**

You've never written a program? That's where this course starts. One idea per lesson, in small steps, and nothing is used before it has been explained. At the end you have written a slot machine, and you can read a log with a program of your own.

**Before you start:** [course4](../course4-devEnvironment/README.md): you can open the course folder in VS Code, run a `.py` file, and read an error message.
**Total time:** about 18–30 hours, spread over several weeks. One lesson a day is a good speed.
**With your mentor:** the checkpoint at the end, and any lesson that takes more than twice its time.

```mermaid
flowchart TB
    subgraph one ["The building blocks"]
        direction LR
        A["5a to 5d<br>show, calculate,<br>remember"] --> B["5e, 5f<br>ask the<br>user"] --> C["5g, 5h<br>decide"] --> D["5i, 5j, 5k<br>lists and<br>loops"]
    end
    subgraph two ["Putting it together"]
        direction LR
        E["5l, 5m<br>functions"] --> F["5n, 5o<br>dictionaries,<br>tuples, sets"] --> G["5p, 5q, 5r<br>errors, modules,<br>files"] --> H["5s, 5t<br>build and<br>repair"]
    end
    subgraph three ["Show it"]
        direction LR
        I["5u<br>slot machine"] --> J["5v, 5w<br>windows<br>(optional)"] --> K["5x<br>assessment"]
    end
    one --> two --> three
```

In words: the first half gives you the building blocks: values, questions, decisions, lists and loops. The second half is about putting them together: functions, better ways to store things, files, and finding mistakes. The slot machine uses nearly all of it. The two lessons about windows are optional, and the assessment checks what stuck.

## The first half: the building blocks

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| 5a | [print](5a_print/README.md) | lines on the screen, quotes, comments | 25–40 min |
| 5b | [Numbers and text](5b_numbers_and_text/README.md) | `42` or `"42"`, and asking Python directly (the REPL) | 35–60 min |
| 5c | [Variables](5c_variables/README.md) | a name for a value, and f-strings | 30–45 min |
| 5d | [Operators](5d_operators/README.md) | `//` and `%`, and money with two decimals | 30–50 min |
| 5e | [input](5e_input/README.md) | asking a question, and cleaning up the answer | 30–45 min |
| 5f | [Text into numbers](5f_converting/README.md) | `int` and `float`, brackets inside brackets | 35–55 min |
| 5g | [Comparisons, True and False](5g_comparisons/README.md) | `==`, `>=`, and the border | 30–45 min |
| 5h | [if, elif, else](5h_if_else/README.md) | decisions, `and`, `or`, `not` | 35–60 min |
| 5i | [Lists](5i_lists/README.md) | many values under one name, `append`, `in`, `split` | 35–60 min |
| 5j | [for loops](5j_for_loops/README.md) | the same step for every entry, counting and adding up | 40–65 min |
| 5k | [while loops](5k_while_loops/README.md) | as long as something is true, `break` | 35–60 min |

## The second half: putting it together

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| 5l | [Functions](5l_functions/README.md) | your own instructions, written once and used often | 35–55 min |
| 5m | [Parameters and return values](5m_return_values/README.md) | what goes into a function, and what comes out | 45–70 min |
| 5n | [Dictionaries](5n_dictionaries/README.md) | looking something up by its name | 45–70 min |
| 5o | [Tuples and sets](5o_tuples_sets/README.md) | values that belong together, and no duplicates | 40–60 min |
| 5p | [Errors and exceptions](5p_exceptions/README.md) | a program that survives a wrong answer. Two milestones | 90–150 min |
| 5q | [Imports and modules](5q_modules/README.md) | using code from other files | 45–70 min |
| 5r | [Reading and writing files](5r_files/README.md) | going through a log, and saving a result | 45–70 min |
| 5s | [A big problem in small functions](5s_small_functions/README.md) | where to start when a task is too big | 60–100 min |
| 5t | [Debugging a small program](5t_debugging/README.md) | the debugger, now with loops and functions | 60–100 min |
| 5u | [Milestone: the slot machine](5u_slots/README.md) | a whole game | 60–100 min |
| 5v | [Milestone: a window with two buttons](5v_yesno_gui/README.md) (optional) | a program with a window | 30–50 min |
| 5w | [Milestone: a calculator with a window](5w_calculator/README.md) (optional) | buttons that remember something | 60–100 min |
| 5x | [The assessment](5x_assessment/README.md) | programs to write and to repair, and questions, in two versions | 90–150 min |

## How a lesson works

Each folder has the same files, and you use them in this order:

1. **`README.md`** explains the idea. Read it here, on the website, or in VS Code.
2. **`demo.py`** is a finished program. Run it, change it, break it.
3. **`quiz.txt`**, the first questions: *what does this print?* You write down your guess before you run anything.
4. **`guided.py`** is partly done. You fill in the gaps, and it tells you what's right: `py guided.py`. It isn't graded.
5. **`exercise.py`** is yours alone. The grader runs it, often with other values than the ones on the page.
6. The rest of **`quiz.txt`**.

Check from the main course folder: `py check.py 5a`. The hints work for the quizzes: `py check.py 5a --hint`.

A few things that help:
* **Type the examples yourself.** Copying is faster, but your fingers learn, too. The typos are part of it.
* **Run it after every line or two.** Then you know which line the mistake is in.
* **Guess first.** Say what will happen, and then press Enter. Being surprised is how you learn the most.
* An error message is information. Read the last line first (4g).

**Mentor checkpoint, after 5x:** show one program that you're proud of, and explain it line by line. Then tell your mentor which lesson was the hardest. That decides what you'll repeat.

**Next course:** [course6: Git](../course6-git/README.md), if you haven't done it yet. Now you have files that are worth a history.

## Connects to

* **[trackF (PowerShell)](../trackF-powershell/README.md):** variables, `if` and loops are the same ideas with other signs. If you did F1 to F8, you'll recognize them here.
* **[course2](../course2-networks/README.md):** a firewall's "the first match wins" (2h) is how `if` and `elif` work (5h).
* **[course3](../course3-securityFoundations/README.md):** 5g checks how long a password is, and 5h and 5j look at failed logins, as in 3j.
* **[trackE (cryptography)](../trackE-crypto/README.md):** E1's clock is the `%` of 5d.
* **[course8](../course8-linux/README.md):** a shell script (8h) has variables, too, and they're always texts.
* **[trackG (SQL)](../trackG-sql/README.md):** a `CAST` (G7) is the `int(...)` of 5f, and counting in a loop (5j) is a `COUNT` with a `WHERE` (G3).
* **[trackA](../trackA-architecture/README.md) and [trackB](../trackB-C/README.md)** show what the computer does underneath: a loop in assembly (A2i), and a list without any help in C (B1b).
* **course9** uses all of it for logs, spreadsheets and reports.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
