# 1c2: using a debugger (this one really matters)

`print()` debugging gets you surprisingly far, but a **debugger** lets you pause a program
on any line and *look around*: every local variable, the call stack (which function called which),
and step forward one line at a time. Professional developers do this daily, and so do security people
reversing malware and exploit developers watching memory.

## Setup: VS Code

1. Install VS Code: <https://code.visualstudio.com/>
2. Install the **Python** extension (VS Code will suggest it; this repo's `.vscode/extensions.json` recommends it).
3. Open the *whole repo folder* in VS Code (File → Open Folder).
4. Official guide: <https://code.visualstudio.com/docs/python/debugging>
5. Video walkthroughs (pick a recent one):
   <https://www.youtube.com/results?search_query=vscode+python+debugger+tutorial+breakpoints>

## The 5 things to learn

| Action | VS Code key | What it does |
|---|---|---|
| Breakpoint | click left of the line number (red dot) / F9 | pause when this line is about to run |
| Start debugging | F5 (pick "Python: Current File") | run the file under the debugger |
| Step over | F10 | run this line, stop at the next one |
| Step into | F11 | go *inside* the function being called on this line |
| Continue | F5 | run until the next breakpoint |

While paused, look at the **VARIABLES** panel (locals), the **CALL STACK** panel, and
try the **DEBUG CONSOLE**, where you can type any expression (like `total * 2`) and evaluate it live.

## Exercises

1. `mystery.py`: **don't edit it.** Put a breakpoint on the `seen.append(total)` line and
   step through `mystery(10)`. Fill in `debugger_answers.py` with what you observe.
   (Yes, you could do the math by hand. The point is to practice reading the VARIABLES panel.)
2. `buggy_average.py` has a bug. Run it, see the wrong answer, then use the debugger
   to watch `total` and `i` and find out why. Fix it (keep the function name).
   Remove the `FILLMEIN` comment once it's fixed.
3. Bonus: in `mystery.py` set a breakpoint inside `helper()` and look at the CALL STACK panel.
