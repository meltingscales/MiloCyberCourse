# trackC-dataStructures

[README](../../README.md) › [Courses](../README.md) › **trackC-dataStructures**

> **Later track** (see the [course list](../README.md)). It's optional, and you can start it once you've finished [course5](../course5-pythonFromZero/README.md).
> Lesson ids start with `C`: the folder `6a_dynamic_array` is lesson **C6a**. (The numbers jump from 1 to 6, because the lessons with a 6 are older: this used to be course 6. Follow the order in the table, not the numbers.)

You've used lists, dictionaries and sets. Here you find out what's inside, by building them yourself: lists that grow, chains of nodes, and search trees like those in a database.
The question behind every lesson is the same: *what happens when there's a lot more data?* So the grader doesn't only check the results. It also counts the steps.

**Before you start:** Python from [course5](../course5-pythonFromZero/README.md) (functions, lists, dictionaries, loops). The "Remember?" questions also go back to courses 0 to 3. No math beyond doubling and halving.
**Total time:** about 14–22 hours, over many sessions. It only needs Python, on Windows, macOS or Linux.

```mermaid
flowchart LR
    A["C1a, C1b<br>classes, steps"] --> D["C6a<br>dynamic array"]
    D --> T["C6b<br>tuples"]
    D --> L["C6c, C6d<br>linked lists"]
    T --> S["C6g<br>Snake"]
    L --> S
    A --> R["C1c<br>recursion"]
    L --> E["C6e, C6f<br>trees"]
    R --> E
    T --> B["C6h<br>bots"]
    S --> Z["C6i<br>assessment"]
    E --> Z
    B --> Z
```

In words: first classes and counting steps, then the array. From there, tuples and linked lists lead to Snake. Linked lists and recursion lead to the trees. The bot tournament only needs tuples, so it's a good change in between. The assessment needs them all.

## The lessons

| # | Lesson | What you learn | Time |
|---|---|---|---|
| C1a | [Your own kind of object](1a_classes/README.md) | `class`, `self`, `__init__`, and methods | 45–75 min |
| C1b | [Counting steps](1b_counting_steps/README.md) | Big-O, and searching by halving | 45–75 min |
| C6a | [The dynamic array](6a_dynamic_array/README.md) | how a list grows, and why `append` is fast | 60–100 min |
| C6b | [Tuples](6b_tuples/README.md) | unpacking, pairs as keys, cells on a grid | 35–55 min |
| C6c | [The linked list](6c_singly_linked/README.md) | nodes and links, and `yield` | 75–120 min |
| C6d | [The deque](6d_doubly_linked/README.md) | links in both directions, and removing in one step | 60–100 min |
| C6g | [Snake](6g_snake/README.md) | a project: a deque and a set work together | 75–120 min |
| C1c | [A function that calls itself](1c_recursion/README.md) | recursion, with folders in folders | 45–75 min |
| C6e | [The binary search tree](6e_bst/README.md) | search, insert and remove | 90–150 min |
| C6f | [The B-tree](6f_btree/README.md) | how a database finds a row in a billion | 120–180 min |
| C6h | [The bot tournament](6h_rps_bot/README.md) | predict what an opponent does next | 60–150 min |
| C6i | [The assessment](6i_assessment/README.md) | a class to write, one to repair, and 18 questions, in two versions | 90–150 min |

## How to work here

* **Draw first.** Boxes and arrows on paper save more time here than in any other course. Draw the list before and after, then write the code.
* **Think of the edges:** empty, one value, the first one, the last one. Most mistakes are there.
* **Run your file often:** `py linked_list.py`, after each method. Then `py check.py C6c` from the main course folder, or the whole track with `py check.py trackC`.
* If the grader says that your answer is right, but needed too many steps, that's not a trick question. It's the lesson.

**Mentor checkpoint (suggested):** after C6i, show your Snake, and explain with a drawing what one step of the snake changes.

## Want more?

* *Grokking Algorithms* by Aditya Bhargava (Manning): the same ideas with many drawings
* <https://visualgo.net/>: watch lists and trees while they work
* CS50 (Harvard, free), weeks 3 and 5: <https://cs50.harvard.edu/x/>

## Connects to

* [trackB](../trackB-C/README.md) does it one level down. A node's link is a pointer there (B1b), and the block that can't grow comes from `malloc` (B3b). Writing past its end is the buffer overflow of B3e.
* [trackG](../trackG-sql/README.md) uses databases. Their indexes are B-trees (C6f), and that's why a search in millions of rows is fast.
* [trackE](../trackE-crypto/README.md) lives from step counting: a cipher is good when trying all keys takes too many steps (C1b).
* The hash that finds a key in a dictionary (C6b) is the idea of [3f](../course3-securityFoundations/3f_encode_hash_encrypt/README.md), with another goal: speed, not safety.
* Folders in folders ([1c](../course1-terminal/1c_paths/README.md)) and names in DNS ([2d](../course2-networks/2d_dns/README.md)) are trees, like those in C6e.
* Learning what's usual and noticing what isn't (C6h) is what you do with logs in [3j](../course3-securityFoundations/3j_logs/README.md) and [course7](../course7-practicalSecurity/README.md).
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
