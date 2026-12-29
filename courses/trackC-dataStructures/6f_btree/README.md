# C6f: The B-tree

[README](../../../README.md) › [Courses](../../README.md) › [trackC](../README.md) › **C6f: the B-tree**

**Time:** 120–180 min · **Before you start:** [C6e: the binary search tree](../6e_bst/README.md)

**Ready?** Can you search in your tree from C6e without looking at the code? If `remove` cost you a lot of energy, take a day off before this one. It's the hardest lesson of the track.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From C6e: you put sorted keys into a simple search tree. What goes wrong?
   <details><summary>Answer</summary>It becomes one long chain, and searching is O(n).</details>
2. From C1b: what does O(log n) mean, in your own words?
   <details><summary>Answer</summary>When there's twice as much, it takes only one step more.</details>
3. From 3i: you have a backup. How do you know that it works?
   <details><summary>Answer</summary>You try to restore it. A backup that nobody tested is only a hope.</details>

## Why it matters
When you search in a database with millions of rows, the answer is there at once. This is the structure behind it. Your files are found this way too: NTFS, the file system of Windows, uses trees like this one for its folders.

## You will be able to
- say why a database wants few levels
- split a full node
- build a tree that can't grow crooked

## New words
- **[B-tree](../../course0-computerFoundations/GLOSSARY.md#b-tree)**: a search tree with many keys in each node, and all leaves on the same level.

## The idea

**1. The disk is slow.** Reading from memory takes about a ten-millionth of a second. Reading a block from a disk takes a thousand times as long, or on an old hard disk a hundred thousand times. But a block brings thousands of bytes at once.
So the question isn't "how many comparisons?", but "how many blocks do I have to fetch?". Make each node as big as a block, with hundreds of keys, and the tree becomes very flat. This is a [B-tree](../../course0-computerFoundations/GLOSSARY.md#b-tree).

**2. The rules.** A number `t` (the *minimum degree*) says how big a node is:

| | at least | at most | with t = 3 |
|---|---|---|---|
| keys in a node | t - 1 (the root may have fewer) | 2t - 1 | 2 to 5 |
| children of a node that isn't a leaf | always one more than keys | | 3 to 6 |

And all leaves are on the same level. So it can't grow crooked.

**3. Searching: which door?** The keys in a node are sorted. Between them are doors to the children:

![The root has the keys 40 and 80 and three children. Looking for 60 leads through the middle door](search.svg)

In words: go through the keys until you find the first one that **isn't smaller** than what you're looking for. If it's the one: found. Otherwise its index is also the index of the child. If all keys are smaller, take the last child. In a leaf there are no doors: then it isn't there.

**4. Inserting: split full nodes on the way down.** A new key always goes into a leaf. But what if that's full? Then it's split:

![The full child 45, 50, 55, 60, 65 is split. 55 moves up between 40 and 80, and the two halves become two children](split.svg)

In words: the middle key moves up into the parent. The keys before it stay, the ones behind it go into a new node. If the node has children, they're shared out in the same way: the first `t` stay, the last `t` go along.
Moving up needs room in the parent. That's why you split every full node **on the way down**, before you step into it: then the parent always has room for one more.
And if the root is full? Make a new, empty node on top, with the old root as its only child, and split that child. This is the only place where the tree gets higher, for all leaves at the same time.

**5. The tools for it.** Inside a node, normal Python lists are allowed:

| You write | It does |
|---|---|
| `keys[:2]` | the first two: a *slice*, from the start up to index 2 (without it) |
| `keys[3:]` | everything from index 3 on |
| `keys.insert(i, x)` | puts `x` at index `i`, and the rest moves one to the right |
| `node.keys = keys[:2]` | the node keeps only these |

With `t = 3` the middle has the index 2, that's `t - 1`. Pay attention to the order: *first* save the middle key and the right half, *then* shorten the node.
The first line of the exercise mentions *CLRS*: that's a famous thick textbook about algorithms. You don't need it.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** split a block, and see how flat such a tree is.

```powershell
cd courses\trackC-dataStructures\6f_btree
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
['ada', 'ben', 'cleo'] | dan | ['eve', 'finn', 'gus']
ben is behind door 0
finn is behind door 1
zoe is behind door 2

keys in one node   levels   room for this many keys
               1        3                         7
               1       20                 1,048,575
             199        2                    39,999
             199        4             1,599,999,999
```

Look at the last row: with 199 keys in a node, more than a billion keys fit into 4 levels. So a search reads 4 blocks. A simple search tree with one key per node would need about 30.
`bisect_left` is Python's finished binary search: it gives the number of keys that are smaller. You may use it in the exercise, or a small loop.

## More examples

Doors, splits and disks once more. All of it is optional.

**1. Three keys, four doors.** What does `bisect_left` say when the key itself is in the node?

```python
from bisect import bisect_left

keys = [15, 35, 70]
for wanted in (8, 35, 36, 99):
    print(wanted, bisect_left(keys, wanted))
```

```text
8 0
35 1
36 2
99 3
```

For 35 the answer is 1, and `keys[1]` *is* 35: found. For 36 the answer is 2, but `keys[2]` is 70, so go through door 2. For 99 it's 3, and there's no `keys[3]` at all. So before you look at `keys[i]`, check that `i` is smaller than `len(keys)`.

**2. Shortened too early.** The full node is split, but in the wrong order:

```python
keys = ["b", "d", "f", "h", "k"]
keys = keys[:2]
try:
    print("up goes", keys[2])
except IndexError:
    print("the middle key is gone")
```

```text
the middle key is gone
```

After the second line, `f`, `h` and `k` don't exist any more. First save what you still need, and then cut. You know the rule from the arrows in C6c.

**3. What an index saves.** A table has 10,000,000 rows, and 100 of them fit into one block on the disk. Let's say that reading a block takes 0.1 milliseconds.

| | blocks to read | time |
|---|---|---|
| look at every row | 100,000 | 10 seconds |
| a B-tree with 199 keys in each node | 4 | 0.4 milliseconds |

Three levels have room for 7,999,999 keys, and that's just too few. So it's four. When a search in a big log takes seconds, a missing index is the first suspect.

**4. Now you.** The minimum degree `t` is 4. A node is full, and gets split. How many keys did it have? Where are they afterwards?

<details><summary>Answer</summary>

It had 7 (2t - 1). One goes up, the one in the middle, at index 3. That leaves 3 keys on the left and 3 on the right. And t - 1 is 3, so both halves have exactly the smallest number that's allowed. That's why the biggest size is 2t - 1, and not some other number.

</details>

## Your turn

Finish the class `BTree` in [`btree.py`](btree.py), in this order: `contains`, `keys`, `height`, `_split_child`, `insert`. The first three are short, and like C6e.

Before `insert`, do it on paper: `t = 2`, so a node has at most 3 keys. Put in 10, 20, 5, 6, 12, 30, 7, 17, one after the other. The link to the visualization at the top of the file shows you the same, step by step. (Choose "Preemptive Split" there, and "Max. Degree = 4": that's our t = 2.)

The grader checks the rules of part 2 after each `insert`. If one is broken, it says which one.

Then go back with `cd ..\..\..`, and check: `py check.py C6f`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| a key is there twice, or has disappeared | the middle key stayed in a half, or was cut off | `keys[:t-1]`, `keys[t-1]`, `keys[t:]`: together that's all of them |
| "the node with ... needs 4 children, it has 3" | the new half isn't in the parent's `children`, or the children weren't shared out | `parent.children.insert(i + 1, right)` |
| the key goes into the wrong half | after a split there's a new key in the parent | compare with it once more, then choose the door |
| `insert` puts in a key that's already there | it can also be in a node on the way, not only in a leaf | ask `contains` first |
| `IndexError` in `children` | you look for a door in a leaf | check `node.leaf` first |

If you've been at this for more than 360 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py C6f`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does a database use a B-tree, and not the tree from C6e?

<details><summary>One good answer</summary>Each step down can be a slow read from the disk. A node with hundreds of keys makes the tree so flat that three or four reads are enough. And it always stays balanced, because it grows at the root.</details>

## Stop point
✅ Good place to stop, or carry on with [C6h: The bot tournament](../6h_rps_bot/README.md).

## Optional challenge
In [trackG](../../trackG-sql/README.md) you use a database. SQLite keeps its tables and indexes in B-trees. If you've done it: look up what `CREATE INDEX` does, and explain it with this lesson. (Not graded.)

---
← [C6e: The binary search tree](../6e_bst/README.md) · Next: **[C6h: The bot tournament →](../6h_rps_bot/README.md)**
