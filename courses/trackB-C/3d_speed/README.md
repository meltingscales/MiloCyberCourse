# B3d: Speed: sorting a million numbers

[README](../../../README.md) › [Courses](../../README.md) › [trackB](../README.md) › **B3d: speed: sorting a million numbers**

**Time:** 40–70 min · **Before you start:** [B3b: malloc and free](../3b_alloc/README.md)

**Ready?** Can you explain `*p` in one sentence? If not, reread [B1b](../1b_addresses/README.md), part 2.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From B3b: what does <code>malloc</code> give you when there is no memory left?
   <details><summary>Answer</summary><code>NULL</code></details>
2. From B1a: what does <code>17 % 5</code> give?
   <details><summary>Answer</summary>2: what's left over.</details>
3. From 3g: why are password hashes made slow on purpose?
   <details><summary>Answer</summary>So that an attacker can only try a few guesses per second, and not billions.</details>

## Why it matters
Trying passwords, compressing video, training an AI: when something runs a billion times, every small step counts. That's when people use C.

## You will be able to
- give a function to another function
- use `qsort` with your own order
- explain why C is faster than Python

## New words
- **[function pointer](../../course0-computerFoundations/GLOSSARY.md#function-pointer)**: the address of a function, so that another function can call it.

## The idea

**1. A function that sorts everything.** `qsort` comes with C. It can sort numbers, letters or anything else, because you tell it how to compare two of them:

```c
qsort(ages, 5, sizeof ages[0], compare);
```

In words: sort `ages`, it has 5 values, each of this size, and `compare` knows the order. The name of a function without `( )` is its address, so it's a [function pointer](../../course0-computerFoundations/GLOSSARY.md#function-pointer). You know this from Python: `sorted(words, key=len)`.

```mermaid
sequenceDiagram
    participant Q as qsort
    participant C as your compare
    Q->>C: which comes first: 31 or 8?
    C-->>Q: 8 (a positive number)
    Q->>C: which comes first: 8 or 25?
    C-->>Q: 8 (a negative number)
    Note over Q: moves them, and asks again
```

In words: `qsort` does the moving, and calls your function each time it has to know which of two comes first.

**2. The compare function** gets two addresses, and its answer is a number:

| `compare(a, b)` returns | It means |
|---|---|
| a negative number | `a` comes first |
| 0 | they're equal |
| a positive number | `b` comes first |

`qsort` doesn't know what it sorts, so the addresses are `const void *`: "the address of something". You have to say what it is. For letters, `*(const char *)a` means: take `a` as the address of a char, and get that char. `const` is a promise that you only read.

Don't answer with `x - y` for ints. It's short, but with a very big and a very negative number the result doesn't fit into an int. Compare with `<` and `>`.

**3. Why is C fast?** In Python, a number is a small object, and for each `+` Python first looks up what kind of thing it is. In C, that was decided when you compiled. What's left are a few [machine code](../../course0-computerFoundations/GLOSSARY.md#machine-code) instructions. `-O2` tells `gcc` to make them even better.

**4. Big sums need care.** An int has 32 bits, so it ends at about 2 billion. `unsigned long long` has 64 bits. If you only need the remainder of a big sum, take `%` in every round: the result is the same, and the sum stays small.

## Demo

**Where:** Ubuntu, in this lesson's folder. **Goal:** one sort, two orders. [`demo.c`](demo.c) sorts the letters of a word.

```bash
cd ~/course/courses/trackB-C/3d_speed
gcc -Wall -std=c11 demo.c -o demo && ./demo
```

**You should see** `aefillrw`, then `wrllifea`. The second function only calls the first one, with `a` and `b` swapped.

## More examples

Four short looks at comparing and at big numbers. Go on to the exercise if you'd rather write code.

**1. Which answer does compare give?** Here's the function `by_letter` of the demo, by hand:

| `a` | `b` | is `a` smaller? | is `a` bigger? | it returns | so `qsort` puts first |
|---|---|---|---|---|---|
| `m` | `t` | yes | no | -1 | `m` |
| `t` | `m` | no | yes | 1 | `m` |
| `k` | `k` | no | no | 0 | it doesn't matter |

The first two rows ask about the same pair, only the other way round, and both times `m` comes first. A compare function has to fit together like this. If it says "a comes first" in both rows, `qsort` gets lost.

**2. Why `x - y` is a trap.** With small numbers it seems to work: 3 - 8 is -5, so 3 comes first. Now take two big ones: x is 2,000,000,000 and y is -2,000,000,000. The answer has to be positive, because x is bigger. On paper, x - y is 4,000,000,000. But an int ends at 2,147,483,647, so it doesn't fit. On most PCs, what's left is -294,967,296. That's negative, so `qsort` thinks that x is the smaller one.

**3. The remainder, in every round or at the end.** Both give the same:

```c
#include <stdio.h>

int main(void) {
    int parts[3] = {870, 465, 998};
    int at_the_end = 0;
    int each_round = 0;
    for (int i = 0; i < 3; i++) {
        at_the_end = at_the_end + parts[i];
        each_round = (each_round + parts[i]) % 100;
        printf("%d %d\n", at_the_end, each_round);
    }
    printf("%d\n", at_the_end % 100);
    return 0;
}
```

```text
870 70
1335 35
2333 33
33
```

The left column grows and grows. The right one never needs more than two digits, however many numbers come.

**4. Now you.** `word` is `"notebook"`, with 8 letters, and `by_letter` is the function of the demo. What's in `word` after this line?

```c
qsort(word, 4, sizeof word[0], by_letter);
```

<details><summary>Answer</summary>

<code>enotbook</code>. The second value says how many things there are, and here it's only 4. So <code>qsort</code> sorts <code>note</code> to <code>enot</code>, and doesn't touch the rest. If a sorted list is "nearly" right, look at this number.

</details>

## Your turn

[`sort.py`](sort.py) is finished. It makes a million numbers, sorts them, and prints one line. Finish [`sort.c`](sort.c), so that it prints the same line: a compare function for ints, the call of `qsort`, and the checksum with the `printf`. (`%llu` is the placeholder for an `unsigned long long`.)

```bash
gcc -O2 -Wall -std=c11 sort.c -o sort
time ./sort 1000000
time python3 sort.py 1000000
time python3 sort.py 1000000 --pure
```

`time` shows how long a command took: look at `real`. `--pure` sorts with a loop in Python. Without it, Python uses its built-in sort, and that one is written in C.

On our PC it took 0.1, 0.5 and 2.1 seconds. Write yours down. Then `cd ~/course`, and `python check.py B3d`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the checksum is wrong, the rest is right | `(i + 1) * a[i]` was calculated as an int, and didn't fit | make it bigger first: `(unsigned long long)(i + 1) * a[i]` |
| the numbers aren't sorted | your compare function returns only 0 and 1 | it needs all three cases |
| `passing argument 4 of 'qsort' from incompatible pointer type` | the first line of your function is different | `int compare_ints(const void *a, const void *b)` |
| min and max are swapped | your order is backwards | when `x` is smaller than `y`, return a negative number |

If you've been at this for more than 140 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `python check.py B3d`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Python's built-in sort is nearly as fast as C. How is that possible?

<details><summary>One good answer</summary>Python's built-in sort is itself written in C. Python is slow when your own loop runs in Python. That's why fast Python libraries do the heavy work in C.</details>

## Stop point
✅ Good place to stop, or carry on with [B3e: why C is dangerous: two holes, used and fixed](../3e_dangerous/README.md).

## Optional challenge
Compile `sort.c` with `-O0` instead of `-O2`, and compare the times. (Not graded.)

---
← [B3c: copying text, and the byte that ends it](../3c_memcpy/README.md) · Next: **[B3e: why C is dangerous: two holes, used and fixed →](../3e_dangerous/README.md)**
