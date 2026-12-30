# B3j: the protections, and why B3e turned them off

[README](../../../README.md) › [Courses](../../README.md) › [trackB](../README.md) › **B3j: the protections, and why B3e turned them off**

**Time:** 35–50 min · **Before you start:** [B3i: how the stack works](../3i_the_stack/README.md)

**Ready?** Can you say where the saved return address sits, relative to a function's local buffer? If not, reread [B3i](../3i_the_stack/README.md) first.

> **Reading and observing only.** The one hands-on step recompiles this lesson's own demo and watches a defense stop it. There is no attack on anyone, and nothing to break into. As always in this track, you only run these tools on your own practice programs.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From B3i: where does the saved return address sit, relative to a function's local variables?
   <details><summary>Answer</summary>Just past them, on the stack. That is why an overflow running off the end of a local buffer can reach it.</details>
2. From B3e: the vulnerable program was compiled with `-fno-stack-protector`. Why would B3e turn a protection *off*?
   <details><summary>Answer</summary>To study the raw bug. With the guard on, the overflow is caught, and you cannot see the plain mechanism underneath.</details>
3. From 0e: why run a program with as few rights as possible?
   <details><summary>Answer</summary>If someone takes it over through a bug, they get only the rights the program had — not the whole machine.</details>

## Why it matters
B3e passed three strange flags to make a bug easy to see. Those flags switch off real defenses that your computer uses every day. A junior defender should know what they are, what they stop, and the honest limit: they make bugs *harder* to exploit; they do not fix them.

## You will be able to
- name three defenses: the [stack canary](../../course0-computerFoundations/GLOSSARY.md#stack-canary), ASLR, and [NX / DEP](../../course0-computerFoundations/GLOSSARY.md#nx-bit)
- explain what each one makes harder
- say why the real fix is still the length check from B3e

## New words
- **[stack canary](../../course0-computerFoundations/GLOSSARY.md#stack-canary)**: a secret value the compiler puts just before the saved return address and checks before returning; if it changed, the program aborts.
- **[NX bit](../../course0-computerFoundations/GLOSSARY.md#nx-bit)** (also called DEP): a mark on memory that says "data here may not be run as code."

## The idea

**1. The stack canary.** The compiler can place a secret value — a [stack canary](../../course0-computerFoundations/GLOSSARY.md#stack-canary) — on the stack, just before the saved return address. Right before the function returns, it checks the canary. An overflow that runs up toward the return address has to cross the canary first, so it changes it. The check then fails and the program stops hard:

![The stack from B3i with a canary added between the buffer and the saved return address; an overflow from the buffer hits the canary before reaching the return address](canary.svg)

In words: the canary is like a trip-wire between the buffer and the return address. `gcc -fstack-protector` turns it on (it is on by default today). When it trips, you see `*** stack smashing detected ***`. B3e passed `-fno-stack-protector` to remove the trip-wire and show the bug underneath.

**2. ASLR: addresses move every run.** In B3i, every address `gdb` printed would be different the next run. That is [ASLR](../../course0-computerFoundations/GLOSSARY.md#aslr) (address space layout randomization): the operating system loads the stack, the program and the libraries at a different place each time. If an attacker needs to know the exact address to jump to, they now have to guess, and a wrong guess usually just crashes the program. B3e's bug overwrote a neighbour by *position*, not by a fixed address, which is one reason it stayed reliable — but a return-address attack has to defeat ASLR.

**3. NX / DEP: data is not code.** The [NX bit](../../course0-computerFoundations/GLOSSARY.md#nx-bit) (No-eXecute; Microsoft calls it DEP, Data Execution Prevention) marks the stack and other data memory as "not runnable." So even if an attacker writes their own instructions into a buffer, the CPU refuses to run them from there. B3e never relied on this, which is why it did not have to disable it.

**4. Two more, briefly.** You will see two more names in build output. **PIE** (position-independent executable) lets ASLR move the program itself, not just the libraries. **RELRO** makes certain tables read-only after the program starts, so an overflow cannot rewrite them. Both are automatic in modern compilers — more of the same idea: make the attacker's job harder.

**5. The honest part.** None of these defenses *fixes* the bug. The program still writes past the end of a buffer; the defenses only make that harder to turn into a takeover, or turn it into a crash instead of a silent compromise. A crash is a denial of service — still a problem. The real fix is the one from B3e: check the length before you copy. `sizeof` even tells you the size, so you do not have to hard-code it.

## Demo

**Where:** Ubuntu, in this lesson's folder. **Goal:** watch the canary fire. [`demo.c`](demo.c) copies a name into a small buffer with no length check — the B3e bug. First build it with the guard **on** and give it a short name:

```bash
cd ~/course/courses/trackB-C/3j_protections
gcc -std=c11 -O0 -fstack-protector-all demo.c -o demo
./demo Milo
```

**You should see** a normal run:

```
Hello, Milo!
still running
```

Now give it a name that is far too long (more than the 12-byte buffer):

```bash
./demo AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
```

**You should see** the guard catch it — the program aborts instead of running on:

```
*** stack smashing detected ***: terminated
Aborted (core dumped)
```

Build the very same file the way B3e does, with the guard **off**, and the long name no longer trips anything — it just corrupts memory and usually crashes with no message:

```bash
gcc -std=c11 -O0 -fno-stack-protector -U_FORTIFY_SOURCE demo.c -o demo_unsafe
./demo_unsafe AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
```

```
Segmentation fault (core dumped)
```

In words: same source, same bug. With the canary, the overflow is caught cleanly. Without it, the program runs off a cliff. Neither build is *correct* — both still copy without checking. That is the point of part 5.

## More examples

The real fix, in small pieces. Optional, as always.

**1. Check the length first.** A tiny helper that just answers "does it fit?" is the whole idea of the fix:

```c
#include <stdio.h>
#include <string.h>

int fits(const char *input, int size) {
    return (int)strlen(input) < size;   /* room for the letters and the \0 */
}

int main(void) {
    printf("12A fits in 8: %s\n", fits("12A", 8) ? "yes" : "no");
    printf("12345678F fits in 8: %s\n", fits("12345678F", 8) ? "yes" : "no");
    return 0;
}
```

```text
12A fits in 8: yes
12345678F fits in 8: no
```

With this check in front of the copy, no overflow happens, and the canary never has to fire.

**2. `sizeof` knows the size.** You never have to remember the magic number — `sizeof` gives it:

```c
#include <stdio.h>

int main(void) {
    char seat[8];
    char code[16];
    printf("seat holds %zu bytes\n", sizeof seat);
    printf("code holds %zu bytes\n", sizeof code);
    return 0;
}
```

```text
seat holds 8 bytes
code holds 16 bytes
```

**3. Now you.** An attacker overwrites a local buffer with their own instructions and sets the return address to point at them. Which defense stops the instructions from *running*, and which makes the address *hard to guess*?

<details><summary>Answer</summary>NX / DEP stops data in the buffer from running as code. ASLR makes the address hard to guess, because everything moves each run. The stack canary would likely catch the overflow before either, because it sits between the buffer and the return address.</details>

## Predict
Open [`quiz.txt`](quiz.txt) and answer the first question before reading on.

## Common mistakes
This lesson has no program for you to write. If the demo does not abort with the guard on, check that you compiled with `-fstack-protector-all` (not `-fno-stack-protector`), and that the name you passed is long enough to overrun the 12-byte buffer.

If you've been at this for more than 100 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `python check.py B3j`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A teammate says: "We build with the stack canary and ASLR on, so the overflow bug is fixed." What do you say?

<details><summary>One good answer</summary>Those are defenses, not fixes. The program still writes past the buffer. The canary and ASLR make a takeover harder — often turning it into a crash — but a crash is still a denial of service. The fix is to check the length before copying.</details>

## Stop point
✅ Good place to stop, or go back to [B3f: structs](../3f_structs/README.md) and then the assessment [B3g](../3g_assessment/README.md).

## Optional challenge
Build the demo with `-fstack-protector` (the normal level, not `-all`) instead of `-fstack-protector-all`. Does a small `char name[12]` still get a canary? Try it, and read what `-fstack-protector` protects by default. (Not graded.)

---
← [B3i: how the stack works](../3i_the_stack/README.md) · Next: **[B3f: structs →](../3f_structs/README.md)**
