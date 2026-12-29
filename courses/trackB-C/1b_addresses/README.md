# B1b: Arrays and addresses

[README](../../../README.md) › [Courses](../../README.md) › [trackB](../README.md) › **B1b: arrays and addresses**

**Time:** 45–75 min · **Before you start:** [B1a: from Python to C](../1a_from_python/README.md)

**Ready?** Can you write a `for` loop that runs 5 times in C? If not, look at the table in [B1a](../1a_from_python/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From B1a: what is <code>7 / 2</code> in C, with two ints?
   <details><summary>Answer</summary>3: there's no room for the .5.</details>
2. From 2e: what does a port number tell a computer?
   <details><summary>Answer</summary>Which program or service the data is for.</details>

## Why it matters
Most famous holes in programs come from one mistake: a program writes to an address that isn't its own. So you need to know what an address is.

## You will be able to
- put numbers into an array, and go through it
- say what `&x` and `*p` mean
- write a function that changes a variable of somebody else

## New words
- **[array](../../course0-computerFoundations/GLOSSARY.md#array)**: values that lie next to each other in memory.
- **[memory address](../../course0-computerFoundations/GLOSSARY.md#memory-address)**: the number of a place in memory.
- **[pointer](../../course0-computerFoundations/GLOSSARY.md#pointer)**: a value that is the address of something else.

## The idea

**1. An array** is a row of values of the same type, next to each other in memory:

![Four ints at the addresses 1000, 1004, 1008 and 1012. What lies at 1016 belongs to something else](array.svg)

In words: `port[0]` is the first one, so with 4 numbers the last one is `port[3]`. An int needs 4 bytes, so the next number is always 4 addresses further. Unlike a Python list, an array never grows, and it doesn't know its own length. You have to remember it.

**2. Two signs for addresses.** `&` asks "where is it?", and `*` asks "what's there?":

```c
int lives = 3;
int *p = &lives;    /* p is a pointer: the address of an int */
*p = 2;             /* go to that address, and write 2 there */
```

In words: `lives` is now 2, although its name isn't in the last line. An address is like a house number, and `*` means "go in".

**3. Copy or address?** A function always gets a copy of what you give it:

![On the left, the function gets a copy of lives and changes only that. On the right it gets the address of lives, and changes the original](copy-or-address.svg)

In words: on the left, `main` still has 3 afterwards. On the right, the copy is a copy *of the address*, and that leads to the original. So give a function the address when it should change something.
An array is always given as an address, the one of its first value. `int *a` and `a[i]` go together: `a[i]` is short for `*(a + i)`.

**4. Nobody checks.** `port[4]` compiles, and C goes to that address: maybe it prints nonsense, maybe it overwrites something, maybe it crashes. The C standard calls this [undefined behavior](../../course0-computerFoundations/GLOSSARY.md#undefined-behavior).
A tool can watch out for you: with `-fsanitize=address`, the program stops at the first wrong address, and says which line it was. It's called [AddressSanitizer](../../course0-computerFoundations/GLOSSARY.md#addresssanitizer).

## Demo

**Where:** Ubuntu, in this lesson's folder. **Goal:** see a copy, an address and the steps of 4. Read [`demo.c`](demo.c), then:

```bash
cd ~/course/courses/trackB-C/1b_addresses
gcc -Wall -std=c11 demo.c -o demo && ./demo
```

**You should see** that `door` stays 7 after the first function, and is 8 after the second. Then three addresses in hex, each 4 more than the one before. Run it again: the addresses are probably different. Your system moves programs around in memory, so that attackers can't guess addresses.

## More examples

Pointers need a few rounds before they feel normal. Here are some more.

**1. A pointer can move on.** Follow it with your finger:

```c
#include <stdio.h>

int main(void) {
    int a = 4;
    int b = 9;
    int *p = &a;
    *p = 5;
    p = &b;
    *p = 1;
    printf("a is %d, b is %d\n", a, b);
    return 0;
}
```

```text
a is 5, b is 1
```

With the star, you change the thing it points at. Without the star (`p = &b`), you change where it points. After that line, `a` can't be reached through `p` any more.

**2. Where does the + 1 go?** Two expressions that look nearly the same:

```c
#include <stdio.h>

int main(void) {
    int size[3] = {20, 50, 90};
    printf("%d\n", *size + 1);
    printf("%d\n", *(size + 1));
    return 0;
}
```

```text
21
50
```

`*size` is the first number, and then 1 is added to it. With the parentheses, first the *address* goes one place further, and then the star reads what's there. In doubt, write `size[1]`.

**3. A function with two results.** `return` gives back only one value. With addresses, a function can fill in as many variables as you like:

```c
#include <stdio.h>

void split(int minutes, int *hours, int *rest) {
    *hours = minutes / 60;
    *rest = minutes % 60;
}

int main(void) {
    int h, m;
    split(200, &h, &m);
    printf("%d h %d min\n", h, m);
    return 0;
}
```

```text
3 h 20 min
```

Many functions of C work like this. When you see an `&` in a call, expect that this variable will be changed.

**4. Now you.** `int week[7];` is an array for seven days. Which of these leave the array?

```c
week[0]
week[7]
*(week + 6)
week[-1]
```

<details><summary>Answer</summary>

<code>week[7]</code> and <code>week[-1]</code>. The first is one place behind the end, the other one is one place in front of the start. <code>*(week + 6)</code> is <code>week[6]</code>, the last day. All four compile, because nobody checks.

</details>

## Your turn

Finish the three functions in [`arrays.c`](arrays.c): `sum`, `swap` and `reverse`. `main` is done, and calls them.

Draw four boxes for `reverse`, and swap with your finger. When do you have to stop? What happens to the one in the middle when there are five?

```bash
gcc -Wall -std=c11 -g -fsanitize=address arrays.c -o arrays && ./arrays 5 8 13 21
```

Also try one number, and five. Then `cd ~/course`, and `python check.py B1b`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `stack-buffer-overflow` and a line number | an index is too big or below 0 | print `i` in the loop. The last index is `n - 1` |
| nothing was swapped | you swapped the addresses, not the values | write `*x`, not `x` |
| both numbers are the same after `swap` | the first one was overwritten before you saved it | keep it in a third variable |
| `reverse` changes nothing | you went through the whole array, and swapped everything back | stop in the middle |
| `makes pointer from integer without a cast` | you gave a value where an address is needed | put `&` in front |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `python check.py B1b`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does `swap(int x, int y)`, without the stars, change nothing for the caller?

<details><summary>One good answer</summary>The function gets copies of the two numbers. It exchanges its copies, and they're gone when it ends. With addresses, it can go to the originals.</details>

## Stop point
✅ Good place to stop, or carry on with [B3a: printf and its placeholders](../3a_hello/README.md).

## Optional challenge
Print `numbers[10]` in a copy of the file, with and without `-fsanitize=address`. What's the difference? (Not graded.)

---
← [B1a: From Python to C](../1a_from_python/README.md) · Next: **[B3a: printf and its placeholders →](../3a_hello/README.md)**
