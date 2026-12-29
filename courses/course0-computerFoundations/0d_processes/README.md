# 0d: Processes: programs that are running

[README](../../../README.md) › [Courses](../../README.md) › [course0](../README.md) › **0d: processes**

**Time:** 20–30 min · **Before you start:** [0a: operating systems](../0a_operating_system/README.md)

**Ready?** Can you say what a program is, and what a file is? If not, reread [0a](../0a_operating_system/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 0c: you downloaded <code>setup.exe</code>. Is the program installed yet?
   <details><summary>Answer</summary>No. Downloading only copied the installer onto your computer. Running it is what installs (and that's the risky moment).</details>
2. From 0b: why is it dangerous that Windows hides extensions?
   <details><summary>Answer</summary><code>invoice.pdf.exe</code> shows up as <code>invoice.pdf</code>, so a program can pass for a document.</details>

## Why it matters
"My computer is slow" and "is there something strange running?" have the same first step: look at the list of processes. It's also where malware has to show itself.

## You will be able to
- explain the difference between a program and a process
- read a list of running processes and find the one using the most memory
- spot a fake process name, a common trick of malware

## New words
- **[process](../GLOSSARY.md#process)**: a program that is running right now.
- **[PID](../GLOSSARY.md#pid)** (process ID): the number the operating system gives each process so it can tell them apart.

## The idea

**1. Program vs process.** `notepad.exe` sitting on the disk is a *program*. When you start it, the operating system loads it
into memory and runs it: that running copy is a **process**. Start Notepad twice and you have one program but **two processes**,
each with its own window, its own memory and its own **PID**. Close one window and only that process ends.

```mermaid
flowchart LR
    F["notepad.exe<br>one program, a file on the disk"] -->|"start it"| A["process, PID 2204<br>window: shopping.txt"]
    F -->|"start it again"| B["process, PID 5316<br>window: ideas.txt"]
```

In words: one program file on the disk was started twice, so two processes are running. Each has its own number and its own window.
(The numbers are made up; the operating system picks new ones every time.)

**2. Lots runs that you never started.** Windows runs dozens of background processes: `svchost.exe` (several copies) runs
Windows services, `explorer.exe` draws the desktop and taskbar, `System` is the core of Windows. Browsers like Chrome
split themselves into many processes, one per tab or so, so a crashing tab doesn't take the whole browser down.

**3. Task Manager shows them all.** Press **Ctrl+Shift+Esc** to open Task Manager. The **Processes** tab groups them by app;
the **Details** tab lists every process with its name and PID. You can **End task**, which stops that running copy right away
(anything unsaved in it is lost). It doesn't uninstall or delete anything.

**4. Why security people care.** Malware has to run to do harm, so it shows up as a process. It often hides behind a name that
looks like a real Windows process: `svch0st.exe` (zero instead of o), `explorar.exe`, `scvhost.exe`. Checking the
process list letter by letter is one of the first things an investigator does.

## Example

The Windows command `tasklist` prints the process list as text. Part of it might look like this:

```
Image Name                     PID Session Name        Session#    Mem Usage
========================= ======== ================ =========== ============
explorer.exe                  4120 Console                    1     98,304 K
notepad.exe                   7344 Console                    1     14,020 K
```

Read it as: a process of the program `explorer.exe`, with PID 4120, is using about 98 MB of memory (`K` means kilobytes:
98,304 K is roughly 98 MB).

## More examples

Optional: skip these if the example was clear. All lists here are made up.

**1. Close one window, lose one process.** Paint is open twice. Somebody closes one of the two windows:

```text
before                      after
mspaint.exe     5528        mspaint.exe     8412
mspaint.exe     8412
```

Only the process with PID 5528 is gone. The other window, and the program file on the disk, didn't notice anything. Open Paint again and it gets a *new* number.

**2. The biggest process isn't always the biggest program.**

```text
Teams.exe                     2932 Console                    1    240,110 K
msedge.exe                    7016 Console                    1    150,220 K
msedge.exe                    7188 Console                    1     98,400 K
msedge.exe                    7204 Console                    1     61,380 K
```

Read the last column as whole numbers: 98,400 is less than 240,110, also when the 9 looks bigger than the 2. The biggest *process* is Teams.
But Edge has three processes: 150,220 + 98,400 + 61,380 = 310,000 K together. So if this PC is slow, closing Edge frees more than closing Teams.

**3. Now you.** You help a colleague, and see these names. Which one do you look at again, and what do you write down?

```text
WINWORD.EXE                   4460
spoolsv.exe                   3104
explorer.exe                  4892
spoo1sv.exe                   9020
mspaint.exe                   6236
```

<details><summary>Answer</summary>

`spoo1sv.exe`: it has the digit 1 where the real `spoolsv.exe` (Windows' print service) has the letter l. `WINWORD.EXE` is Word. Capital letters mean nothing here.
Write down the exact name *and* the PID, 9020, and show it to whoever looks after the computers. Ending it only stops this copy, and the file is still on the disk.

</details>

## Your turn

1. Open Task Manager (**Ctrl+Shift+Esc**) and look around the **Processes** and **Details** tabs. (Not graded; just explore.)
2. Open [`tasklist.txt`](tasklist.txt) in this folder: a saved process list from a practice PC.
3. Open [`answers.txt`](answers.txt), answer every question using `tasklist.txt`, and save.
4. Check: `py check.py 0d`

## Common mistakes
| Mistake | Fix |
|---|---|
| comparing memory numbers as text (`98,304` vs `412,880`) | compare the whole number; the commas just group thousands |
| missing the fake name | compare each name letter by letter with the real Windows ones in the same list |

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A friend sees ten Chrome lines in Task Manager and thinks it's a virus. What do you say?

<details><summary>One good answer</summary>Chrome is one program, but it runs as many processes, about one per tab. So ten lines are normal. A name that's <em>almost</em> right, like <code>chr0me.exe</code>, would be a reason to look further.</details>

## Stop point
✅ Good place to stop, or carry on with [0e: users and administrators](../0e_users_and_admin/README.md).

## Optional challenge
Open PowerShell and run `tasklist`. How many `svchost.exe` processes does *your* PC have? (Not graded.)

---
← [0c: local and remote](../0c_local_and_remote/README.md) · Next: **[0e: users and administrators →](../0e_users_and_admin/README.md)**
