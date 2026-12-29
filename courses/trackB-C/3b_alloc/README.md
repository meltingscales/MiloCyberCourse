# B3b: Asking for memory: malloc and free

[README](../../../README.md) › [Courses](../../README.md) › [trackB](../README.md) › **B3b: asking for memory: malloc and free**

**Time:** 40–60 min · **Before you start:** [B3a: printf](../3a_hello/README.md)

**Ready?** What do `&x` and `*p` mean? If you have to guess, reread [B1b](../1b_addresses/README.md).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From B3a: which placeholder prints a number in hex?
   <details><summary>Answer</summary><code>%x</code></details>
2. From B1b: how does a function change a variable of its caller?
   <details><summary>Answer</summary>It gets the address of the variable.</details>
3. From 3c: what is an attack surface?
   <details><summary>Answer</summary>All the places where an attacker could try to get in.</details>

## Why it matters
A program often doesn't know how much memory it will need: how long is the file, how many visitors come? Asking for memory while it runs is simple. Giving it back at the right moment is what goes wrong.

## You will be able to
- ask for memory, check it, use it, and give it back
- say what's in memory that you've just got
- find a leak with a tool

## New words
- **[heap](../../course0-computerFoundations/GLOSSARY.md#heap)**: the part of memory where a program can ask for more while it runs.
- **[memory leak](../../course0-computerFoundations/GLOSSARY.md#memory-leak)**: memory that a program got, and never gives back.
- **[uninitialized memory](../../course0-computerFoundations/GLOSSARY.md#uninitialized-memory)**: memory that nobody has written to yet; old values may still be there.

## The idea

**1. Four steps, always the same:**

```mermaid
flowchart LR
    A["malloc<br>ask"] --> B{"NULL?"}
    B -->|"yes"| E["no memory left:<br>stop"]
    B -->|"no"| C["use it"] --> D["free<br>give it back"]
```

In words: `malloc(20)` asks for 20 bytes from the [heap](../../course0-computerFoundations/GLOSSARY.md#heap), and gives you the address of the first one. If there's nothing left, you get `NULL`, an address that means "nowhere". Check that, use the memory, then give it back with `free`.

```c
int *a = malloc(5 * sizeof *a);     /* room for 5 ints */
if (a == NULL) return 1;
```

`sizeof *a` is the size of the thing that `a` points at: 4 bytes for an int. So this asks for 20 bytes, and you use it like an array: `a[0]` to `a[4]`.

**2. Nobody cleaned it.** What's in the memory that you get?

![malloc gives six bytes with old values. calloc gives six bytes that are all zero](heap.svg)

In words: `malloc` gives you the bytes as they are. They can hold old values from your own program, so you have to write before you read. `calloc(6, 1)` ("6 things of 1 byte") sets everything to zero first.

**3. Exactly one free.** Python cleans up for you. In C it's your job, and there are three ways to get it wrong:

| Mistake | What happens |
|---|---|
| no `free` | a [memory leak](../../course0-computerFoundations/GLOSSARY.md#memory-leak): a server uses more and more memory, until it stops |
| using it *after* `free` | the memory may already belong to something else. Attackers love this one ("use after free") |
| `free` twice | the list of free memory gets mixed up |

When a program ends, the system takes all of its memory back. So a leak hurts most in programs that run for months, like servers.

## Demo

**Where:** Ubuntu, in this lesson's folder. **Goal:** see a leak. [`demo.c`](demo.c) does the four steps. With the word `leak` it "forgets" the last one.

```bash
cd ~/course/courses/trackB-C/3b_alloc
gcc -Wall -std=c11 -g -fsanitize=address demo.c -o demo
./demo
./demo leak
```

**You should see** `0 1 4 9 16` both times. The second time, AddressSanitizer complains at the end: `Direct leak of 20 byte(s)`, and below it a line with `demo.c:9`. That's where the lost memory came from. (`-g` makes line numbers possible.)

## More examples

More about counting bytes, and about getting `free` right. Skip what you don't need.

**1. How many bytes is that?** `sizeof` knows it, so you don't have to:

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *ages = malloc(10 * sizeof *ages);
    double *prices = malloc(3 * sizeof *prices);
    if (ages == NULL || prices == NULL) return 1;
    printf("%zu bytes for 10 ints\n", 10 * sizeof *ages);
    printf("%zu bytes for 3 doubles\n", 3 * sizeof *prices);
    free(ages);
    free(prices);
    return 0;
}
```

```text
40 bytes for 10 ints
24 bytes for 3 doubles
```

(`%zu` is the placeholder for sizes.) Two calls of `malloc`, so two calls of `free`: count them.

**2. The early way out.** This function is a leak, although there's a `free` in it:

```c
int check(int n) {
    int *list = malloc(n * sizeof *list);
    if (list == NULL) return 0;
    if (n > 100) return 0;      /* too many: stop here */
    /* ... work with the list ... */
    free(list);
    return 1;
}
```

With 200, the function leaves at the second `return 0`, and never gets to the `free`. There are two repairs: call `free(list)` before that `return`, or, better here, look at `n` *before* you ask for memory. When you read C, look at every `return` and ask what's still borrowed.

**3. Is a small leak bad?** A web server forgets 200 bytes for each visitor. That's nothing, or is it? With 50,000 visitors a day, it's 10,000,000 bytes, about 10 MB every day. If 1 GB is free, that's enough for about 100 days. Then the server stops in the middle of the night, and nobody has changed anything for months. An attacker can make 50,000 visits in minutes.

**4. Now you.** There's one `free` here, and it's at the end. Is everything given back?

```c
int *data = malloc(40);
data = malloc(80);
free(data);
```

<details><summary>Answer</summary>

No, 40 bytes are lost. The second line writes a new address into <code>data</code>, and the old one was stored nowhere else. So nobody can give the first block back. <code>free(data)</code> only returns the 80 bytes. One more <code>free(data);</code> between the two lines repairs it.

</details>

## Your turn

Finish [`alloc.c`](alloc.c): 16 bytes from `malloc`, 16 bytes from `calloc`, print both with the function that's already there, and give both back.

A byte is an `unsigned char` in C, so the pointer is an `unsigned char *`. Compile it both ways that stand at the top of the file, and compare the first line. Then `cd ~/course`, and `python check.py B3b`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `detected memory leaks` | a `free` is missing | the message has the line of the `malloc` |
| `heap-use-after-free` | you read the memory after giving it back | `free` comes last |
| `heap-buffer-overflow` | you went past the end | how many bytes did you ask for, and how far does the loop go? |
| the malloc line is all zeros | luck: the memory was new | nothing to fix. Compile it with AddressSanitizer, and it shows `be` |
| `implicit declaration of function 'malloc'` | the `#include` is missing | `#include <stdlib.h>` at the top |

If you've been at this for more than 120 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `python check.py B3b`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why may memory from `malloc` hold a password, although you never wrote one there?

<details><summary>One good answer</summary>malloc doesn't clean the memory. If your program had a password in memory before, and gave that memory back, then the next malloc can get the same bytes, with the password still in them.</details>

## Stop point
✅ Good place to stop, or carry on with [B3c: copying text, and the byte that ends it](../3c_memcpy/README.md).

## Optional challenge
Ask for memory for 1,000,000 ints, fill it, and print the sum. How many bytes is that? (Not graded.)

---
← [B3a: printf and its placeholders](../3a_hello/README.md) · Next: **[B3c: copying text, and the byte that ends it →](../3c_memcpy/README.md)**
