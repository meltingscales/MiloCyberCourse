# C6i: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [trackC](../README.md) › **C6i: the assessment**

**Time:** 90–150 min, in one or two sessions · **Before you start:** all the lessons from [C1a](../1a_classes/README.md) to [C6h](../6h_rps_bot/README.md), and ideally a day or more after the last one

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From C6f: a node is full, and a new key has to go in. What happens to the middle key?
   <details><summary>Answer</summary>It moves up into the parent, and the node becomes two.</details>
2. From C6d: <code>node.prev</code> is <code>None</code>. What do you know about this node?
   <details><summary>Answer</summary>It's the head: nobody is before it.</details>
3. From C1b: a sorted list is searched by halving. When do you stop, if the name isn't there?
   <details><summary>Answer</summary>When low is bigger than high: there's no place left where it could be.</details>

## Why it matters
You've built each structure once, with a page next to it. Here nobody tells you which one you need. And you repair a program that looks right, which is a large part of the work with real code.

## You will be able to
- choose and build a structure from a description
- find mistakes that only show up with some data, or only with a lot of data
- know which lessons to look at again

## How it works

There are three parts: one class to write, one to repair, and 18 questions about everything from C1a to C6h, plus one from an earlier course. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

**The rules**
* Try it without the lessons first. Looking something up is fine afterwards; that's what people do at work.
* The grader counts steps, as in the lessons. A right answer that reads everything isn't enough.

**Two versions.** Do the files that start with **`a`** and `quiz_a.txt`. If something doesn't work out, reread the lessons the grader names, and take the **`b`** version of that part, a day later if you can: another task, same ideas.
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
| **1. Write it** | [`a1_history.py`](a1_history.py): Back and Forward in a browser | [`b1_playlist.py`](b1_playlist.py): Next, Previous and Remove in a playlist |
| **2. Repair it** (four bugs) | [`a2_fix_names.py`](a2_fix_names.py): a search tree of user names | [`b2_fix_ports.py`](b2_fix_ports.py): a sorted array of ports |
| **3. The questions** | [`quiz_a.txt`](quiz_a.txt) | [`quiz_b.txt`](quiz_b.txt) |

The full task is at the top of each file. Draw part 1 before you write it. In part 2, all examples in the file look right. So make your own: an empty one, one with a single value, the same value twice, and a big one.

```powershell
cd courses\trackC-dataStructures\6i_assessment
py a1_history.py
```

Then go back with `cd ..\..\..`, and check: `py check.py C6i`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "I only find two of the four bugs" | your tests are too friendly | compare each method with its description at the top, line by line. Each bug is in another method |
| "the answer is right, but it needed ... steps" | something walks through all the nodes, or copies too often | keep what you need in `self`, for example the current node |
| `'NoneType' object has no attribute ...` | one of the edges: empty, the first one, the last one | draw exactly this case |
| the grader names lessons | that part isn't right yet | reread their "The idea", then try again |
| the `b` files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

If you've been at this for more than 300 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Somebody needs to keep a million user names, look them up often, and sometimes list them in order. What would you suggest?

<details><summary>One good answer</summary>For looking up alone, a set is the fastest: about one step. But it has no order. If the sorted list is needed often, a balanced search tree or a database with an index (a B-tree) does both: about 20 steps or fewer for a search, and the names come out in order. A good answer asks first what happens how often.</details>

## Stop point
🎉 **That's the whole data structures track.** Show your mentor your Snake, and explain why it needs a deque *and* a set.

## Optional challenge
Which structures from this track did Python already have ready for you? Find one use of a list, a set, a dictionary, a tuple and a deque in programs that you wrote earlier, and check whether each was a good choice. (Not graded.)

---
← [C6h: The bot tournament](../6h_rps_bot/README.md) · Back to **[trackC](../README.md)**
