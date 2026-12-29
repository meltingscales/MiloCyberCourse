# B3a: printf and its placeholders

[README](../../../README.md) › [Courses](../../README.md) › [trackB](../README.md) › **B3a: printf and its placeholders**

**Time:** 20–35 min · **Before you start:** [B1b: arrays and addresses](../1b_addresses/README.md)

**Ready?** Can you compile a file and start the program? If not, do the demo of [B1a](../1a_from_python/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From B1b: what does <code>&amp;x</code> give you?
   <details><summary>Answer</summary>The address of x.</details>
2. From B1a: what do you have to do after each change in a .c file?
   <details><summary>Answer</summary>Compile it again.</details>
3. From 3b: what is the difference between a vulnerability and an exploit?
   <details><summary>Answer</summary>The vulnerability is the weak spot. The exploit is what uses it.</details>

## Why it matters
`printf` is how a C program talks to you, and your first tool for finding bugs. Used carelessly, it's also a hole: attackers have read passwords out of memory with it.

## You will be able to
- print every kind of value
- line numbers up, and show them in hex
- say why a user's text never comes first in `printf`

## New words
- **[placeholder](../../course0-computerFoundations/GLOSSARY.md#placeholder)**: a sign like `%d` in a text, which is replaced by a value.

## The idea

**1. A text with gaps.** The first thing you give to `printf` is a text. Each `%` in it is a [placeholder](../../course0-computerFoundations/GLOSSARY.md#placeholder), and the values stand behind the text, in the same order:

![printf with %s and %d. The value user goes into %s, and tries goes into %d](printf.svg)

In words: the first value fills the first gap, and the second one the second gap. It's Python's `f"{user}: {tries}"`, but the gaps and the values are apart.

**2. The placeholder has to fit the type:**

| Placeholder | For | Example | Prints |
|---|---|---|---|
| `%d` | a whole number | `printf("%d", 7)` | `7` |
| `%f`, `%.1f` | a decimal number; `.1` is one digit after the point | `printf("%.1f", 0.84)` | `0.8` |
| `%c` | one character | `printf("%c", 'x')` | `x` |
| `%s` | a string | `printf("%s", "root")` | `root` |
| `%x`, `%X` | a whole number in [hex](../../course0-computerFoundations/GLOSSARY.md#hexadecimal-hex), with small or big letters | `printf("%x", 171)` | `ab` |
| `%%` | the sign % itself | `printf("50%%")` | `50%` |

In C, `'x'` with single quotes is one character, and `"x"` with double quotes is a string.

**3. A number in front is the width.** `%6d` takes at least 6 places, filled with spaces on the left. `%06d` fills them with zeros. That's how columns line up.

**4. Never put a user's text first.** `printf(name)` works, until somebody types `%x %x %x` as a name. Then `printf` finds placeholders, but no values, and prints what it finds in memory. This hole is called a *format string vulnerability*. The fix: `printf("%s", name)`. Then the user's text is a value, and not a pattern.

## Demo

**Where:** Ubuntu, in this lesson's folder. **Goal:** one of each kind. Read [`demo.c`](demo.c), write down what you expect, then:

```bash
cd ~/course/courses/trackB-C/3a_hello
gcc -Wall -std=c11 demo.c -o demo && ./demo
```

**You should see** five lines. In the second one, the same number stands three times, with different widths. In the fourth one, the drive letter `C` also has a number: letters are numbers, and the placeholder decides how you see them.

## More examples

A few more placeholders at work. Optional, as always.

**1. A list with columns.** Numbers line up on the right when they all have the same width:

```c
#include <stdio.h>

int main(void) {
    printf("%6d  %s\n", 80, "notes.txt");
    printf("%6d  %s\n", 15300, "photo.jpg");
    printf("%6d  %s\n", 7, "todo.txt");
    return 0;
}
```

```text
    80  notes.txt
 15300  photo.jpg
     7  todo.txt
```

**2. What if the width is too small?** Nothing is cut off:

```c
#include <stdio.h>

int main(void) {
    printf("[%3d]\n", 5);
    printf("[%3d]\n", 12345);
    return 0;
}
```

```text
[  5]
[12345]
```

The number takes the room it needs, and the columns behind it move. So a width can spoil how your table looks, but never the number in it.

**3. A network address, two digits each.** Every network card has a number of 6 bytes, and it's written in hex. `%02x` means: hex, at least 2 places, filled up with a zero. Here are three of them:

```c
#include <stdio.h>

int main(void) {
    printf("%x:%x:%x\n", 10, 200, 5);
    printf("%02x:%02x:%02x\n", 10, 200, 5);
    return 0;
}
```

```text
a:c8:5
0a:c8:05
```

In the first line, the pieces have different lengths. If you search a log for `0a:c8:05`, you won't find it.

**4. Now you.** This compiles, and `gcc` complains with a warning. What's the mistake? (What it prints is different on each computer, so don't guess that.)

```c
const char *user = "ada";
int tries = 3;
printf("%s has %d tries left\n", tries, user);
```

<details><summary>Answer</summary>

The two values are in the wrong order. The first gap is <code>%s</code>, so it needs a string, but it gets the number 3. <code>printf</code> then takes the 3 for an address, and tries to read a text there. Most likely the program crashes. The placeholders are filled from left to right: <code>user, tries</code>.

</details>

## Your turn

Finish [`hello.c`](hello.c). It has to print nine lines, exactly as they stand at the top of the file, and the first one is done. Use the variables, and don't type `42` into a text: the grader looks for that.

```bash
gcc -Wall -std=c11 hello.c -o hello && ./hello
```

Then `cd ~/course`, and `python check.py B3a`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `format '%d' expects argument of type 'int'` | placeholder and value don't fit | look the type up in the table |
| the output is all in one line | `\n` is missing | put `\n` at the end of each text |
| `missing terminating " character` | a quote is missing | each text stands between two `"` |
| a strange number instead of yours | there are more placeholders than values | count both |

If you've been at this for more than 70 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `python check.py B3a`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why is `printf(name)` a hole, and `printf("%s", name)` isn't?

<details><summary>One good answer</summary>In the first one, the user's text is the pattern. A % in it makes printf look for values that nobody gave, so it shows memory. In the second one, the pattern is mine, and the user's text is only a value that gets printed.</details>

## Stop point
✅ Good place to stop, or carry on with [B3b: asking for memory: malloc and free](../3b_alloc/README.md).

## Optional challenge
Print the numbers 1 to 16 in three columns that line up: decimal, hex, and hex with two digits. (Not graded.)

---
← [B1b: arrays and addresses](../1b_addresses/README.md) · Next: **[B3b: asking for memory: malloc and free →](../3b_alloc/README.md)**
