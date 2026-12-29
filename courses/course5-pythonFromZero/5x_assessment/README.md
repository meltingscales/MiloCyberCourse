# 5x: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5x: the assessment**

**Time:** 90–150 min, in two sessions · **Before you start:** all the lessons from 5a to [5u: Milestone: the slot machine](../5u_slots/README.md), and ideally a day or more after the last one. The two window lessons, 5v and 5w, aren't needed

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5t: the debugger marks a line. Has it already run?
   <details><summary>Answer</summary>No, it runs next.</details>
2. From 5n: how do you count things with a dictionary?
   <details><summary>Answer</summary>For each one: <code>counts[x] = counts.get(x, 0) + 1</code></details>
3. From 3f: somebody says "the passwords are safe, they're encoded". What's wrong with that?
   <details><summary>Answer</summary>Anybody can turn an encoding back. It protects nothing.</details>

## Why it matters
You started this course without a line of Python. Now you'll write a program from an empty file, and find mistakes in somebody else's. That's what scripting at work looks like, in IT and in security.

## You will be able to
- write a program from a description, without a guided part
- find and repair bugs with a method
- know which lessons to look at again

## How it works
There are four parts: two programs to write, one to repair, and 18 questions about everything from 5a to 5u, plus one from an earlier course. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

**The rules**
* Try it without the lessons first. Looking something up is fine afterwards; that's what people do at work.
* Run your programs often, with your own examples too. Use the debugger as much as you like.
* Let no AI and no other person write it for you. The point is to find out what *you* can do.

**Two versions.** Do the files that start with **`a`**, and `quiz_a.txt`. If something doesn't work out, reread the lessons that the grader names, and take the **`b`** version of that part, a day later if you can: another task, same ideas.
Each part counts as passed when either version is right, so you never have to do both.

```mermaid
flowchart LR
    A["version A"] --> Q{"right?"}
    Q -->|"yes"| D["part passed"]
    Q -->|"no"| R["reread the lessons<br>the grader names"] --> V["fix A, or do<br>version B"] --> Q
```

In words: do version A. If a part isn't right, reread the lessons that the grader names, then fix it or do version B of that part.

## Your turn
| | Version A | Version B (for a retake) |
|---|---|---|
| **1. Ask and sum up** (from an empty file) | [`a1_waiting.py`](a1_waiting.py): how long did people wait? | [`b1_printing.py`](b1_printing.py): how much was printed? |
| **2. Read a log** (four functions) | [`a2_doors.py`](a2_doors.py) with [`a2_doors.txt`](a2_doors.txt): who was refused at a door? | [`b2_backups.py`](b2_backups.py) with [`b2_backups.txt`](b2_backups.txt): which backups failed? |
| **3. Repair it** (three bugs) | [`a3_fix_passwords.py`](a3_fix_passwords.py): a password check | [`b3_fix_logins.py`](b3_fix_logins.py): a login report |
| **4. The questions** | [`quiz_a.txt`](quiz_a.txt) | [`quiz_b.txt`](quiz_b.txt) |

The full task of each program is at the top of its file. Open a terminal in this folder to run them. A good order is 4, 1, 2, 3, with a break in the middle.

Check it from the main course folder: `py check.py 5x`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| you don't know how to start part 1 | an empty file is hard for everybody | write the steps as comments first (5s). Then only the first one |
| `FileNotFoundError` in part 2 | the terminal is in another folder | `cd` into this folder |
| you only find two of the three bugs | your examples are too friendly | an empty list, a list with one thing, the longest one in front |
| the output looks right, and the grader disagrees | a space, a capital letter or a digit is different | compare the two texts in the message, letter by letter |
| the `b` files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Somebody who has never programmed asks: "What have you learned?" Explain it with one of your programs.

<details><summary>One good answer</summary>For example: this one reads a file with thousands of logins. For each line it looks who it was, and whether it worked. It counts the failures for each name, and prints the ones with too many. I've split it into small functions, so I could test each one by itself.</details>

## Stop point
🎉 **That's the whole of course5.** You can program. Go through the program from part 2 with your mentor, and explain each function. Then choose what's next in the [list of courses](../../README.md).

## Optional challenge
Take the program from part 2, and let it write its result into a file. Then let it ask for the name of the log file, with a friendly message if there's no such file. (Not graded.)

---
← [5w: Milestone: a calculator with a window](../5w_calculator/README.md) · Back to **[course5](../README.md)**
