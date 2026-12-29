# B3c: Copying text, and the byte that ends it

[README](../../../README.md) › [Courses](../../README.md) › [trackB](../README.md) › **B3c: copying text, and the byte that ends it**

**Time:** 20–30 min · **Before you start:** [B3b: malloc and free](../3b_alloc/README.md)

**Ready?** How many bytes does `malloc(3 * sizeof(int))` give you? If you don't know, look at [B3b](../3b_alloc/README.md), part 1.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From B3b: what has to happen to each memory that you got from <code>malloc</code>?
   <details><summary>Answer</summary>It has to be given back with <code>free</code>, exactly once.</details>
2. From B1b: an array has 4 numbers. What is the last index?
   <details><summary>Answer</summary>3.</details>
3. From 3f: what is the difference between encoding and encryption?
   <details><summary>Answer</summary>Encoding has no secret: everybody who knows the table can turn it back. For encryption, you need a key.</details>

## Why it matters
In 2014, the bug "Heartbleed" let anybody read passwords and keys from the memory of many web servers. The server copied as many bytes as the visitor *said*, and not as many as there were.

## You will be able to
- say how C knows where a text ends
- choose between `strcpy`, `memcpy` and `snprintf`
- count how much room a text needs

## New words
- **[null byte](../../course0-computerFoundations/GLOSSARY.md#null-byte)**: a byte with the value 0, which marks the end of a string in C.
- **[buffer](../../course0-computerFoundations/GLOSSARY.md#buffer)**: a piece of memory where data waits, with a fixed size.

## The idea

**1. A string ends with a 0.** C has no real type for text. A string is a row of characters in memory, and behind the last one comes a byte with the value 0, the [null byte](../../course0-computerFoundations/GLOSSARY.md#null-byte), written `\0`:

![A buffer of 8 bytes. With a null byte behind cat, printing stops there. Without it, printing goes on into the old bytes](null-byte.svg)

In words: the word `cat` needs 4 bytes, one more than it has letters. `printf` and `strlen` go on until they find the 0. If it's missing, they go on into whatever is behind. `strlen("cat")` gives 3: it doesn't count the 0.

**2. Three ways to copy:**

| Function | It stops | Danger |
|---|---|---|
| `strcpy(to, from)` | after the `\0` of `from` | never asks how big `to` is |
| `memcpy(to, from, n)` | after exactly `n` bytes | you have to get `n` right, and it doesn't add a `\0` |
| `snprintf(to, sizeof to, "%s", from)` | when `to` is full, or `from` ends | cuts a long text off, but it's always safe, with a `\0` |

In all of them, the target comes first, like in `to = from`.

**3. Room for the end.** A [buffer](../../course0-computerFoundations/GLOSSARY.md#buffer) `char city[10]` has room for 9 letters and the `\0`. Forgetting that one place is so common that it has a name: an *off-by-one error*.

## Demo

**Where:** Ubuntu, in this lesson's folder. **Goal:** watch the bytes. [`memcpy_demo.c`](memcpy_demo.c) is finished, and it's the exercise too: before you run it, read it and write down what the lines that start with `dst after memcpy` and `memcpy without \0` will show.

```bash
cd ~/course/courses/trackB-C/3c_memcpy
gcc -Wall -std=c11 memcpy_demo.c -o memcpy_demo && ./memcpy_demo
```

**You should see** every buffer twice, as letters and in hex. `\0` is `00`. The X are `58`: the program fills the buffer with them first, so that you can see what was *not* overwritten.

## Your turn

Nothing to write here: compare the output with your notes. If a line surprised you, find it in the code, and read the comment next to it.

Then answer the questions in [`quiz.txt`](quiz.txt), and check with `cd ~/course` and `python check.py B3c`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| strange letters behind your text | the `\0` is missing | copy `strlen(from) + 1` bytes, or use `snprintf` |
| the last letter is missing | there was no room for it | count the `\0` too |
| the grader says that the output differs | `memcpy_demo.c` was changed | in GitHub Desktop: right-click the file → **Discard changes** |

If you've been at this for more than 60 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A program has the text, but not its length. How can it find out where the text ends, and what can go wrong?

<details><summary>One good answer</summary>It goes from byte to byte until it finds a 0. If the 0 is missing, it reads on, into memory that belongs to something else. It can show secrets that way, or crash.</details>

## Stop point
✅ Good place to stop, or carry on with [B3d: speed: sorting a million numbers](../3d_speed/README.md).

## Optional challenge
Change a copy of the program so that the buffer has only 4 bytes, and compile it with `-fsanitize=address`. Which line does it complain about? (Not graded.)

---
← [B3b: asking for memory: malloc and free](../3b_alloc/README.md) · Next: **[B3d: speed: sorting a million numbers →](../3d_speed/README.md)**
