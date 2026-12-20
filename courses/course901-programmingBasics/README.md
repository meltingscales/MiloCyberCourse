# course901-programmingBasics (Python)

[README](../../README.md) › [Courses](../README.md) › **course901-programmingBasics**

> **Parked while the course is being reorganised** (see the [course list](../README.md)). This was course1-programmingBasics. It still works and is still graded,
> but it is not on the new beginner path. Its items will move into the new Python course (course5-pythonFromZero) as milestones. Item IDs in the grader now start with `p` (e.g. `p1e`).

Install Python 3.12+ from <https://www.python.org/downloads/> (on Windows tick *"Add python.exe to PATH"*).
Then, from the repo root:

```bash
pip install -r requirements.txt
pytest grader/test_course901_programming_basics.py     # just this course
pytest -k p1e                                         # just one item
```

The loop is always the same: **read the file → write code → run it yourself → run the grader → commit → push.**

| Item | Folder | What you learn |
|---|---|---|
| 1a | `1a_repl/` | the Python REPL: try code one line at a time |
| 1b | `1b_datatypes/` | int, float, str, bool, None, list, tuple, dict |
| 1c | `1c_input/` | reading input from a user (stdin), printing (stdout) |
| 1d | `1d_debugger/` | **breakpoints, stepping, inspecting variables and the call stack.** Read its README. |
| 1e | `1e_addition/` | a complete little program with error handling |
| 1f | `1f_slots/` | a game: functions, randomness, loops |
| 1g | `1g_yesno_gui/` | your first GUI window (tkinter) |
| 1h | `1h_calculator/` | a GUI calculator: state + events |

Where to learn:
* The official tutorial: <https://docs.python.org/3/tutorial/>
* w3schools Python: <https://www.w3schools.com/python/>
* *Automate the Boring Stuff with Python* (No Starch Press, free online): <https://automatetheboringstuff.com/>
* MIT 6.100L, Intro to CS and Programming using Python (free): <https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/>
* More examples from the course author: <https://github.com/meltingscales/examples>

## Connects to

* [trackF](../trackF-powershell/README.md) teaches variables, `if`, loops and functions in PowerShell first: if you've done it, 1b–1f will feel familiar.
* 1e reads text from the user and turns it into numbers, like F4's `[int]` on CSV text.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
