# trackB-C

[README](../../README.md) › [Courses](../README.md) › **trackB-C**

> **Later track** (see the [course list](../README.md)). This was course3-C. It is optional, and you can start it once you've finished
> course5-pythonFromZero. It still works and is still graded. Item IDs in the grader now start with `B` (e.g. `B3e`).
> **On Windows, do the [one-time WSL setup](#setup-on-windows-wsl) below first.**

C is the language underneath almost everything: operating systems, Python itself, routers, game consoles.
It's fast because it does exactly what you say and nothing more. That includes nothing to stop you
from writing past the end of an array. Most of the history of exploitation is in this course.

## Setup

C programs are built with a **compiler** called `gcc`, and this track's grader needs Linux to run them
(the exploits in B3e depend on how Linux lays out memory).

* **Linux or macOS:** you probably have `gcc` already (`gcc --version`; on macOS run `xcode-select --install`).
  Then grade with `pytest -k trackB`.
* **Windows:** follow the one-time WSL setup below.

### Setup on Windows (WSL)

**[WSL](../course0-computerFoundations/GLOSSARY.md#wsl)** (Windows Subsystem for Linux) is a real Linux system, Ubuntu,
running inside Windows. You'll type Linux commands into it. Course8 teaches Linux properly; for now, follow the steps exactly.
**Time:** 30–60 minutes, once. If anything here goes wrong, stop and ask your mentor: it's a setup problem, not a C problem.

1. **Install WSL.** Open PowerShell **as Administrator** (Start → type PowerShell → right-click → Run as administrator), then:
   ```powershell
   wsl --install -d Ubuntu
   ```
   Restart the computer when it asks.
2. **Open Ubuntu for the first time.** Start menu → **Ubuntu**. It asks you to make a Linux username and password.
   They don't have to match your Windows ones. **The password doesn't show while you type it.** That's normal; type it and press Enter.
3. **Go to your course folder.** Inside Ubuntu, your Windows `C:` drive is at `/mnt/c`. Type (with your Windows user name):
   ```bash
   cd /mnt/c/Users/YOUR-WINDOWS-NAME/Documents/GitHub/MiloCyberCourse
   ```
   This is the same folder GitHub Desktop and VS Code use, so you keep one copy of your work.
4. **Install the Linux tools** (gcc, the debugger, and the grader). It asks for the Linux password from step 2:
   ```bash
   bash scripts/bootstrap-linux.sh --track c
   ```
5. **Check it worked:**
   ```bash
   source .venv/bin/activate
   gcc --version
   pytest -k B3a
   ```
   `gcc --version` should print a version number. `pytest -k B3a` should show **TODO** for B3a, which means "not done yet, but gradable".

**Every time you work on this track:** open Ubuntu, then
```bash
cd /mnt/c/Users/YOUR-WINDOWS-NAME/Documents/GitHub/MiloCyberCourse
source .venv/bin/activate
pytest -k trackB          # or one lesson: pytest -k B3a
```
Edit files in VS Code on Windows as usual, and commit and push with GitHub Desktop as usual. Only compiling and grading happen in Ubuntu.

**Optional, nicer:** in VS Code install the **WSL** and **C/C++** extensions, then Command Palette → **WSL: Open Folder in WSL…** and pick the course folder.
VS Code's terminal is then an Ubuntu terminal, and you can debug C the same way you debug Python (`F5`).

| Item | Folder | What you learn |
|---|---|---|
| 3a | `3a_hello/` | compiling, `printf` format specifiers |
| 3b | `3b_alloc/` | `malloc` / `calloc` / `free`, uninitialized memory, leaks (AddressSanitizer) |
| 3c | `3c_memcpy/` | **freebie**: `memcpy` vs `strcpy`, the `\0` terminator |
| 3d | `3d_speed/` | qsort, function pointers, and why C is fast (vs `sort.py`) |
| 3e | `3e_dangerous/` | **why C is dangerous**: a buffer overflow you exploit, then fix; a `popen` command injection you exploit, then fix |
| 3f | `3f_structs/` | structs, pointers to structs, `->`, the ancestor of objects |

Where to learn:
* *The C Programming Language* (K&R), the classic
* *Effective C* by Robert Seacord (No Starch Press), modern and security-minded
* *Hacking: The Art of Exploitation* by Jon Erickson (No Starch Press). Chapter 0x200 is C, 0x300 is exploitation. It's the perfect companion to 3e.
* CS50 (Harvard, free), weeks 1–5 are C: <https://cs50.harvard.edu/x/>
* <https://www.w3schools.com/c/>

> 3e is about *understanding* vulnerabilities so you can find and fix them. Only attack programs
> you own or have written permission to test.

## Connects to

* 3b (`malloc`) and 3e (buffer overflow) explain how the dynamic array in [trackC](../trackC-dataStructures/) works underneath, and what goes wrong.
* 3e's command injection runs with the program's rights: course0's [0e (least privilege)](../course0-computerFoundations/0e_users_and_admin/README.md) explains why that matters.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
