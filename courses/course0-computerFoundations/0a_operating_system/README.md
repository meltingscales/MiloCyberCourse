# 0a: What an operating system does

[README](../../../README.md) › [Courses](../../README.md) › [course0](../README.md) › **0a: operating systems**

**Time:** 20–30 min · **Before you start:** [Setup](../../../guide/SETUP.md) and [Your editor](../../../guide/EDITOR.md), so you can open and save `answers.txt`

## You will be able to
- say what an operating system is, and name a few
- explain the difference between a **program** and a **file**
- explain why programs have to ask the operating system before they touch anything

## New words
- **[operating system](../GLOSSARY.md#operating-system)** (OS): the main program that runs the computer and shares it between all the other programs.
- **[program](../GLOSSARY.md#program)**: a file the computer can *run*. Also called an application or app.
- **[file](../GLOSSARY.md#file)**: a named chunk of saved data: a document, a photo, a song.

## The idea

**1. The operating system runs everything else.** When you switch on a computer, the first big program that starts is the
operating system: Windows on most PCs, macOS on Macs, Android or iOS on phones, Linux on most servers. Everything else
(Word, Chrome, Spotify, games) is a program that runs *on top of* the operating system.

Think of an office building. The operating system is building management: it decides who gets which room (memory),
when the lifts run (the processor's time), who holds which keys (permissions), and it runs the mail room (the network).
Programs are the companies renting offices. Files are the documents in their filing cabinets.

**2. Programs do things; files hold things.** A program is a list of instructions the computer can carry out. A file is
just saved data. `notepad.exe` is a program; `shopping-list.txt` is a file. A document never runs by itself: when you
double-click `report.docx`, Windows looks at the file's ending (`.docx`), finds the program that handles it (Word), starts
Word, and *Word* opens the file.

**3. Programs have to ask.** A program can't write to the disk, use the camera or send data over the network directly.
It asks the operating system, and the operating system can say **no**. That's the foundation of computer security:
the OS checks who you are and what each program is allowed to do, and refuses the rest.

```mermaid
flowchart LR
    P["Program<br>(Word)"] -->|"1. asks"| OS{"Operating system:<br>allowed?"}
    OS -->|"2. yes: does it"| H["Disk, camera,<br>network"]
    OS -->|"2. no: access denied"| P
```

In words: the program asks the operating system. If it's allowed, the operating system does the work on the disk, camera or network.
If not, the program gets an "access denied" error. There is no arrow straight from the program to the disk.

## Example

You click **Save** in Word. Here is what really happens:
1. Word asks Windows: "please write these bytes to `C:\Users\milo\Documents\letter.docx`".
2. Windows checks: is this user allowed to write in that folder? Yes, it's their own Documents folder.
3. Windows writes the data onto the disk and tells Word it worked. Word shows "Saved".

If Word had tried to save into `C:\Windows\`, step 2 would fail and Word would show an "access denied" error.

## Your turn

Open [`answers.txt`](answers.txt) in VS Code. Each question is written above its answer line.
Replace every `FILLMEIN` with your answer and save. For multiple choice, write just the letter (for example `q1: b`).

Check your answers in the VS Code terminal:

```powershell
py check.py 0a
```

**PASS** means all correct. Otherwise the last column of the results table says which questions to look at again, with a hint.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `TODO` and `FILLMEIN left` | at least one answer still says `FILLMEIN` | answer every question, then save (Ctrl+S) |
| `q3: not right yet` | that answer doesn't match | re-read "The idea" above; the hint says which part |
| your change doesn't seem to count | the file isn't saved | VS Code shows a dot on the tab of an unsaved file; press Ctrl+S |

## Stop point
✅ Good place to stop for today, or carry on with [0b: files, folders and extensions](../0b_files_and_extensions/README.md).

## Optional challenge
Open **Settings → System → About** on your PC. Which edition and version of Windows do you have? (Not graded.)

---
← [course0](../README.md) · Next: **[0b: files, folders and extensions →](../0b_files_and_extensions/README.md)**
