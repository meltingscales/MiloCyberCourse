# 0e: Users and administrators

[README](../../../README.md) › [Courses](../../README.md) › [course0](../README.md) › **0e: users and admin**

**Time:** 15–25 min · **Before you start:** [0a: operating systems](../0a_operating_system/README.md), [0c: local and remote](../0c_local_and_remote/README.md)

**Ready?** Can you name one thing that a program has to ask the operating system for? If not, reread [0a](../0a_operating_system/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 0d: what's a PID?
   <details><summary>Answer</summary>The number the operating system gives each running process, so it can tell them apart.</details>
2. From 0b: what decides what Windows does when you double-click <code>report.docx.exe</code>?
   <details><summary>Answer</summary>The last extension, <code>.exe</code>: Windows runs it as a program.</details>

## Why it matters
One click on Yes can give a program the whole computer. This lesson is about the ten seconds before that click.

## You will be able to
- explain what an administrator account can do that a standard account can't
- decide whether a "Do you want to allow this app to make changes?" prompt makes sense
- explain the idea of **least privilege**, one of the most important ideas in security

## New words
- **[administrator](../GLOSSARY.md#administrator)** (admin): an account allowed to change the whole computer. On Linux it's called **root**.
- **[least privilege](../GLOSSARY.md#least-privilege)**: give every person and every program only the access it needs, and no more.

## The idea

**1. Every computer has user accounts.** Each account has its own files (`C:\Users\<name>`), settings and permissions.
The operating system checks *who* is asking before it lets a program touch anything (remember 0a, part 3).

**2. Standard vs administrator.** A **standard** account can use programs and change its own files and settings.
An **administrator** can change things that affect everyone: install programs for all users, change system settings,
read other users' files, turn security features off. Linux and macOS have the same idea: the all-powerful account is
**root**, and the command `sudo` ("superuser do") runs one command as root after asking for your password.

**3. The "make changes" prompt.** On Windows, even an admin works with standard rights most of the time. When a program wants
admin rights, Windows dims the screen and asks *"Do you want to allow this app to make changes to your device?"* (this is
**UAC**, User Account Control). Ask yourself: *did I just do something that should need this?* Installing a program: yes.
Opening a PDF, a photo or a spreadsheet: **no**. A prompt you didn't expect is a reason to click **No**.

```mermaid
flowchart TD
    U["Windows asks: allow this app<br>to make changes?"] --> Q1{"Did I just start something<br>that changes the whole PC?"}
    Q1 -->|"no, or not sure"| N["Click No"]
    Q1 -->|"yes, for example<br>an installer"| Q2{"Did it come from<br>the maker's website<br>or an app store?"}
    Q2 -->|"no, or not sure"| N
    Q2 -->|"yes"| Y["Click Yes"]
```

In words: click Yes only if you started something that changes the whole PC *and* you know where it came from (0c).
In every other case, click No. You can always start it again later.

**4. Least privilege.** If malware runs while you're logged in, it gets *your* rights. With a standard account it can mess up
your files; with admin rights it can take over the whole computer and hide itself. So security teams give people and
programs the least access that lets them do their job. You'll see this idea in almost every later course.

## Example

Two colleagues open the same infected email attachment. Sam uses a standard account: the malware encrypts Sam's own documents,
but can't install itself as a system service, so IT wipes Sam's profile and restores the files from backup. Alex uses an
admin account for everything: the malware installs itself system-wide, turns off antivirus, and spreads. Same mistake, very
different damage.

## More examples

Want more practice with that "Yes or No" moment? Read on. Otherwise, go straight to "Your turn".

**1. Only yours, or everybody's?** That one question sorts most cases:

| You want to... | Who notices it? | Admin rights? |
|---|---|---|
| rename a file in your own Pictures folder | only you | no |
| make the letters in your browser bigger | only you | no |
| remove a program that all users have | everybody on this PC | yes |
| make a new user account on the PC | everybody on this PC | yes |

**2. A prompt out of nowhere.** You're typing a mail. The screen goes dim: "Do you want to allow this app to make changes? *Updater*. Publisher: Unknown".
Maybe it's a real update. But you didn't start anything, so click **No**. You lose nothing: open the program yourself and start the update from its own menu. Then you know what's asking.

**3. "Just make him admin."** A temp comes for two weeks, to scan old letters. The scanner's program needs to be installed, and somebody suggests giving the temp an admin account.

| The job needs | The smallest thing that works |
|---|---|
| the scanner's program | an administrator installs it, once |
| a place for the scans | the temp may write to one folder |
| two weeks | the account is switched off after that |

The *installation* needed admin rights for five minutes. The temp never did. That's least privilege.

**4. Now you.** You want a free drawing program. You click an advertisement, download the installer and start it. Windows asks whether it may make changes. You *did* start it yourself. Yes or No?

<details><summary>Answer</summary>

No. The first question in the diagram is a yes: you started something that changes the whole PC. The second one isn't: the file came from an advertisement, not from the maker's website or an app store. Click No, delete the installer, and get it from the maker.

</details>

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 0e`

## Common mistakes
| Mistake | Fix |
|---|---|
| "admin is safer because it can fix things" | admin rights help *whatever is running*, including malware |
| clicking Yes on every UAC prompt | ask "should what I just did need this?" first |

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why shouldn't you be an administrator all day, if you trust yourself?

<details><summary>One good answer</summary>It isn't about you. Every program that you start gets your rights, also a bad one that you open by accident. With fewer rights, it can break less.</details>

## Stop point
✅ Good place to stop, or carry on with [0f: reading error messages](../0f_reading_errors/README.md).

## Optional challenge
Open **Settings → Accounts → Your info**. Does it say *Administrator* under your name? (Not graded. Many home PCs make the
first account an admin; that's normal, and it's why the UAC prompt matters.)

---
← [0d: processes](../0d_processes/README.md) · Next: **[0f: reading error messages →](../0f_reading_errors/README.md)**
