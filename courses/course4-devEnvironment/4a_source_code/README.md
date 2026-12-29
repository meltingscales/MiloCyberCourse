# 4a: Source code: a program is a text file

[README](../../../README.md) › [Courses](../../README.md) › [course4](../README.md) › **4a: source code: a program is a text file**

**Time:** 25–40 min · **Before you start:** [course3](../../course3-securityFoundations/README.md)

**Ready?** Can you tell a program from a file that a program opens? If not, reread [0a](../../course0-computerFoundations/0a_operating_system/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3i: why is it risky to wait with an update that closes a security hole?
   <details><summary>Answer</summary>From the day the update is published, attackers know about the hole too, and look for computers that still have it.</details>
2. From 1e: in the command <code>py secret.py</code>, what is <code>py</code>, and what is <code>secret.py</code>?
   <details><summary>Answer</summary><code>py</code> is the program that runs: it starts Python. <code>secret.py</code> is its argument: the file that Python should run.</details>
3. From 0a: what's the difference between a program and a file like <code>report.docx</code>?
   <details><summary>Answer</summary>A program can be run: it does something. The document only holds data, and a program (Word) opens it.</details>

## Why it matters
Attackers send scripts, colleagues send scripts, and the grader of this course is a script too. All of them are text, so you can *read* one before you run it. That's a big step from "I'll click it and see".

## You will be able to
- say what source code is, and who reads it
- read a small program from top to bottom, and say what it prints
- change a text and a number in a program without breaking it

## New words
- **[source code](../../course0-computerFoundations/GLOSSARY.md#source-code)**: the text of a program, as a person wrote it.
- **[plain text](../../course0-computerFoundations/GLOSSARY.md#plain-text)**: a file with only letters, digits and signs in it: no fonts, no pictures.

## The idea

**1. A program can be a text file.** In 0a, a program was a file that the computer runs, like `notepad.exe`. The programs that people write start in another form: as **source code**, a **plain text** file. Python programs end in `.py`.

![demo.py is text that you can read; the start of notepad.exe is a row of numbers](text-or-numbers.svg)

In words: you can open `demo.py` in any text editor and read it. An `.exe` file is made of numbers for the processor. Notepad tries to show them as letters, and you see a mess. Python programs stay text: each time you run one, the program `py` reads the text and does what it says.

That is good for you: nothing is hidden. Before you run a script from somebody else, you can open it and look.

**2. Python reads from top to bottom, one line after the other.** Two kinds of lines are enough for this whole course:

| Line | What it does |
|---|---|
| `desk = 12` | gives the *name* `desk` the *value* 12. From now on, `desk` means 12 |
| `print("Your desk is", desk)` | shows something on the screen: the text, then the value of `desk` |

* A **text** stands between quotes: `"Sam"`. A **number** has none: `12`. A name has none either.
* When a later line says `desk = 30`, the name gets a new value. The lines *above* it have already been done, so nothing changes for them.
* A line that begins with `#` is a **[comment](../../course0-computerFoundations/GLOSSARY.md#comment)**. It's for people. Python skips it, even if there's code behind the `#`.

You don't have to write programs yet. course5 starts from zero with that. Here you read them, and change a word or a number.

**3. The editor adds the colors and the line numbers.** Open the same file in Notepad, and they're gone. They aren't in the file: a [code editor](../../course0-computerFoundations/GLOSSARY.md#code-editor) reads the text and colors each kind of thing in its own color (**[syntax highlighting](../../course0-computerFoundations/GLOSSARY.md#syntax-highlighting)**).

That's more than decoration. If you forget the quote at the end of a text, the color of texts goes on and on, over code that isn't a text at all. So when a color looks wrong, look at the end of the text just before it. And the line numbers are how people, and error messages, say *where*: "line 4".

**4. Don't write code in Word.** A `.docx` also holds fonts, margins and more, and Word changes your straight quotes `"` into curly ones, which Python doesn't accept. Source code needs an editor that saves plain text and nothing else, such as VS Code or Notepad.

## Demo

**Where:** this lesson's folder. **Goal:** read a program, say what it will print, and compare. Open [`demo.py`](demo.py) in VS Code:

```python
# This program greets a new colleague.
name = "Sam"
desk = 12
print("Welcome,", name)
print("Your desk is number", desk)
# print("Nobody sees this line, because it starts with a #.")
desk = 30
print("Oh, you moved! Now it's number", desk)
```

Read it once from top to bottom. How many lines will it print? Then run it in the terminal, from the main course folder:

```powershell
py courses\course4-devEnvironment\4a_source_code\demo.py
```

**You should see**

```
Welcome, Sam
Your desk is number 12
Oh, you moved! Now it's number 30
```

Three lines, because the line with the `#` is skipped. Now change `"Sam"` to your own name, save with **Ctrl+S**, and run it again. (To start over: in GitHub Desktop, right-click `demo.py` and choose **Discard changes**.)

## More examples

These are optional. If you could say what the demo prints before you ran it, go on to "Your turn".

**1. With quotes, or without.** Quotes mean "show this, exactly as it is". Without them, Python works it out first.

```python
print("7 + 2")
print(7 + 2)
```

```text
7 + 2
9
```

**2. A value is copied, not tied.** What happens to a name when the one it came from changes?

```python
monday = 5
tuesday = monday
monday = 9
print("Tuesday:", tuesday)
```

```text
Tuesday: 5
```

Line 2 was done while `monday` was 5. Python doesn't go back to it. Only a new line `tuesday = ...` could change `tuesday`.

**3. The comment is wrong.** Python skips comments, so nobody checks whether they're true.

```python
# Prints the extension of the front desk, 6100.
extension = 6700
print("Front desk:", extension)
```

```text
Front desk: 6700
```

Somebody changed the number and forgot the comment. In a script from a stranger, a comment can also be wrong *on purpose*: `# only counts your photos`. So read what the lines do, not what the comments promise.

**4. Now you.** What does this print, and how many lines is it?

```python
guest = "Priya"
print("guest:", guest)
guest = "Tom"
# print("guest:", guest)
```

<details><summary>Answer</summary>

One line: `guest: Priya`. The first `guest` stands in quotes, so it's shown as it is. The second one is the name, and its value is still `Priya` on that line. The last line is a comment, so nobody ever sees `Tom`.

</details>

## Your turn

[`card.py`](card.py) prints the sign for the door of an IT helpdesk. Change the two texts and the two numbers, so that it prints exactly this:

```
IT HELPDESK
Room: 2.14
Phone: 5501
Open from 9 to 17
```

1. Change only what's between the quotes, and the two numbers. The quotes stay.
2. Add a comment of your own on a new line, anywhere: `# Changed by` and your name. The sign doesn't change, because Python skips it.
3. Save, and run it: `py courses\course4-devEnvironment\4a_source_code\card.py`.

Then answer the questions in [`quiz.txt`](quiz.txt) without looking back, save, and check: `py check.py 4a`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `SyntaxError: unterminated string literal` | a text has no quote at its end | put the `"` back. The message names the line |
| `NameError: name 'Room' is not defined` | a text without quotes: Python thinks it's a name | put quotes around the text |
| the sign still shows the old text | the file isn't saved | **Ctrl+S**, then run it again |
| `can't open file ... No such file or directory` | the terminal is in another folder | check with `pwd`. You should be in `MiloCyberCourse` (1b) |

If you've been at this for more than 80 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A colleague sends you `cleanup.py` and says "just run it". What can you do first, that you couldn't do with `cleanup.exe`?

<details><summary>One good answer</summary>Open it and read it. It's plain text, so I can see what it does, or show it to somebody who can. The <code>.exe</code> only shows numbers.</details>

## Stop point
✅ Good place to stop, or carry on with [4b: VS Code](../4b_vs_code/README.md).

## Optional challenge
Open `card.py` in Notepad, and compare it with VS Code. What's the same, and what is missing? Close it without saving. (Not graded.)

---
← [course4](../README.md) · Next: **[4b: VS Code, the open folder and the panels →](../4b_vs_code/README.md)**
