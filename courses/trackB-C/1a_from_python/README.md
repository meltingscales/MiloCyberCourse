# B1a: From Python to C

[README](../../../README.md) › [Courses](../../README.md) › [trackB](../README.md) › **B1a: from Python to C**

**Time:** 45–75 min · **Before you start:** course5 (Python), and this track's [Setup](../README.md#setup)

**Ready?** Does `gcc --version` print a version number in Ubuntu? If not, do the [Setup](../README.md#setup) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 0d: what is the difference between a program and a process?
   <details><summary>Answer</summary>A program is a file. A process is a program that is running.</details>
2. From 1c: what does <code>cd ..</code> do?
   <details><summary>Answer</summary>It goes to the folder above.</details>

## Why it matters
Windows, Linux, your router and Python itself are mostly written in C and its relatives. You can already program, so here you only learn what's different.

## You will be able to
- turn C code into a program, and start it
- write a function, an `if` and a loop in C
- read what `gcc` complains about

## New words
- **[compiler](../../course0-computerFoundations/GLOSSARY.md#compiler)**: a program that translates source code into a program the computer can run.
- **[data type](../../course0-computerFoundations/GLOSSARY.md#data-type)**: what kind of value a variable holds, such as a whole number.

## The idea

**1. Translate first, then run.** Python reads your file line by line while it runs. C is translated once, by a [compiler](../../course0-computerFoundations/GLOSSARY.md#compiler) called `gcc`. The result is a new file, and that's the program:

```mermaid
flowchart LR
    S["demo.c<br>you write this"] -->|"gcc translates"| P["demo<br>machine code"] -->|"./demo starts it"| O["output"]
    S -.->|"a mistake"| E["error, with<br>file and line"]
```

In words: you write `demo.c`, `gcc` makes the program `demo`, and `./demo` starts it. After every change you have to compile again, or you start the old program. If `gcc` finds a mistake, it shows the file and the line.

**2. Every variable has a type.** You write it once, in front of the name: `int` is a whole number, `double` has a decimal point, `char` is one character. An `int` stays an `int`: `7 / 2` is `3`, because there's no room for the .5. What's left over is `7 % 2`, and that's `1`. (Python writes the first one as `7 // 2`.)

**3. The same ideas, with other signs:**

| Python | C |
|---|---|
| `count = 0` | `int count = 0;` |
| `if n > 3:` | `if (n > 3) {` ... `}` |
| `elif` / `else:` | `} else if (...) {` / `} else {` |
| `while n > 0:` | `while (n > 0) {` ... `}` |
| `for i in range(5):` | `for (int i = 0; i < 5; i++) {` ... `}` |
| `and`, `or`, `not` | `&&`, `\|\|`, `!` |
| `# comment` | `/* comment */` |

A line ends with `;`, and a block stands in `{ }`. The spaces in front are only for people, but please use them.
The `for` has three parts: where to start, how long to go on, and what to do after each round. `i++` is short for `i = i + 1`.

**4. A function says what it gets and what it gives back:**

```c
int add(int a, int b) {
    return a + b;
}
```

In words: `add` gets two ints and returns an int. `void` means "nothing". A function has to stand above the place that uses it. The program starts in the function `main`, and its `return 0` means "it went well".
`#include <stdio.h>` at the top is like `import`: it brings `printf`, which prints. `%d` in the text is the place for an int, and `\n` is a new line.

## Demo

**Where:** Ubuntu, in this lesson's folder. **Goal:** compile and run. Read [`demo.c`](demo.c) first: what will it print?

```bash
cd ~/course/courses/trackB-C/1a_from_python
gcc -Wall -std=c11 demo.c -o demo
./demo
```

`-Wall` turns the warnings on, `-std=c11` picks the version of C, and `-o demo` is the name of the program.

**You should see** four lines with odd and even, `total: 10`, and `100 can be halved 6 times`. Now take one `;` away, save, and compile again. Look at the message, then put it back.

## More examples

Each of these is a whole program. Copy it into a file `try.c`, compile it with `gcc -Wall -std=c11 try.c -o try`, and start it with `./try`. Or just read.

**1. Divide, and keep what's left over.** `/` and `%` are a team:

```c
#include <stdio.h>

int main(void) {
    int minutes = 135;
    printf("%d hours\n", minutes / 60);
    printf("%d minutes\n", minutes % 60);
    return 0;
}
```

```text
2 hours
15 minutes
```

**2. A percentage that's always 0.** 3 of 8 tickets are done. How many percent is that?

```c
#include <stdio.h>

int main(void) {
    int done = 3;
    int all = 8;
    printf("%d\n", done / all * 100);
    printf("%d\n", done * 100 / all);
    return 0;
}
```

```text
0
37
```

C calculates from left to right. In the first line, `3 / 8` is 0, because there's no room for the .375. And 0 times 100 stays 0. Multiply first, and then divide. (37.5 loses its .5 too, but that doesn't hurt as much.)

**3. One `=` instead of two.** In Python, that's a syntax error. In C, it compiles:

```c
#include <stdio.h>

int main(void) {
    int failed = 5;
    if (failed = 0) {
        printf("no failed logins\n");
    }
    printf("failed: %d\n", failed);
    return 0;
}
```

```text
failed: 0
```

`failed = 0` *writes* 0 into the variable, and then the `if` sees a 0, so "no". The 5 is lost. With `-Wall`, `gcc` warns you: `suggest parentheses around assignment used as truth value`. So read warnings, too, and not only errors. The repair is `failed == 0`.

**4. Now you.** What does this loop print?

```c
for (int i = 10; i > 0; i = i - 3) {
    printf("%d ", i);
}
```

<details><summary>Answer</summary>

<code>10 7 4 1</code>. After the 1, <code>i</code> becomes -2. That isn't bigger than 0 any more, so the loop ends. The third part of a <code>for</code> doesn't have to be <code>i++</code>.

</details>

## Your turn

Finish [`pins.c`](pins.c). It says which PINs are strong. The task is at the top of the file, and there are three places with `FILLMEIN`:

1. `digit_sum`: a `while` loop. Try 4829 on paper first: what are `4829 % 10` and `4829 / 10`?
2. `is_strong`: an `if` that calls `digit_sum`.
3. `main`: a `for` loop that prints one line for each PIN.

```bash
gcc -Wall -std=c11 pins.c -o pins && ./pins 4828 4830
```

`&&` runs the program only if it compiled. Then check, from the main folder: `cd ~/course`, and `python check.py B1a`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `expected ';' before ...` | a `;` is missing | look at the end of the line *above* the one it names |
| `'x' undeclared` | the variable has no type yet, or a typo in its name | write `int x = 0;` before you use it |
| nothing changes after your fix | you started the old program | save, compile again, then run |
| `gcc: error: pins.c: No such file or directory` | wrong folder | `cd ~/course/courses/trackB-C/1a_from_python` |
| `The grader (pytest) isn't installed for this Python` | this Ubuntu window doesn't use the course's tools yet | `cd ~/course`, then `source .venv/bin/activate` |
| the program never ends | the loop never gets to its end | Ctrl+C, then check what changes in each round |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `python check.py B1a`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What does a compiler do for you that Python doesn't?

<details><summary>One good answer</summary>It checks the whole program before anything runs, and it finds missing variables and many wrong types. The result is a program that runs without the compiler, and fast.</details>

## Stop point
✅ Good place to stop, or carry on with [B1b: arrays and addresses](../1b_addresses/README.md).

## Optional challenge
Print only the strong PINs, and count them at the end. How many 4-digit PINs are strong? (On a copy of the file.) (Not graded.)

---
← [trackB](../README.md) · Next: **[B1b: arrays and addresses →](../1b_addresses/README.md)**
