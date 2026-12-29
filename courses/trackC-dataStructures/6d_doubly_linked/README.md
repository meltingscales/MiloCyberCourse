# C6d: The deque

[README](../../../README.md) › [Courses](../../README.md) › [trackC](../README.md) › **C6d: the deque**

**Time:** 60–100 min · **Before you start:** [C6c: the linked list](../6c_singly_linked/README.md)

**Ready?** Which arrow changes when you take a node out of a singly linked list? If you're not sure, look at the second picture in [C6c](../6c_singly_linked/README.md).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From C6c: you put a new node into a chain. Which arrow do you set first?
   <details><summary>Answer</summary>The one of the new node. Otherwise the rest of the list is lost.</details>
2. From C6a: what's the difference between the size and the capacity of a dynamic array?
   <details><summary>Answer</summary>The size is how many values are in it, the capacity is how many places the block has.</details>
3. From 2h: a firewall reads its rules from top to bottom. When does it stop?
   <details><summary>Answer</summary>At the first rule that fits.</details>

## Why it matters
A queue of jobs, the last 100 events, the pages behind the Back button: often you need both ends of a list, and nothing else.

## You will be able to
- build a list that you can walk in both directions
- take out a node in O(1)
- write a generator

## New words
- **[deque](../../course0-computerFoundations/GLOSSARY.md#deque)**: a list with two open ends, short for *double-ended queue*. Say "deck".

## The idea

**1. Two arrows per node.** A node now also knows the one before it, `prev`:

![Four stations. Each has an arrow to the next one and an arrow back. When Museum is taken out, two arrows change](neighbours.svg)

In words: you can walk from the `head` with `next`, and from the `tail` with `prev`. The head has nobody before it, so its `prev` is `None`. The tail's `next` is `None`.
There's now a rule that always has to be true: if A's `next` is B, then B's `prev` is A. Whenever you change one of them, change the other one too.

**2. Taking a node out is O(1).** In C6c you had to walk through the list to find the one before. Here the node tells you: `node.prev`. Its two neighbours get to know each other, and that's all. It doesn't matter whether the list has 3 nodes or 3 million.
That's why `push_front` and `push_back` *return* the new node: whoever keeps it can take it out later without searching.

**3. Four cases.** A neighbour can be missing. Then `head` or `tail` has to change instead:

| | there is a node behind it | nobody behind it |
|---|---|---|
| **there is a node before it** | in the middle: both neighbours change | it's the tail: the node before becomes the `tail` |
| **nobody before it** | it's the head: the next node becomes the `head` | it's the only one: `head` and `tail` become `None` |

In words: you don't need four big `if` blocks. Ask two separate questions. *Is there somebody before me?* If yes, their `next` changes, otherwise `head` does. *Is there somebody behind me?* If yes, their `prev` changes, otherwise `tail` does.

**4. A list like this is a [deque](../../course0-computerFoundations/GLOSSARY.md#deque).** Four methods work at the ends: `push_front`, `push_back`, `pop_front`, `pop_back`. A queue in a shop uses two of them: in at the back, out at the front.
Taking out the first one is only a special case of taking out any node. So once `remove_node` works, let `pop_front` and `pop_back` use it: remember the node, call `self.remove_node(node)`, and return the value. That's the idea of building from parts that work.
Python has a finished one: `from collections import deque`. You'll use it in the Snake lesson.

**5. Backwards with `reversed()`.** `reversed(d)` runs your method `__reversed__`. Write it as a generator with `yield` (C6c, part 5), like the `__iter__` above it, only in the other direction.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** ride a metro line in both directions, and close a station.

```powershell
cd courses\trackC-dataStructures\6d_doubly_linked
py demo.py
```

[`demo.py`](demo.py) has stations that know both neighbours. The function `connect` always sets both arrows, so the rule from part 1 can't break. **You should see:**

```text
['Harbour', 'Museum', 'Market', 'Airport']
['Airport', 'Market', 'Museum', 'Harbour']
the neighbours are Harbour and Market
['Harbour', 'Market', 'Airport']
['Airport', 'Market', 'Harbour']
```

What would happen if Harbour closed, the first station? Try it: `connect(harbour.prev, harbour.next)`. Read the error, and find the case in the table of part 3.

## More examples

More stations. Read what you like, and draw both arrows each time.

**1. A forgotten arrow back.** Here, only the `next` of Zoo is set, and somebody forgot the `prev` of Beach:

```python
class Station:
    def __init__(self, name: str) -> None:
        self.name = name
        self.prev: "Caller | None" = None
        self.next: "Caller | None" = None

zoo, beach = Station("Zoo"), Station("Beach")
zoo.next = beach
print(zoo.next.name)
print(beach.prev)
```

```text
Beach
None
```

Forwards, everything looks fine. Beach thinks that it's the first station, because nobody told it about Zoo. So always test a list like this in both directions.

**2. Leaving the queue in the middle.** On a help line, people wait in a row. Ben hangs up. Nobody walks through the queue to find him, because a dictionary leads directly to his node:

```python
class Caller:
    def __init__(self, name: str) -> None:
        self.name = name
        self.prev: "Caller | None" = None
        self.next: "Caller | None" = None

def connect(left: Caller, right: Caller) -> None:
    left.next = right
    right.prev = left

place = {}
for name in ["ada", "ben", "cleo"]:
    place[name] = Caller(name)
connect(place["ada"], place["ben"])
connect(place["ben"], place["cleo"])

ben = place["ben"]
connect(ben.prev, ben.next)
print(place["ada"].next.name)
print(place["cleo"].prev.name)
```

```text
cleo
ada
```

Two structures work together: the dictionary finds the node in one step, and the links take it out in one step. That's fast with 3 callers and with 3 million. (Ben is in the middle here. For somebody at an end, you need the questions from part 3.)

**3. Now you.** After the lines of example 2, Ben is out of the queue. What does `print(ben.next.name)` give?

<details><summary>Answer</summary>

<code>cleo</code>. We changed the links of his neighbours, and not his own. Nobody in the queue leads to Ben any more, but Ben still leads into the queue. If a program keeps such an old node, and uses it later, strange things happen. So it's cleaner to set both of his links to <code>None</code>, too.

</details>

## Your turn

Finish the class `Deque` in [`deque.py`](deque.py). Start with `push_back`, then `push_front`, then `__reversed__`. Now you can see both directions: `print(list(d), list(reversed(d)))`. If the two don't fit together, an arrow is missing.

Then `remove_node`, and the two `pop` methods with its help. An empty deque has to `raise IndexError(...)`. Run `py deque.py`: the comment in the last line says what should come out.

Then go back with `cd ..\..\..`, and check: `py check.py C6d`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| it's right forwards, and wrong backwards | a `prev` was forgotten | for each `next` you set, set the `prev` on the other side |
| `'NoneType' object has no attribute 'prev'` | the neighbour is missing: it's the head, the tail or the only node | the two questions from part 3 |
| "should return the new node, it returned None" | `return node` is missing at the end of `push_...` | it has to return the node, not the value |
| `'NoneType' object is not iterable` for `list(reversed(d))` | `__reversed__` has no `yield` | hand out each value with `yield` |
| the length is wrong after `pop_front` | `_size` was changed twice, or never | if `remove_node` counts, `pop_front` mustn't count again |

If you've been at this for more than 200 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py C6d`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why can this list remove a node in O(1), when the singly linked list can't?

<details><summary>One good answer</summary>The node before has to get a new arrow. Here the node knows it: <code>node.prev</code>. In the singly linked list you'd have to walk from the head until you meet it.</details>

## Stop point
✅ Good place to stop, or carry on with [C6g: Snake](../6g_snake/README.md).

## Optional challenge
Add `move_to_front(node)`: take a node out, and put the same node back at the front, in O(1). Browsers use this to decide which page in the cache wasn't needed for the longest time. (Not graded.)

---
← [C6c: The linked list](../6c_singly_linked/README.md) · Next: **[C6g: Snake →](../6g_snake/README.md)**
