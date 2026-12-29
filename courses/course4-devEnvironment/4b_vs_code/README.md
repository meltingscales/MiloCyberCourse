# 4b: VS Code: open the folder, find your way

[README](../../../README.md) › [Courses](../../README.md) › [course4](../README.md) › **4b: VS Code: open the folder, find your way**

**Time:** 30–45 min · **Before you start:** [4a: source code](../4a_source_code/README.md)

**Ready?** Can you say which folder your terminal is in? If not, reread [1b](../../course1-terminal/1b_look_around/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 4a: who makes the colors in a program: the file, or the editor?
   <details><summary>Answer</summary>The editor. The file is plain text, without any colors.</details>
2. From 1b: what is the current folder, and how do you see it?
   <details><summary>Answer</summary>The folder that the terminal is in right now. <code>pwd</code> prints it, and the prompt shows it too.</details>
3. From 3g: how should a website store your password?
   <details><summary>Answer</summary>As a hash (with a salt), never the password itself. At login it hashes what you typed, and compares.</details>

## Why it matters
"The grader doesn't work" is very often "the wrong folder is open". It takes two seconds to see, once you know where to look. And at work you'll spend hours a day in a window like this one.

## You will be able to
- name the parts of the VS Code window, and say what each is for
- see at a glance whether the right folder is open, and repair it
- find any command without knowing its shortcut

## New words
- **[panel](../../course0-computerFoundations/GLOSSARY.md#panel)**: the area at the bottom of VS Code, with the terminal and a few more tabs.
- **[command palette](../../course0-computerFoundations/GLOSSARY.md#command-palette)**: a search box for every command that VS Code has.

## The idea

**1. Five parts, five jobs.**

![A sketch of the VS Code window with five numbered parts](window.svg)

In words:
1. The **activity bar**, on the far left: icons that switch what the side bar shows (files, search, extensions, ...).
2. The **side bar**. With the top icon it's the **explorer**: the folders and files of the open folder. Click a file to open it.
3. The **editor**, in the middle: your open files, one tab for each. At the top right is the **Run** button, a triangle (4d).
4. The **panel**, at the bottom: the terminal and some other tabs.
5. The **status bar**: small facts about the open file, like the line your cursor is on (`Ln 1, Col 1`) and the Python version (4e).

A file that you click once has its name in *italics* on the tab: that's only a preview, and the next file you click takes its place. Double-click it, or change something in it, and the tab stays.

**2. Open the folder, not the file.** VS Code works with *one open folder*. You choose it with **File → Open Folder...**, and three things depend on it: what the explorer shows, where the search looks, and **the folder in which the terminal starts**. In this course that's always `MiloCyberCourse`.

![Three explorers: DOCUMENTS is too high, MILOCYBERCOURSE is right, GUIDE is too low](which-folder.svg)

In words: the name at the top of the explorer, in capitals, is the open folder. `MILOCYBERCOURSE` is right, and `check.py` is in the list below it. With a folder above it (here `DOCUMENTS`) or inside it (here `GUIDE`), the terminal starts in the wrong place, and `py check.py` can't find its file. That's the *current folder* from 1b and 1e again.

If you open a single file (with a double-click in Windows, or **File → Open File...**), there's *no* folder at all. The explorer then says "You have not yet opened a folder", and the terminal usually starts in your home folder.

When VS Code asks whether you **trust the authors** of a folder, it's a real question: programs in that folder may then run. Say yes for this course. Say no for a folder that a stranger sent you.

**3. The panel has several tabs, and people mix them up.**

| Tab | What you find there | Open it |
|---|---|---|
| **Terminal** | your commands, and *what your programs print* | **Ctrl+\`** |
| **Problems** | mistakes that the editor sees in your text, *before* you run it | **Ctrl+Shift+M** |
| **Output** | messages from VS Code itself and its extensions. Not from your program! | **Ctrl+Shift+U** |

The tab **Debug Console** belongs to 4h.

**4. The command palette knows everything.** **Ctrl+Shift+P** opens a search box at the top. Type a part of what you want, in English: `zoom`, `terminal`, `save all`. The list shows the commands that fit, and their shortcut on the right, if they have one. So you don't have to learn shortcuts. This is the one to remember.

## More examples

Four small cases with the window. Skip them if you feel at home in it already.

**1. Which tab do I look at?**

| What you want to know | Tab | Why |
|---|---|---|
| "Did my program say something?" | Terminal | programs print there |
| "There's a red wavy line in my text. What's wrong with it?" | Problems | the editor explains it there, and you don't have to run anything |
| "The Python extension doesn't start. Is there a message?" | Output | extensions write there |

**2. A command without a shortcut in your head.** The lines of a long text run out of the window on the right. You don't know what the cure is called, but you'd guess "wrap".
**Ctrl+Shift+P**, then type `word wrap`. The list shows **View: Toggle Word Wrap**, with **Alt+Z** next to it. *Toggle* means "on if it's off, off if it's on". So the same command also undoes it.

**3. The right name, and still the wrong folder.** Mia changed her answers, and GitHub Desktop sees no change. Her explorer says `MILOCYBERCOURSE`, but her prompt says

```
PS C:\Users\mia\Downloads\old\MiloCyberCourse>
```

She has two copies, and opened an old one in `Downloads`. The top of the explorer only shows the *name* of the folder. The prompt shows the whole path. When something is strange although the name is right, read the path.

**4. Now you.** The explorer says `MILOCYBERCOURSE`, the right one. The grader worked a minute ago. Then Theo typed `cd guide` to look at something, and now `check.py` can't be found. Does he have to open a folder again?

<details><summary>Answer</summary>

No. The *open folder* is still right. `cd` only moved the *terminal*. `cd ..` brings it back, and so does a new terminal, because it starts in the open folder. The open folder decides where a terminal starts, not where it goes after that.

</details>

## Try it

**Where:** VS Code, with the course folder open.

1. Look at the top of the explorer. Does it say `MILOCYBERCOURSE`? If not: **File → Open Folder...**, and pick it.
2. Press **Ctrl+Shift+P**, type `zoom in`, press Enter. Do the same with `reset zoom`.
3. Open [`windows.txt`](windows.txt), then press **Ctrl+G**, type `12` and press Enter. Your cursor jumps to line 12, and the status bar says `Ln 12`.
4. Open all three tabs of the panel. **Output** is probably empty or full of messages that you don't need. That's normal.
5. Make a mistake on purpose: open `demo.py` of [4a](../4a_source_code/README.md), remove the last `)` of the last line, and look at the **Problems** tab. (This needs the Python extension. The setup suggested it, and 4e explains it.) Put the `)` back with **Ctrl+Z**.

## Your turn

1. Read [`windows.txt`](windows.txt): four colleagues for whom the grader doesn't start.
2. Open [`stock-list.txt`](stock-list.txt): a long list for one of the questions.
3. Answer the questions in [`answers.txt`](answers.txt), save, and check: `py check.py 4b`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `can't open file '...\\check.py'` | the terminal isn't in the main course folder | look at the top of the explorer. **File → Open Folder...** → `MiloCyberCourse`, then a new terminal |
| "You have not yet opened a folder" | you opened a single file | the same |
| my program printed nothing in **Output** | that tab isn't for programs | look in **Terminal** |
| the whole explorer is gone | the side bar is hidden | **Ctrl+B** shows and hides it, or click the top icon on the left |

If you've been at this for more than 90 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Somebody double-clicks `check.py` in Windows. It opens in VS Code. Why does `py check.py` not work in the terminal there?

<details><summary>One good answer</summary>They opened a file and not the folder. The terminal doesn't know the course folder, so it starts somewhere else, and there's no <code>check.py</code> there.</details>

## Stop point
✅ Good place to stop, or carry on with [4c: make, save and find files](../4c_files_in_the_editor/README.md).

## Optional challenge
Drag the tab of a lesson page to the right edge of the window, so that you see the lesson and `answers.txt` next to each other. The [editor page](../../../guide/EDITOR.md) has more of these tricks. (Not graded.)

---
← [4a: source code](../4a_source_code/README.md) · Next: **[4c: make, save and find files →](../4c_files_in_the_editor/README.md)**
