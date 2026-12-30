# B3i: how the stack works

[README](../../../README.md) › [Courses](../../README.md) › [trackB](../README.md) › **B3i: how the stack works**

**Time:** 35–50 min · **Before you start:** [B3e: why C is dangerous](../3e_dangerous/README.md)

**Ready?** Can you explain, in one sentence, what B3e's buffer overflow did to the byte behind the buffer? If not, reread [B3e](../3e_dangerous/README.md) first.

> **Reading only.** This lesson looks at memory with a debugger. There is nothing to attack, and no program to break into. As always in this track, you only ever run these tools on your own practice programs.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From B3e: when you typed too many characters into the ticket's `seat`, where did the extra one go?
   <details><summary>Answer</summary>Into the next byte in memory, the <code>travel_class</code> field. That is a buffer overflow: the neighbour gets overwritten.</details>
2. From B1b: you have `int a[8]`, and you write to `a[8]`. What does C do?
   <details><summary>Answer</summary>Nothing stops you. It writes into whatever happens to be there, just past the array. C does not check.</details>
3. From 5t: what is the "call stack"?
   <details><summary>Answer</summary>The list of functions running right now. Each one was called by the one below it, and that one waits for its answer.</details>

## Why it matters
B3e overwrote a neighbouring *field* — annoying, but contained. The same bug in a local variable can reach something far more valuable: the address the CPU saved to know where to return. Understanding the stack is what turns "it crashed with long input" into "I know why, and I know the fix."

## You will be able to
- say what a [stack frame](../../course0-computerFoundations/GLOSSARY.md#stack-frame) is and what it holds
- explain what the [return address](../../course0-computerFoundations/GLOSSARY.md#return-address) is and where it sits
- say why an unchecked copy into a local buffer is a serious bug, not a cosmetic one

## New words
- **[stack frame](../../course0-computerFoundations/GLOSSARY.md#stack-frame)**: the slice of the stack that one running function gets, holding its local variables.
- **[return address](../../course0-computerFoundations/GLOSSARY.md#return-address)**: the saved address a function returns to, kept on the stack near its caller's frame.

## The idea

**1. Each function call gets a frame.** When one function calls another, the called function needs somewhere to keep its own local variables. It gets a fresh slice of memory called a [stack frame](../../course0-computerFoundations/GLOSSARY.md#stack-frame). Frames pile up as calls go deeper, and the top one pops off when a function returns — last in, first out, like a stack of plates. This is the [call stack](../../course0-computerFoundations/GLOSSARY.md#call-stack) from 5t, now seen in memory.

```mermaid
flowchart TB
    A["main's frame<br>(depth = 1)"] --> B["greet's frame<br>(depth = 2)"] --> C["helper's frame<br>(depth = 3) — on top"]
```

In words: `main` calls `greet`, which calls `helper`. While `helper` runs, all three frames exist, stacked. When `helper` returns, its frame is gone and `greet` is on top again. A local array, like `char name[8]`, lives inside its function's frame.

**2. The return address rides along.** When `main` calls `greet`, the CPU has to remember *where in `main`* to carry on once `greet` finishes. It saves that spot — the [return address](../../course0-computerFoundations/GLOSSARY.md#return-address) — on the stack, right next to `greet`'s frame. Returning just means "jump back to the saved address." You never type it; the CPU manages it for you.

![Two stack frames: main's frame on top, then the saved return address, then greet's frame holding the buffer name[8]; an overflow writes upward from the buffer toward the return address](stack.svg)

In words: the saved return address sits just past `greet`'s local variables. So the layout, from the buffer outward, is: `name[8]`, then other frame data, then the saved return address, then `main`.

**3. Why that makes the bug serious.** In B3e the overflow reached a *neighbouring field* on purpose, so the result was reliable and easy to see. But a buffer is often a local variable in a frame. Writing far enough past it runs through the rest of the frame and into the saved return address. If that gets overwritten with garbage, the function returns to a nonsense address and the program crashes. (Making it return somewhere *useful* is a real exploit technique, and far harder; we do not do that here — this lesson is about understanding why the bug matters and, in B3j, how systems defend against it.) The honest summary: an unchecked copy is not a cosmetic bug. The fix is still the length check from B3e.

## Demo

**Where:** Ubuntu, in this lesson's folder. **Goal:** watch three frames come and go. [`demo.c`](demo.c) has `main` call `greet` call `helper`, each printing its depth.

```bash
cd ~/course/courses/trackB-C/3i_the_stack
gcc -std=c11 -Wall demo.c -o demo && ./demo
```

**You should see** the depth climb to 3 and come back down:

```
main: starting, depth = 1
greet: hello Milo, depth = 2
helper: my frame is on top now, depth = 3
greet: helper returned, depth = 2
main: all done, depth = 1
```

Each line after `helper` is a frame that popped: the program is literally walking back down the stack.

## A look inside (optional)

You do not have to run this, and you cannot break anything by reading it. Build the demo with debug info and stop inside `helper`:

```bash
gcc -std=c11 -g -O0 demo.c -o demo_dbg
gdb -q ./demo_dbg
(gdb) break helper
(gdb) run
(gdb) backtrace
(gdb) info frame
```

A real run printed this (your addresses will be different — that is the whole point of the next lesson):

```
#0  helper () at demo.c:5
#1  0x00005555555551ba in greet (who=0x555555556098 "Milo") at demo.c:12
#2  0x000055555555520d in main () at demo.c:19
...
 rip = 0x555555555161 in helper (demo.c:5); saved rip = 0x5555555551ba
 Saved registers:
  rbp at 0x7fffffffd7f0, rip at 0x7fffffffd7f8
```

In words: `backtrace` shows the three frames, newest first — exactly the picture above. The `saved rip = 0x...51ba` line is the return address: where `helper` will jump back to, which is inside `greet`. The last line says that saved return address is itself stored on the stack (at `0x...d7f8`), near the frame's data. That is the value an overflow could reach.

You can even see where that number comes from. `objdump -d demo_dbg` disassembles the program; the part of `greet` that calls `helper` looks like this:

```
11b0:   call   1030 <printf@plt>
11b5:   call   1159 <helper>
11ba:   mov    -0x4(%rbp),%eax      <- the instruction right after the call
```

The CPU saves the address of the instruction *after* `call helper` — here `...11ba` — so it knows where to resume. That is exactly the `saved rip` gdb showed.

## More examples

Small, deterministic programs about frames. Optional, as always.

**1. A fresh local every call.** Each call to `tick` gets its own new frame, so `count` starts at 0 each time:

```c
#include <stdio.h>

void tick(void) {
    int count = 0;
    count = count + 1;
    printf("count = %d\n", count);
}

int main(void) {
    tick();
    tick();
    tick();
    return 0;
}
```

```text
count = 1
count = 1
count = 1
```

The local did not "remember" the last call: its frame was gone and a new one took its place.

**2. Returns happen in reverse order.** The deepest call finishes first (last in, first out):

```c
#include <stdio.h>

void inner(void) {
    printf("inner runs\n");
}

void outer(void) {
    printf("outer before\n");
    inner();
    printf("outer after\n");
}

int main(void) {
    outer();
    printf("main ends\n");
    return 0;
}
```

```text
outer before
inner runs
outer after
main ends
```

`inner` runs in the middle, between `outer`'s two lines: its frame was pushed and popped while `outer` waited.

**3. Now you.** In example 2, which function's frame is on top at the moment `inner` prints?

<details><summary>Answer</summary><code>inner</code>. The stack at that moment is <code>main</code> → <code>outer</code> → <code>inner</code>, with <code>inner</code> on top. It pops first, then <code>outer</code>, then <code>main</code>.</details>

## Predict
Open [`quiz.txt`](quiz.txt) and answer the first question before reading on.

## Common mistakes
This lesson has no program for you to write, so there is nothing to compile. If `gdb` or `objdump` is missing, install it with the track's setup (`bash scripts/bootstrap-linux.sh --track c`), or just read the captured output above — the quiz does not need the tools.

If you've been at this for more than 100 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `python check.py B3i`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why is a buffer overflow in a local array more dangerous than overflowing B3e's struct field?

<details><summary>One good answer</summary>A local array lives in the function's frame, and the saved return address sits just past it. Overflow far enough and you reach that address. B3e's field was just a neighbouring variable; the return address decides where the program goes next, which is why attackers aim for it.</details>

## Stop point
✅ Good place to stop, or carry on with [B3j: the protections](../3j_protections/README.md), which explains the flags B3e turned off.

## Optional challenge
Add a fourth function so the chain is `main` → `a` → `b` → `c`. Predict how many frames `backtrace` will show when you break in `c`, then check. (Not graded.)

---
← [B3e: why C is dangerous](../3e_dangerous/README.md) · Next: **[B3j: the protections →](../3j_protections/README.md)**
