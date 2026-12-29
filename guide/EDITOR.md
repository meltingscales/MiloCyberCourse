# Your editor (VS Code)

[README](../README.md) › [Start here](START-HERE.md) › **Your editor**

A [code editor](../courses/course0-computerFoundations/GLOSSARY.md#code-editor) is where you'll spend most of this course:
reading lessons, editing files, running programs and running the grader. This course uses **VS Code**.
([Zed](https://zed.dev/) works too; there's a short note for it at the end.)

**Time:** about 20 minutes. Try each step as you read it. This page is the quick reference. [course4](../courses/course4-devEnvironment/README.md) teaches the same things step by step.

## 1. Open the whole course folder, not single files

**File → Open Folder…** and pick your `MiloCyberCourse` folder.
On the left you'll see the **file explorer**: every folder and file in the course. Click a file to open it in a tab.
Opening the folder (not just one file) is what lets VS Code, the terminal and the grader all find the course files. (Why: [4b](../courses/course4-devEnvironment/4b_vs_code/README.md).)

**Tip:** lesson pages are `.md` files. To read one nicely formatted, open it and press **Ctrl+Shift+V** (preview).

## 2. The Command Palette: the one shortcut to remember

**Ctrl+Shift+P** opens a search box for *every* command VS Code has.
Can't remember a shortcut or a menu? Open the palette and type what you want: "terminal", "run python", "format", "zoom".

## 3. Finding things: by name, or by the text inside

The course has hundreds of files. Don't click through folders; search. These three are worth learning by heart:

| You want to find | Press | Then |
|---|---|---|
| **a file, by its name** | **Ctrl+P** | type part of the name and press Enter. Part of the folder works too: `0b answers` finds the `answers.txt` of lesson 0b |
| **text inside any file** | **Ctrl+Shift+F** | type the text. Every match in the whole course is listed on the left; click one to jump to it |
| **text in the file you're looking at** | **Ctrl+F** | type the text; Enter goes to the next match, Esc closes the box |

**Try it:** press **Ctrl+P**, type `glossary`, press Enter. Then press **Ctrl+Shift+F** and search for `least privilege` to see every lesson that mentions it.

**Search in one folder only:** right-click a folder in the file explorer → **Find in Folder…**. Search for `FILLMEIN` in the folder of a lesson,
and you see exactly which answers you still have to fill in.

**Careful:** the small arrow next to the search box opens *Replace*. In **Ctrl+Shift+F**, "Replace All" changes every file it found, not just the open one.

## 4. The terminal panel

**Ctrl+\`** (the backtick key, left of `1`) opens a [terminal](../courses/course0-computerFoundations/GLOSSARY.md#terminal) at the bottom of the window.
Menu way: **View → Terminal**. It starts in the course folder, so this is where you run the grader and your programs.
You can open several terminals at once with the **+** button.

## 5. Running Python

1. Install the **Python** extension: click the Extensions icon on the left (four squares), search "Python", and install the one by Microsoft.
   VS Code usually suggests it by itself when you open the course folder.
2. Tell VS Code which Python to use: Command Palette → **Python: Select Interpreter** → pick the one that says **3.12** or newer.
3. Open any `.py` file and click the **▶ Run Python File** button in the top-right corner.
   It runs in the terminal panel, so if the program asks you to type something, type it there. (It can't find its file? See [4d](../courses/course4-devEnvironment/4d_run_a_program/README.md).)
4. Select a line or a few lines and press **Shift+Enter** to run just those, in a
   [REPL](../courses/course0-computerFoundations/GLOSSARY.md#repl).
5. **F5** runs the file under the [debugger](../courses/course0-computerFoundations/GLOSSARY.md#debugger) instead,
   so you can watch it one line at a time. [Lesson 4h](../courses/course4-devEnvironment/4h_debugger/README.md) teaches this properly; it's worth it.

## 6. Running the grader from VS Code

Either type it in the terminal panel (see [Checking your work](CHECKING-YOUR-WORK.md)):

```powershell
py check.py p4a
```

Or use the **Testing** panel (the beaker icon on the left): Command Palette → **Python: Configure Tests** → **pytest** → **. (root folder)**.
Every grader check then gets its own ▶ button.

## 7. Small tricks that save a lot of time

You don't need these today. Come back and pick up one at a time.

| Trick | How |
|---|---|
| **Save** the file | **Ctrl+S**. A dot instead of the × on a file's tab means it isn't saved yet, and the grader only sees saved files |
| Save automatically | **File → Auto Save** (click once to turn it on) |
| **Undo** and redo | **Ctrl+Z** and **Ctrl+Y** |
| Get back an older version of a file | Click the file, then open **Timeline** at the bottom of the file explorer. It lists earlier saves; click one to compare |
| **Go to a line number** | **Ctrl+G**, type the number, Enter. Useful when an error message says "line 12" |
| See two files side by side | Drag a file's tab to the right edge of the window, for example the lesson on one side and `answers.txt` on the other |
| Preview a lesson next to its text | Open the `.md` file, press **Ctrl+K**, let go, then press **V** |
| Turn lines into comments, and back | Select them and press **Ctrl+/** (the program skips [comments](../courses/course0-computerFoundations/GLOSSARY.md#comment)) |
| Move a line up or down | **Alt+↑** or **Alt+↓** |
| Change the same word in several places | Select the word and press **Ctrl+D** once for each next match, then type. Esc stops |
| Repeat an earlier terminal command | Click in the terminal and press **↑** |
| Make everything bigger or smaller | **Ctrl+=** and **Ctrl+-** |

## Using Zed instead

Zed understands Python out of the box. Open the folder the same way, open the terminal with **Ctrl+\`**,
and run your files and the grader from there (`py courses\course904-pythonExcel\4a_apples\stats.py`, `py check.py p4a`).

## Want more?

* VS Code tour, including the Command Palette: <https://code.visualstudio.com/docs/getstarted/userinterface>
* VS Code keyboard shortcuts: <https://code.visualstudio.com/docs/getstarted/keybindings>
* VS Code terminal: <https://code.visualstudio.com/docs/terminal/basics>
* Python in VS Code, step by step: <https://code.visualstudio.com/docs/python/python-tutorial>
* Testing (pytest) in VS Code: <https://code.visualstudio.com/docs/python/testing>
* Debugging Python in VS Code: <https://code.visualstudio.com/docs/python/debugging>
* Official VS Code YouTube channel, with short "tips" videos: <https://www.youtube.com/@code>
* Zed docs: <https://zed.dev/docs/> · Zed + Python: <https://zed.dev/docs/languages/python>

---

← [Setup](SETUP.md) · Next: **[Checking your work →](CHECKING-YOUR-WORK.md)**
