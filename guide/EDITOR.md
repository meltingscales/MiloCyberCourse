# Your editor (VS Code)

[README](../README.md) › [Start here](START-HERE.md) › **Your editor**

A [code editor](../courses/course0-computerFoundations/GLOSSARY.md#code-editor) is where you'll spend most of this course:
reading lessons, editing files, running programs and running the grader. This course uses **VS Code**.
([Zed](https://zed.dev/) works too; there's a short note for it at the end.)

**Time:** about 20 minutes. Try each step as you read it. Course4 goes into all of this in more depth.

## 1. Open the whole course folder, not single files

**File → Open Folder…** and pick your `MiloCyberCourse` folder.
On the left you'll see the **file explorer**: every folder and file in the course. Click a file to open it in a tab.
Opening the folder (not just one file) is what lets VS Code, the terminal and the grader all find the course files.

**Tip:** lesson pages are `.md` files. To read one nicely formatted, open it and press **Ctrl+Shift+V** (preview).

## 2. The Command Palette: the one shortcut to remember

**Ctrl+Shift+P** opens a search box for *every* command VS Code has.
Can't remember a shortcut or a menu? Open the palette and type what you want: "terminal", "run python", "format", "zoom".

Its sibling, **Ctrl+P**, jumps to a file: type part of the file's name and press Enter.

## 3. The terminal panel

**Ctrl+\`** (the backtick key, left of `1`) opens a [terminal](../courses/course0-computerFoundations/GLOSSARY.md#terminal) at the bottom of the window.
Menu way: **View → Terminal**. It starts in the course folder, so this is where you run the grader and your programs.
You can open several terminals at once with the **+** button.

## 4. Running Python

1. Install the **Python** extension: click the Extensions icon on the left (four squares), search "Python", and install the one by Microsoft.
   VS Code usually suggests it by itself when you open the course folder.
2. Tell VS Code which Python to use: Command Palette → **Python: Select Interpreter** → pick the one that says **3.12**.
3. Open any `.py` file and click the **▶ Run Python File** button in the top-right corner.
   It runs in the terminal panel, so if the program asks you to type something, type it there.
4. Select a line or a few lines and press **Shift+Enter** to run just those, in a
   [REPL](../courses/course0-computerFoundations/GLOSSARY.md#repl).
5. **F5** runs the file under the [debugger](../courses/course0-computerFoundations/GLOSSARY.md#debugger) instead,
   so you can watch it one line at a time. A later lesson teaches this properly; it's worth it.

## 5. Running the grader from VS Code

Either type it in the terminal panel (see [Checking your work](CHECKING-YOUR-WORK.md)):

```powershell
py -m pytest -k p4a
```

Or use the **Testing** panel (the beaker icon on the left): Command Palette → **Python: Configure Tests** → **pytest** → **. (root folder)**.
Every grader check then gets its own ▶ button.

## Using Zed instead

Zed understands Python out of the box. Open the folder the same way, open the terminal with **Ctrl+\`**,
and run your files and the grader from there (`py courses\course904-pythonExcel\4a_apples\stats.py`, `py -m pytest -k p4a`).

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
