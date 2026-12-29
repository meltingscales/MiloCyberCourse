# 8a: Linux on your own PC

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8a: Linux on your own PC**

**Time:** 45–90 min · **Before you start:** [course6: Git](../../course6-git/README.md) and [course7: practical security](../../course7-practicalSecurity/README.md)

**Ready?** Can you open a terminal, and say what a prompt is? If not, reread [1a](../../course1-terminal/1a_meet_the_terminal/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 1g: the prompt is <code>milo@laptop:~$</code>. Which kind of shell is that?
   <details><summary>Answer</summary>Linux (or WSL): no <code>PS</code>, no <code>&gt;</code>, but a <code>$</code>.</details>
2. From 0a: what does an operating system do?
   <details><summary>Answer</summary>It starts programs, shares the computer between them, and stands between them and the hardware.</details>
3. From 6k: which file of a key pair may leave your PC?
   <details><summary>Answer</summary>The one ending in <code>.pub</code>.</details>

## Why it matters
Most websites, nearly every cloud, and most security tools run on Linux. So do phones with Android. If you work in IT or security, sooner or later there's a black window with a `$` in front of you. After this course, that's a good thing.

## You will be able to
- say what Linux and a distribution are
- open a real Linux on your own PC
- go back and forth between Windows and Linux

## New words
- **[distribution](../../course0-computerFoundations/GLOSSARY.md#distribution)**: Linux together with programs and settings, ready to use. Ubuntu is one.
- **[root](../../course0-computerFoundations/GLOSSARY.md#root)**: the administrator account of Linux, that may do everything.

## The idea

**1. What is it?** Linux itself is only the **kernel**: the inner part of an operating system (0a). A **distribution** puts everything around it that you need: a shell, tools, a way to install programs. There are hundreds: Ubuntu, Debian, Fedora, Kali. The commands in this course work on nearly all of them. We use **Ubuntu**.

It's free, and everybody may read how it's made. And a server with Linux often has no screen at all: you do everything by typing.

**2. Linux inside Windows.** With **[WSL](../../course0-computerFoundations/GLOSSARY.md#wsl)**, a real Ubuntu runs next to your Windows:

```mermaid
flowchart LR
    subgraph PC["your PC"]
        W["<b>Windows</b><br>C:\Users\Kim<br>PowerShell, VS Code"] <-->|"the bridge:<br>/mnt/c"| L["<b>Ubuntu (WSL)</b><br>/home/kim<br>bash"]
    end
```

In words: they're two systems with their own files, and there's one bridge. In Ubuntu, your Windows disk `C:` is the folder `/mnt/c`. So `C:\Users\Kim` is `/mnt/c/Users/Kim`.

That makes it a great place to practise: if you break Ubuntu, Windows doesn't notice. But the bridge works in both directions. What you delete under `/mnt/c` is really gone from Windows.

**3. Read the prompt.**

```
kim@laptop:~$
```

That's: the account `kim`, on the computer `laptop`, in the folder `~`. The `~` is your **home folder**, `/home/kim`. A `$` at the end means a normal user. A `#` means **root**, the account that may do everything: be careful there.

When Linux asks for your password, **nothing appears while you type**. No dots either. That's on purpose. Type it, and press Enter.

## More examples

Optional: some more prompts and paths, until the two systems don't confuse you any more.

**1. Windows paths, as Ubuntu sees them.**

| In Windows | In Ubuntu (WSL) |
|---|---|
| `C:\Tools\list.txt` | `/mnt/c/Tools/list.txt` |
| `D:\photos` | `/mnt/d/photos`. The letter of the disk becomes a small letter |
| `C:\Users\Nina\my plan.txt` | `"/mnt/c/Users/Nina/my plan.txt"`. The space needs quotes, as always (1c) |

Three steps: the letter goes behind `/mnt/`, the colon goes away, and every `\` becomes `/`.

**2. Who am I, and where?** Four prompts:

| Prompt | It says |
|---|---|
| `nina@laptop:~$` | normal user, in her Linux home |
| `nina@laptop:/mnt/c/Tools$` | normal user, in a folder of **Windows** |
| `root@laptop:/etc#` | root, in `/etc`. Careful: here, a typing mistake counts |
| `PS C:\Tools>` | not Linux at all: that's PowerShell |

**3. The right command in the wrong window.** You type `py check.py 8a` in Ubuntu, and it answers that there's no command `py`. Nothing is broken: `py` belongs to Windows. The other way round, `sudo` is a Linux command. So when a command that always worked is suddenly unknown, look at the prompt first. `exit` or `wsl` brings you to the other side.

**4. Now you.** Nina wants to clean up, and types these two lines in Ubuntu. (`rm -r` deletes a folder with everything in it.) Which of them touches her Windows files?

```bash
rm -r ~/old
rm -r /mnt/c/Users/Nina/old
```

<details><summary>Answer</summary>

Only the second one. `~/old` is `/home/nina/old`, inside Ubuntu. `/mnt/c/...` is the bridge: that's really `C:\Users\Nina\old`, and it's gone, without the Recycle Bin. Before you delete something under `/mnt/c`, read the path twice.

</details>

## Try it

**Setting up, once.** (You use Linux already, or a Mac? See below.)

1. **Install.** Open PowerShell **as administrator** (Start, type PowerShell, right-click, *Run as administrator*):
   ```powershell
   wsl --install -d Ubuntu
   ```
   Restart the PC when it asks. This can take a while.
2. **Your Linux account.** Start menu, **Ubuntu**. It asks for a username (small letters, no spaces) and a password. Keep the password in your password manager (3g).
3. **A short way to your course.** Close Ubuntu. Open PowerShell in the main course folder, as always, and type:
   ```powershell
   wsl
   ```
   The prompt changes: you're in Linux now, in the *same folder*. Make a link to it, called `course`, in your Linux home:
   ```bash
   ln -s "$(pwd)" ~/course
   ```
   From now on, `cd ~/course` brings you here, also when you open Ubuntu from the Start menu.
4. **Get the newest versions.** It asks for your Linux password. (8f explains it.)
   ```bash
   sudo apt update
   sudo apt upgrade
   ```

**Look around.** These only look:

```bash
whoami
pwd
cat /etc/os-release
exit
```

**You should see** your Linux name, a folder that starts with `/mnt/c` (or `/home`), and the name and version of Ubuntu. `exit` brings you back to PowerShell.

> **You're on Linux already?** 8e, 8f, 8i, 8j and 8l make users, install packages and change services. Better do that in a virtual machine with Ubuntu, and not on the computer that you need every day. **On a Mac**, you need a virtual machine too: [Multipass](https://canonical.com/multipass) makes one with Ubuntu. Ask your mentor to set it up with you. In both cases, copy or clone your course into it, and make the link from step 3.

## Your turn

1. Check your setup, in Ubuntu:
   ```bash
   cd ~/course/courses/course8-linux
   python3 linux_lab.py check 8a
   ```
   When everything has an `x`, you get a code.
2. Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8a`.

You'll have two windows open in this course: **Ubuntu** for the work, and **PowerShell** (or VS Code) for `answers.txt` and `py check.py`. They look at the same course folder.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the installation says that virtualization isn't enabled | a setting of the PC, in the BIOS/UEFI, is off | ask your mentor: it's different on every PC |
| `wsl` opens something else, or says that there's no distribution | another WSL system is the default one | `wsl --set-default Ubuntu` |
| the check says that services can't run | an older Ubuntu, without systemd | `sudo nano /etc/wsl.conf`, add the two lines `[boot]` and `systemd=true`, save, and in PowerShell: `wsl --shutdown` |
| `ln: failed to create symbolic link ... File exists` | there's a link already | `rm ~/course` removes only the link, and then again |
| you forgot your Linux password | it isn't your Windows password | in PowerShell: `wsl -u root`, then `passwd` and your Linux name |

## Explain it back
A friend says: "Linux? I'd have to delete Windows for that." What do you say?

<details><summary>One good answer</summary>No. With WSL it runs next to Windows, as if it were a program. Or in a virtual machine. And if you don't like it, you remove it, and Windows is as it was.</details>

## Stop point
✅ Good place to stop, or carry on with [8b: where everything is](../8b_file_system/README.md).

## Optional challenge
Type `uname -r` in Ubuntu: that's the version of the kernel. Which word in it shows that you're in WSL? (Not graded.)

---
← [course8](../README.md) · Next: **[8b: where everything is →](../8b_file_system/README.md)**
