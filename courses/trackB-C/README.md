# trackB-C

[README](../../README.md) › [Courses](../README.md) › **trackB-C**

> **Later track** (see the [course list](../README.md)). It's optional, and you can start it once you've finished [course5](../course5-pythonFromZero/README.md).
> Lesson ids start with `B`: the folder `3a_hello` is lesson **B3a**. (The numbers jump from 1 to 3, because the lessons with a 3 are older.)
> **On Windows, do the [one-time WSL setup](#setup-on-windows-wsl) below first.**

C is the language underneath almost everything: operating systems, Python itself, routers, game consoles.
It's fast because it does exactly what you say and nothing more. That includes nothing to stop you
from writing past the end of an array. Most of the history of exploitation starts there.

**Before you start:** Python from course5 (loops, `if`, functions), and [course3](../course3-securityFoundations/README.md) for the "Remember?" questions. [trackA](../trackA-architecture/README.md) isn't needed, but whoever did it will recognize addresses, pointers and the 0 at the end of a string.
**Total time:** about 7–11 hours, over several sessions, plus the setup.

```mermaid
flowchart LR
    B["B1a, B1b<br>C for Python people"] --> P["B3a<br>printf"] --> M["B3b<br>memory"]
    P --> H["B3h<br>hex and bytes"] --> X
    M --> S["B3d<br>speed"] --> Z["B3g<br>assessment"]
    M --> T["B3c<br>text"] --> X["B3e<br>attack and fix"] --> Z
    X --> I["B3i<br>the stack"] --> J["B3j<br>protections"]
    T --> F["B3f<br>structs"] --> Z
```

In words: the first five lessons build on each other, up to memory and text. After that, you can do speed, the attacks and structs in the order you like. The assessment needs them all. Three optional lessons go deeper: **B3h** (hex and bytes) prepares the payload in B3e, and **B3i** and **B3j** explain the stack and the protections behind the flags B3e uses. They are not needed for the assessment.

## The lessons

| # | Lesson | What you learn | Time |
|---|---|---|---|
| B1a | [From Python to C](1a_from_python/README.md) | compile and run; types, `if`, loops, functions | 45–75 min |
| B1b | [Arrays and addresses](1b_addresses/README.md) | `&`, `*`, and a function that changes its caller's variable | 45–75 min |
| B3a | [printf and its placeholders](3a_hello/README.md) | print every kind of value | 20–35 min |
| B3b | [Asking for memory](3b_alloc/README.md) | `malloc`, `calloc`, `free`, and how to find a leak | 40–60 min |
| B3c | [Copying text](3c_memcpy/README.md) | `strcpy`, `memcpy`, and the `\0` at the end (a finished example) | 20–30 min |
| B3h | [Hex and bytes](3h_hex_and_bytes/README.md) | reading hex, and the bytes of an `int` in memory (little-endian) | 30–45 min |
| B3d | [Speed](3d_speed/README.md) | `qsort` with your own order, C against Python | 40–70 min |
| B3e | [Why C is dangerous](3e_dangerous/README.md) | a buffer overflow and a command injection: use them, then fix them | 90–150 min |
| B3i | [How the stack works](3i_the_stack/README.md) | stack frames, the saved return address, why an overflow is serious (reading only) | 35–50 min |
| B3j | [The protections](3j_protections/README.md) | stack canary, ASLR, NX/DEP, and why B3e turned them off | 35–50 min |
| B3f | [Structs](3f_structs/README.md) | values that belong together, and `->` | 40–70 min |
| B3g | [The assessment](3g_assessment/README.md) | a program to write, one to repair, and 18 questions, in two versions | 75–120 min |

## Setup

C programs are built with a **compiler** called `gcc`, and this track's grader needs Linux to run them
(the exploits in B3e depend on how Linux lays out memory).

* **Linux or macOS:** you probably have `gcc` already (`gcc --version`; on macOS run `xcode-select --install`).
  Then check with `python3 check.py trackB`, or one lesson with `python3 check.py B1a`.
* **Windows:** follow the one-time WSL setup below.

### Setup on Windows (WSL)

**[WSL](../course0-computerFoundations/GLOSSARY.md#wsl)** (Windows Subsystem for Linux) is a real Linux system, Ubuntu,
running inside Windows. You'll type Linux commands into it. [course8](../course8-linux/README.md) teaches Linux properly; for now, follow the steps exactly.
**Time:** 30–60 minutes, once. If anything here goes wrong, stop and ask your mentor: it's a setup problem, not a C problem.

1. **Install Ubuntu** with [lesson 8a](../course8-linux/8a_first_steps/README.md), all of its "Try it", including the link `~/course`. (You can do 8a without the rest of course8.)
2. **Go to your course folder,** inside Ubuntu:
   ```bash
   cd ~/course
   ```
   This is the same folder GitHub Desktop and VS Code use, so you keep one copy of your work.
3. **Install the Linux tools** (gcc, the debugger, and the grader). It asks for the Linux password from 8a:
   ```bash
   bash scripts/bootstrap-linux.sh --track c
   ```
4. **Check it worked:**
   ```bash
   source .venv/bin/activate
   gcc --version
   python check.py B1a
   ```
   `gcc --version` should print a version number. The check should show **TODO** for B1a, which means "not done yet, but gradable".

**Every time you work on this track:** open Ubuntu, then
```bash
cd ~/course
source .venv/bin/activate
python check.py B1a       # or the whole track: python check.py trackB
```
Edit files in VS Code on Windows as usual, and commit and push with GitHub Desktop as usual. Only compiling and grading happen in Ubuntu.
The programs that `gcc` makes (files without an ending, like `hello`) don't show up in GitHub Desktop: they're made from your `.c` files, so nobody needs them in the repository.

**Optional, nicer:** in VS Code install the **WSL** and **C/C++** extensions, then Command Palette → **WSL: Open Folder in WSL…** and pick the course folder.
VS Code's terminal is then an Ubuntu terminal, and you can debug C the same way you debug Python (`F5`).

## Want more?

* *The C Programming Language* (K&R), the classic
* *Effective C* by Robert Seacord (No Starch Press), modern and security-minded
* *Hacking: The Art of Exploitation* by Jon Erickson (No Starch Press). Chapter 0x200 is C, 0x300 is exploitation. It's the perfect companion to B3e.
* CS50 (Harvard, free), weeks 1–5 are C: <https://cs50.harvard.edu/x/>
* <https://www.w3schools.com/c/>

> B3e is about *understanding* vulnerabilities so you can find and fix them. Only attack programs
> you own or have written permission to test.

**Mentor checkpoint (suggested):** after B3g, show one of your two attacks from B3e, and explain the line that stops it.

## Connects to

* B3h gives the hex and little-endian bytes that B3e's payload needs; B3i and B3j explain the call stack and the compiler/OS protections behind the flags B3e disables (`-fno-stack-protector`, `-U_FORTIFY_SOURCE`). B3i's stack frames are [5t](../course5-pythonFromZero/5t_debugging/README.md)'s call stack, now seen in memory.
* B3b (`malloc`) and B3e (buffer overflow) explain how the dynamic array in [trackC](../trackC-dataStructures/README.md) works underneath, and what goes wrong.
* [trackA](../trackA-architecture/README.md) shows the same ideas one level down: pointers (A2k), the 0 at the end of a string (A2j), and overflow (A2e).
* B3e's command injection runs with the program's rights: course0's [0e (least privilege)](../course0-computerFoundations/0e_users_and_admin/README.md) explains why that matters.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
