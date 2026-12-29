# B3f: Structs: values that belong together

[README](../../../README.md) › [Courses](../../README.md) › [trackB](../README.md) › **B3f: structs: values that belong together**

**Time:** 40–70 min · **Before you start:** [B3c: copying text](../3c_memcpy/README.md)

**Ready?** Which function copies a text safely into a buffer? If you don't know, look at the table in [B3c](../3c_memcpy/README.md).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From B3c: how many letters fit into <code>char name[8]</code>?
   <details><summary>Answer</summary>7, and the \0.</details>
2. From B1b: what does a function get when you give it a variable?
   <details><summary>Answer</summary>A copy of its value.</details>
3. From 3a: what do the three letters of CIA stand for?
   <details><summary>Answer</summary>Confidentiality, integrity and availability.</details>

## Why it matters
A network packet, a user account, the header of a picture: programs keep them all as structs. If you can read a struct, you can read unknown files and packets byte by byte.

## You will be able to
- put values together in a struct
- choose between `.` and `->`
- give a struct to a function without copying it

## New words
- **[struct](../../course0-computerFoundations/GLOSSARY.md#struct)**: several values under one name, next to each other in memory.

## The idea

**1. A form with fields.** A [struct](../../course0-computerFoundations/GLOSSARY.md#struct) is like a form: it has fields with names, and each has its own type. You describe the form once, then you fill in as many as you want:

```c
struct Packet {
    int id;
    int size;
    char kind[8];
};

struct Packet p;
p.size = 60;        /* a dot, then the name of the field */
```

![16 bytes in a row: id with 4, size with 4, and kind with 8. A pointer holds the address of the first byte](struct.svg)

In words: the fields lie in memory in the order in which you wrote them, 4 + 4 + 8 bytes. That's why a text that's too long hits the next field, as in B3e. (Sometimes the compiler leaves a small gap between fields. `sizeof` always tells you the real size.)

You know this from Python: a class with only `__init__`, or a dictionary with fixed keys. Classes grew out of structs.

**2. A struct is a value.** `struct Packet b = a;` copies all fields. If you change `b`, `a` stays the same. A function can also return a whole struct.

**3. A pointer to a struct.** Copying a big struct costs time, and changes to the copy are lost. So functions often get its address. Then you reach a field with an arrow:

| You have | You write |
|---|---|
| the struct itself, `struct Packet p` | `p.size` |
| its address, `struct Packet *p` | `p->size` |

In words: `p->size` means "go to the address, and take the field `size` there". It's short for `(*p).size`. If the function only reads, write `const struct Packet *p`: a promise that the compiler checks.

**4. Many of them** are an array: `struct Packet all[20];`. Then `all[3].size` is the size of the fourth one, and `&all[3]` is its address.

## Demo

**Where:** Ubuntu, in this lesson's folder. **Goal:** a copy, and an address. In [`demo.c`](demo.c), the function `grow` gets the address of a packet. What happens to the copy?

```bash
cd ~/course/courses/trackB-C/3f_structs
gcc -Wall -std=c11 demo.c -o demo && ./demo
```

**You should see** `first: 160 bytes, copy: 60 bytes`, then a size of 16, and at the end `kind: broadca`. The word was too long for 8 bytes, so `snprintf` cut it off, and kept a place for the `\0`.

## More examples

More forms with fields. If you're in a hurry, look at the second one: it's the most common mistake.

**1. Fill in all fields at once.** With `{ }`, the values go into the fields in their order:

```c
#include <stdio.h>

struct Door {
    int number;
    char open;
};

int main(void) {
    struct Door front = {12, 'n'};
    front.open = 'y';
    printf("door %d, open: %c\n", front.number, front.open);
    return 0;
}
```

```text
door 12, open: y
```

**2. The function changed only its copy.** Two functions that should open a door:

```c
#include <stdio.h>

struct Door {
    int number;
    char open;
};

void open_copy(struct Door d) {
    d.open = 'y';
}

void open_door(struct Door *d) {
    d->open = 'y';
}

int main(void) {
    struct Door cellar = {3, 'n'};
    open_copy(cellar);
    printf("%c\n", cellar.open);
    open_door(&cellar);
    printf("%c\n", cellar.open);
    return 0;
}
```

```text
n
y
```

The first one gets a copy of the whole struct, opens that, and throws it away. This is B1b again. The compiler doesn't complain.

**3. A gap between the fields.** One char and one int, so 5 bytes?

```c
#include <stdio.h>

struct Reading {
    char sensor;
    int value;
};

int main(void) {
    printf("%zu bytes\n", sizeof(struct Reading));
    return 0;
}
```

```text
8 bytes
```

PCs like it when an int starts at an address that you can divide by 4. So the compiler leaves 3 bytes free behind `sensor`. Nobody cleans them, so old data can be in there. If a program sends the whole struct over the network, these bytes go along. Real programs have leaked secrets like this.

**4. Now you.** What's in the three doors after this?

```c
struct Door hall[3] = {{1, 'n'}, {2, 'n'}, {3, 'n'}};
struct Door *d = &hall[2];
d->open = 'y';
hall[0] = hall[2];
```

<details><summary>Answer</summary>

The third door is <code>{3, 'y'}</code>, because <code>d</code> is its address. Then the first one becomes a copy of it, with all its fields: also <code>{3, 'y'}</code>, so there's no door number 1 any more. The second one is still <code>{2, 'n'}</code>.

</details>

## Your turn

Finish [`student.c`](student.c). `main` is done, but it doesn't compile, because the pieces that it uses are missing: the struct, and three functions. Write them one by one, in the order of the comments. Leave the line with `FILLMEIN` until a piece is done, then delete it.

```bash
gcc -Wall -std=c11 student.c -o student && ./student
```

Then `cd ~/course`, and `python check.py B3f`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `'...' is a pointer; did you mean to use '->'?` | you used a dot on an address | write `s->id` |
| `expected ';' ...` right behind the struct | the `;` after the last `}` is missing | a struct ends with `};` |
| `assignment to expression with array type` | you tried to fill a text with `=` | copy it with `snprintf` |
| `storage size of ... isn't known` | the struct has another name, or stands too far down | `struct Student`, above the functions |
| the average is a whole number | you divided two ints | add up in a `float` |

If you've been at this for more than 140 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `python check.py B3f`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

When do you give a function the struct, and when its address?

<details><summary>One good answer</summary>The address, when the function should change the struct, or when the struct is big. The struct itself, when it's small and the function should work on its own copy.</details>

## Stop point
✅ Good place to stop, or carry on with [B3g: the assessment](../3g_assessment/README.md).

## Optional challenge
Add a function `raise(struct Student *s, float points)` that never goes above 100. Call it for one student in a copy of the file. (Not graded.)

---
← [B3e: why C is dangerous: two holes, used and fixed](../3e_dangerous/README.md) · Next: **[B3g: the assessment →](../3g_assessment/README.md)**
