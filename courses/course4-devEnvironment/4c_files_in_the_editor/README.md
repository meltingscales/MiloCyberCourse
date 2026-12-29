# 4c: Make, save and find files

[README](../../../README.md) › [Courses](../../README.md) › [course4](../README.md) › **4c: make, save and find files**

**Time:** 35–50 min · **Before you start:** [4b: VS Code](../4b_vs_code/README.md)

**Ready?** Can you open the main course folder in VS Code, and see that it's the right one? If not, reread [4b](../4b_vs_code/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 4b: you opened a single file in VS Code, and not the folder. What goes wrong in the terminal?
   <details><summary>Answer</summary>It starts in another folder, so commands like <code>py check.py</code> don't find their files.</details>
2. From 0b: what does Windows look at to decide what kind of file it is?
   <details><summary>Answer</summary>The extension: what comes after the <i>last</i> dot of the name.</details>
3. From 3j: which four questions does a good line in a log answer?
   <details><summary>Answer</summary>Who, what, when, and from where.</details>

## Why it matters
Somebody asks: "which of our settings files still contain the old server address?" With a folder of 400 files, that's an afternoon of clicking, or one search of five seconds. Attackers search the same way, for the word `password`.

## You will be able to
- make a file with the right name in the right folder, and know that it's saved
- find a file by its name, or by a word inside it
- get an earlier version of a file back

## New words
You know them all: [file extension](../../course0-computerFoundations/GLOSSARY.md#file-extension), [folder](../../course0-computerFoundations/GLOSSARY.md#folder), [path](../../course0-computerFoundations/GLOSSARY.md#path). They come back here in the editor.

## The idea

**1. The screen isn't the disk.** What you type is first only on your screen. **Ctrl+S** writes it to the disk. Every other program reads the disk: Python, the grader and Git.

![Before saving, the tab has a dot and the disk has the old text; after Ctrl+S, the tab has an x and both are the same](saved-or-not.svg)

In words: a **dot** on the tab, where the `x` to close it should be, means that something isn't saved yet. After **Ctrl+S** the dot is gone, and the screen and the disk say the same. "I changed it, and nothing is different!" is nearly always a dot.
(**File → Auto Save** saves by itself. Many people like it. If you do, turn it on once.)

**2. Make a file: right folder, whole name.** Right-click the folder in the explorer → **New File...**, type the name, press Enter. The file lands in the folder that you clicked, so look twice.

You type the *whole* name with its extension: `plan.py`, `list.txt`. The extension decides how the editor treats it (0b): `.py` gets the colors and the Run button. `plan.txt` stays black, and so does `plan.py.txt`, because the last ending counts. A wrong name isn't a disaster: right-click → **Rename...**.

**3. Three ways to find something.**

| You know | Press | Then |
|---|---|---|
| the **name**, or a part of it | **Ctrl+P** | type it. The folder is shown behind the name. Enter opens it |
| a **word inside**, in some file | **Ctrl+Shift+F** | type it. You get every line, in every file of the open folder. Click one to go there |
| a word in **this** file | **Ctrl+F** | type it. Enter goes to the next one |

Above the results stands how many there are, such as "7 results in 3 files". Capitals don't matter, unless you turn that on.

To search *one* folder only, right-click it in the explorer → **Find in Folder...**. Without that, **Ctrl+Shift+F** looks through the whole course, and finds this page too.

Search for something that has to be there, and for as much of it as you're sure about. `Paid` finds every invoice. `Paid: yes` finds the ones that you mean.

(Careful with the little arrow next to the search box: it opens *Replace*, and that changes files.)

**4. Going back.** **Ctrl+Z** undoes your last steps, one by one, while the file is open. For older versions there's the **Timeline**, a line at the very bottom of the explorer: click the file, open **Timeline**, and you see the times at which it was saved. Click one, and VS Code shows the difference between then and now. (It only knows what you saved in VS Code on this PC. It isn't a backup, 3i. GitHub Desktop's history is better, and course6 explains that one.)

## More examples

More practice with searching and saving, if you'd like some. The files here are made up.

**1. A search finds parts of words.** A folder has four files, with one line each:

```
Printer port: 9100
Monthly report: send it on Friday
Airport taxi: ask the front desk
Support: 5510
```

| You search | Results | Why |
|---|---|---|
| `port` | 4 | it's also inside re**port**, Air**port** and Sup**port** |
| `port:` | 3 | the colon helps, but `report:` and `Support:` still fit |
| ` port:` (with a space in front) | 1 | only `Printer port:` has a space before it |

Add a bit of what stands around the word, until only the right lines are left.

**2. A search that finds nothing.** You search for `Wi-Fi password` and get "No results found". That doesn't prove that there's no such text. Perhaps it says `WiFi password`, or `password for the Wi-Fi`. Search for the shortest part that must be there: `fi`, or `password`.

**3. Before a folder leaves the house.** A colleague wants to send a folder with notes to another company. Right-click it → **Find in Folder...**, and search for `password`, then for `PIN`. It takes ten seconds, and it's a good habit. Look at each result: "Ask Lena for the password" is harmless, "password: ..." isn't.
(Afterwards you know that these *words* aren't in there. A password without a label next to it isn't found this way.)

**4. Now you.** Omar repairs a price in `prices.txt`. There's no dot on the tab, so it's saved. He opens the folder `shop` in Windows and double-clicks `prices.txt`: the old price. What could have happened? (Think of two places.)

<details><summary>Answer</summary>

There are two files called `prices.txt`, in two folders. He repaired one and looked at the other. **Ctrl+P** and `prices` shows both, each with its folder. If two files with the same name are open, VS Code also writes the folder on the tab.

</details>

## Try it

**Where:** the explorer, in this lesson's folder. The folder [`office`](office/readme.txt) has the handbook of a small company: 21 files in 10 folders.

1. Press **Ctrl+P** and type `heating`. You see `heating.txt` and its folder. Press Enter.
2. Right-click the folder `office` → **Find in Folder...**, and search for `coffee`. **You should see** 5 results in 5 files.
3. Click on one of them. The file opens, and the word is marked.
4. Open `office\events\open-day.txt`, add the word `test`, and look at the tab: a dot. Press **Ctrl+S**: gone. Now press **Ctrl+Z** and save again. Then open the **Timeline** and click the older entry.

(To start over: in GitHub Desktop, right-click the file and choose **Discard changes**.)

## Your turn

**Make.** In this lesson's folder there's an empty-looking folder `my_notes`. Make two files in it:

* `monday.txt` with exactly these three lines:
  ```
  Monday
  Call the printer company
  Back up the photos
  ```
* `hello.py` with this one line: `print("I made this file")`

**Find.** Answer the questions in [`answers.txt`](answers.txt) with the three searches. Save everything (no dots left?), and check: `py check.py 4c`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the grader says that the file isn't there, but you see it | it's in another folder, or it's called `monday.txt.txt` | drag it into `my_notes`, or right-click → **Rename...** |
| the grader says that a file is empty | the text is on the screen, not on the disk | click its tab, **Ctrl+S** |
| 200 results in place of 5 | you searched the whole course | right-click `office` → **Find in Folder...** |
| `hello.py` has no colors | the name doesn't end in `.py` | rename it |
| **Ctrl+P** opens a file that you don't want | several files have that name | type a part of the folder too: `office heating` |

If you've been at this for more than 100 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Your answer is right on the screen, and the grader says "no answer yet". What do you check?

<details><summary>One good answer</summary>The tab. If it has a dot, the answer isn't on the disk, and the grader only reads the disk. Ctrl+S, and check again.</details>

## Stop point
✅ Good place to stop, or carry on with [4d: run a program](../4d_run_a_program/README.md).

## Optional challenge
Search the whole course for `least privilege`. In which courses does the idea come back? (Not graded.)

---
← [4b: VS Code, the open folder and the panels](../4b_vs_code/README.md) · Next: **[4d: run a program →](../4d_run_a_program/README.md)**
