# trackB-C

[README](../../README.md) › [Courses](../README.md) › **trackB-C**

> **Later track** (see the [course list](../README.md)). This was course3-C. It is optional advanced material for after the core path (course0 to course9),
> and it still works and is still graded. Item IDs in the grader now start with `B` (e.g. `B3e`).

C is the language underneath almost everything: operating systems, Python itself, routers, game consoles.
It's fast because it does exactly what you say and nothing more. That includes nothing to stop you
from writing past the end of an array. Most of the history of exploitation is in this course.

## Setup

You need `gcc`. **Linux/macOS:** you probably have it (`gcc --version`; on macOS run `xcode-select --install`).
**Windows:** install WSL (`wsl --install` in an admin PowerShell, reboot, open "Ubuntu"), then
`sudo apt update && sudo apt install -y build-essential gdb python3-pip`. Work on the repo from inside WSL.
VS Code + the "WSL" and "C/C++" extensions let you debug C exactly like you debugged Python in 1d.

```bash
pytest grader/test_trackB_c.py
```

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
