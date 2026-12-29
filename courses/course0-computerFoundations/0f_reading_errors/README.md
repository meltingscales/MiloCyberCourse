# 0f: Reading error messages without panicking

[README](../../../README.md) › [Courses](../../README.md) › [course0](../README.md) › **0f: reading errors**

**Time:** 25–40 min · **Before you start:** [0a](../0a_operating_system/README.md)–[0e](../0e_users_and_admin/README.md), and [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md)

**Ready?** Can you say who may change the whole computer, and who may not? If not, reread [0e](../0e_users_and_admin/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 0e: why do everyday work in a standard account rather than an administrator one?
   <details><summary>Answer</summary>Least privilege: anything that runs while you're logged in gets your rights, so malware can do less damage.</details>
2. From 0c: is a file on a website local or remote?
   <details><summary>Answer</summary>Remote, until you download it. Then the copy is local.</details>

## Why it matters
You'll see hundreds of error messages in this course, and so does everybody who works with computers. Knowing where to look turns "it's broken" into "line 7, a typo".

## You will be able to
- find the important part of an error message (where, and what)
- sort an error into one of four kinds: **setup**, **folder**, **typo**, **permission**
- stay calm: an error is the computer telling you exactly what it needs

## New words
- **[error message](../GLOSSARY.md#error-message)**: what a program prints when something goes wrong. It's information, not a disaster.
- **[syntax error](../GLOSSARY.md#syntax-error)**: the code isn't written correctly, so it can't run at all (a typo, in effect).

## The idea

**1. Errors are normal.** Professional programmers see dozens of error messages a day. An error doesn't mean you broke
anything, and it doesn't mean you're bad at this. It means the computer stopped and told you why.

**2. Read from the bottom up.** Long errors (Python calls them a **traceback**) look scary, but:
- the **last line** says *what* went wrong, starting with the error's name (`TypeError`, `FileNotFoundError`, ...);
- the line(s) just above say *where*: the **file** and the **line number**, and often show the line itself.

```
Traceback (most recent call last):
  File "C:\Users\milo\hello.py", line 3, in <module>      <- where: file hello.py, line 3
    print(nam)                                              <- the line itself
NameError: name 'nam' is not defined                        <- what: a misspelled name
```

**3. Four kinds of problem.** Most beginner errors are one of these. Knowing the kind tells you where to look
(this is the start of [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md)):

| Kind | Typical message | Where to look |
|---|---|---|
| **setup** | `is not recognized as the name of a cmdlet`, `command not found`, `No module named ...` | a tool isn't installed, or the terminal needs reopening |
| **folder** | `No such file or directory`, `can't open file`, `cannot find path` | you're in a different folder than the file, or the name is wrong |
| **typo** | `SyntaxError`, `IndentationError`, `NameError` | the line it names, and the line just before it |
| **permission** | `Permission denied`, `Access is denied`, `UnauthorizedAccess` | you're not allowed to touch that file or folder (see 0e) |

As a picture:

```mermaid
flowchart TD
    L["Read the LAST line"] --> Q{"What is it<br>telling you?"}
    Q -->|"a tool or module<br>isn't there"| S["setup"]
    Q -->|"a file or folder<br>isn't there"| F["folder"]
    Q -->|"it can't understand<br>what's written"| T["typo"]
    Q -->|"you're not allowed"| P["permission"]
```

In words: start at the last line and ask what it's telling you. A missing tool is a setup problem, a missing file is a folder problem,
code it can't understand is a typo, and "not allowed" is a permission problem.

## More examples

A few more messages to read, if you like. You don't need to understand the code in them, only to find *where* and *what*.

**1. Two places in one message.** Which one is it?

```text
Traceback (most recent call last):
  File "C:\Users\sam\welcome.py", line 8, in <module>
    show("Kim")
  File "C:\Users\sam\welcome.py", line 4, in show
    prnt(text)
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

Read from the bottom. **What:** the name `prnt` doesn't exist, and Python even guesses the right one. **Where:** the `File` line *closest to the bottom*, so line 4. Line 8 is only how the program got there. **Kind:** typo.

**2. The line before.** Sometimes the message names two lines:

```text
  File "C:\Users\sam\stock.py", line 4
    print("Order more")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 3
```

Python noticed it at line 4, and it tells you that this has to do with line 3. So look at both. Again a typo: line 4 should start with some spaces.

**3. It isn't only Python.** The terminal says:

```text
Cannot find path 'C:\Users\sam\Documnets' because it does not exist.
```

You mistyped "Documents", so is it a typo? In our table it's a **folder** problem: the computer understood the command, and couldn't find the place. The kind says where to look: at the name and place of the folder.

**4. Now you.** You copy a file into `C:\Program Files\Tools`, and see this. Which kind is it? And would starting everything as administrator be a good repair?

```text
Access to the path 'C:\Program Files\Tools\list.txt' is denied.
```

<details><summary>Answer</summary>

**Permission.** That folder belongs to everybody on the PC (0e). First ask whether the file has to be there at all: in your own Documents folder it works without extra rights. Becoming administrator "so that it stops complaining" gives away far more than this one file needs.

</details>

## Your turn

1. Open [`errors.txt`](errors.txt) in this folder: six real-looking error messages.
2. Open [`answers.txt`](answers.txt), answer every question, and save. Use the table above for the "kind" questions.
3. Check: `py check.py 0f`

## Common mistakes
| Mistake | Fix |
|---|---|
| reading only the first line of a traceback | start at the last line, then look just above it |
| "No module named ..." counted as a typo | it means something isn't installed: that's **setup** |

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Somebody sends you a photo of a long error message. Which part do you read first, and what do you look for?

<details><summary>One good answer</summary>The last line: it says what went wrong. Then the lines just above it, for the file and the line number. And then: setup, folder, typo or permission?</details>

## Stop point
🎉 That was the last new topic of course0. Take a break, ideally a day, and then do [0g: the assessment](../0g_assessment/README.md).

## Optional challenge
Next time any program shows you an error, try to say which of the four kinds it is before you do anything else. (Not graded.)

---
← [0e: users and administrators](../0e_users_and_admin/README.md) · Next: **[0g: the assessment →](../0g_assessment/README.md)**
