# 0c: Local and remote, downloading and installing

[README](../../../README.md) › [Courses](../../README.md) › [course0](../README.md) › **0c: local and remote**

**Time:** 15–25 min · **Before you start:** [0b: files and extensions](../0b_files_and_extensions/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 0b: in <code>holiday-photo.jpg.exe</code>, what's the real extension, and what will double-clicking it do?
   <details><summary>Answer</summary><code>.exe</code>, after the <strong>last</strong> dot. Double-clicking runs it as a program.</details>
2. From 0a: which program decides whether another program may use the network?
   <details><summary>Answer</summary>The operating system.</details>

## You will be able to
- tell whether something is stored on your computer or somewhere else
- explain the difference between downloading and installing
- say where it's safe to get software from

## New words
- **[local and remote](../GLOSSARY.md#local-and-remote)**: *local* means on this computer; *remote* means on another computer, reached over a network.
- **[download vs install](../GLOSSARY.md#download-vs-install)**: downloading copies a file onto your computer; installing sets a program up so it can be used.

## The idea

**1. Local or remote?** Files in `C:\Users\you\Documents` or `Downloads` are **local**: they're on your computer's disk and
work without the internet. A Google Doc, your Gmail inbox or a website are **remote**: they live on someone else's computers
(**servers**), and your browser shows you a copy. OneDrive and Dropbox mix the two: a cloud icon next to a file means it's
only remote until you open it and it's downloaded.

Security cares about this because remote things are reached over a network, where other people can also try to reach them.

**2. Downloading is not installing.** When you download `setup.exe`, you've only copied an **installer** file into your
Downloads folder. Nothing has run yet. **Installing** means running that installer, which usually copies the program's files
into `C:\Program Files`, adds it to the Start menu, and sometimes adds it to the [PATH](../GLOSSARY.md#path-environment-variable)
(course1 explains PATH). Installing for everyone needs [administrator](../GLOSSARY.md#administrator) rights; 0e covers that.

```mermaid
flowchart LR
    W["The maker's website<br>(remote)"] -->|"1. download:<br>copies a file"| D["setup.exe in Downloads<br>(local, nothing has run yet)"]
    D -->|"2. install:<br>you run it"| P["Program Files<br>and the Start menu"]
```

In words: downloading copies the installer from a remote computer to yours, and that's all. Only the second step, running it, puts the program on your PC.

**3. The risky moment is opening or running.** A downloaded file mostly can't hurt you while it just sits there. The danger
is when you *open* or *run* it, so be picky about where your files and programs come from: the software maker's official
website or an app store (like the Microsoft Store or `winget`, which Setup used). Not a link in an unexpected email, and never a
pop-up saying your PC is infected.

## Example

You want VLC, a video player. You search for it and open **videolan.org** (the official site), click Download, and get
`vlc-3.0.21-win64.exe` in Downloads. That's step one: downloaded, not installed. You double-click it, Windows asks for admin
permission (installing changes the whole computer), and the installer copies VLC into Program Files. Now it's installed and
appears in the Start menu. You can delete the installer file afterwards; VLC keeps working.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 0c`

## Common mistakes
| Mistake | Fix |
|---|---|
| thinking a downloaded file is already installed | downloaded = you have the installer; installed = you ran it |
| thinking a website is local because it's on your screen | your screen shows a copy; the website lives on a server |

## Stop point
✅ Good place to stop, or carry on with [0d: processes](../0d_processes/README.md).

## Optional challenge
Open **Settings → Apps → Installed apps**. Find one program you installed yourself and one that came with Windows. (Not graded.)

---
← [0b: files and extensions](../0b_files_and_extensions/README.md) · Next: **[0d: processes →](../0d_processes/README.md)**
