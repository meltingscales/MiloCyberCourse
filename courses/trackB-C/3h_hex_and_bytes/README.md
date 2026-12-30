# B3h: hex and bytes

[README](../../../README.md) › [Courses](../../README.md) › [trackB](../README.md) › **B3h: hex and bytes**

**Time:** 30–45 min · **Before you start:** [B3a: printf and its placeholders](../3a_hello/README.md)

**Ready?** Can you print a number in hex with `printf("%x", n)`? If not, reread [B3a](../3a_hello/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From B3a: which placeholder shows a number in hex?
   <details><summary>Answer</summary><code>%x</code> (or <code>%X</code> for capital letters). <code>%02x</code> pads it to at least two digits with a zero.</details>
2. From B1b: what does <code>&amp;n</code> give you?
   <details><summary>Answer</summary>The address of <code>n</code>: where it lives in memory.</details>
3. From 3f: is writing a number in hex a kind of encryption?
   <details><summary>Answer</summary>No. Hex is an <em>encoding</em>: just another way to write the same value, with no key and nothing hidden. Anyone can read it back.</details>

## Why it matters
Memory is bytes, and bytes are written in hex. To read a crash dump, a packet capture, or a file's raw contents, you have to see a number as its bytes. The next lessons, and real exploit write-ups, all speak in hex and bytes.

## You will be able to
- read and write a number in hex, and say how many bytes it is
- split a whole number into its four bytes in memory order
- explain why the bytes come out "backwards" ([little-endian](../../course0-computerFoundations/GLOSSARY.md#little-endian))

## New words
- **[hexadecimal (hex)](../../course0-computerFoundations/GLOSSARY.md#hexadecimal-hex)**: numbers with 16 digits, 0–9 then a–f. One hex digit is four bits, so two hex digits are exactly one byte.
- **[little-endian](../../course0-computerFoundations/GLOSSARY.md#little-endian)**: storing a number's smallest byte first. PCs and phones do it this way.

## The idea

**1. Two hex digits are one byte.** A [byte](../../course0-computerFoundations/GLOSSARY.md#byte) holds a number from 0 to 255. In [hex](../../course0-computerFoundations/GLOSSARY.md#hexadecimal-hex) that is `00` to `ff`: always one or two digits, never more. So you can read any byte off at a glance: `ff` is 255, `0a` is 10, `80` is 128. When a value needs more than one byte, you just line the pairs up: `0x1bb` is one and a half bytes, which we write padded as `01 bb`.

**2. An `int` is four bytes.** A whole number in C takes four bytes of memory, so it can hold values up to about two billion. Written in hex with all eight digits, `443` is `0x000001bb`. That is four byte-pairs: `00 00 01 bb`.

**3. The bytes lie backwards: little-endian.** Here is the surprise. If you look at those four bytes *in memory*, lowest address first, your PC stores the smallest byte first:

![The number 0x11223344 is written 11 22 33 44, but in memory the lowest byte 44 comes first, then 33, 22, 11](bytes.svg)

In words: the number `0x11223344` sits in memory as `44 33 22 11`. Each byte keeps its own two digits (`44` stays `44`); only the *order* of the bytes is flipped. This is called [little-endian](../../course0-computerFoundations/GLOSSARY.md#little-endian). A small number like `5` is `05 00 00 00`: the `05` first, then three zero bytes. This is the same picture as B3e's "numbers lie backwards", now on its own.

**4. Reading the bytes yourself.** To see the bytes of a number `n`, take its address and read it one byte at a time:

```c
unsigned char *b = (unsigned char *)&n;   /* b[0] is the lowest byte */
```

`&n` is the address of `n` (that is B1b). `(unsigned char *)` means "read single bytes there". Then `b[0]`, `b[1]`, `b[2]`, `b[3]` are the four bytes, lowest first. An `unsigned char` is one byte as a number from 0 to 255, which is just what you want to print with `%02x`.

## Demo

**Where:** Ubuntu, in this lesson's folder. **Goal:** see hex, then see bytes. Read [`demo.c`](demo.c), write down what you expect, then:

```bash
cd ~/course/courses/trackB-C/3h_hex_and_bytes
gcc -Wall -std=c11 demo.c -o demo && ./demo
```

**You should see** a small table (10 is `a`, 171 is `ab`, 4096 is `1000`), and then the four bytes of `1000`:

```
decimal  hex   two digits
     10  a     0a
    171  ab    ab
   4096  1000  1000
the four bytes of 1000 (0x3e8): e8 03 00 00
```

Notice `4096` is `1000` in hex even with `%02x`: the `2` is a *minimum* width, so a longer number is never cut off. And `1000` in memory is `e8 03 00 00` — the small end (`e8`) first. To start over: edit, save, compile again.

## More examples

A few bytes of other numbers. Optional, as always.

**1. The smallest numbers.** `2` is a single byte of value 2, and three zero bytes:

```c
#include <stdio.h>

int main(void) {
    int n = 2;
    unsigned char *b = (unsigned char *)&n;
    printf("%02x %02x %02x %02x\n", b[0], b[1], b[2], b[3]);
    return 0;
}
```

```text
02 00 00 00
```

**2. Two bytes busy.** `258` is `0x0102`: one `02` and one `01`, then zeros. In memory the `02` comes first:

```c
#include <stdio.h>

int main(void) {
    int n = 258;
    unsigned char *b = (unsigned char *)&n;
    printf("%02x %02x %02x %02x\n", b[0], b[1], b[2], b[3]);
    return 0;
}
```

```text
02 01 00 00
```

**3. A negative number.** `-256` fills the high bytes with `ff` (that's two's complement, from trackA if you did it). The order is still smallest-first:

```c
#include <stdio.h>

int main(void) {
    int n = -256;
    unsigned char *b = (unsigned char *)&n;
    printf("%02x %02x %02x %02x\n", b[0], b[1], b[2], b[3]);
    return 0;
}
```

```text
00 ff ff ff
```

**4. Now you.** An `int` has the value `0x0502`. Write its four bytes in memory order, in hex. (The answer is NOT `05 02 00 00`.)

<details><summary>Answer</summary>

`02 05 00 00`. The whole number is `0x00000502`, so its bytes are `00 00 05 02`; in memory the lowest byte comes first, which flips them to `02 05 00 00`. The two zero bytes end up last.

</details>

## Predict
Open [`quiz.txt`](quiz.txt) and answer the first two questions: *what are the bytes?* Write down your guess before you run anything.

## Your turn
Fill in the two functions in [`hex_bytes.c`](hex_bytes.c). The program prints one line per number it is given. For `443` the line is exactly:

```
443: 0x000001bb  bytes bb 01 00 00  (low bb, high 00)
```

The exact format is in the file's comment. Build and try it:

```bash
gcc -Wall -std=c11 hex_bytes.c -o hex_bytes && ./hex_bytes 443 0 255
```

Then `cd ~/course`, and `python check.py B3h`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `warning: cast ... different size` | you cast `n` itself, not its address | you want `(unsigned char *)&n`, a pointer to the bytes |
| the bytes come out `00 00 01 bb` | you printed the number, not its memory | read `b[0]` first, then `b[1]`, `b[2]`, `b[3]` |
| an extra space at the end of the bytes | you print a space after the last byte too | print the space only *between* bytes (not after byte 3) |
| `low 00` for 443 | you read byte 3 as the low byte | byte 0 is the lowest, byte 3 the highest |
| `can't open file 'hex_bytes.c'` | wrong folder | `cd` into this lesson's folder first |

If you've been at this for more than 90 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the rest of [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `python check.py B3h`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Your friend says: "I stored `5` in memory, but the bytes read `05 00 00 00`. Did something go wrong?"

<details><summary>One good answer</summary>Nothing went wrong. An int is four bytes, so `5` is `05` and three zero bytes. And your PC is little-endian, so it keeps the smallest byte first: `05 00 00 00`. The value is still exactly 5.</details>

## Stop point
✅ Good place to stop, or carry on with [B3d: speed](../3d_speed/README.md) or [B3e: why C is dangerous](../3e_dangerous/README.md) — B3h gives you the bytes that B3e's payload needs.

## Optional challenge
Change `main` so it also prints the bytes of a `short` (two bytes) and a `long` (eight bytes). How many bytes does each one have on your machine? (Not graded.)

---
← [B3c: copying text](../3c_memcpy/README.md) · Next: **[B3d: speed →](../3d_speed/README.md)**
