# C6c: The linked list

[README](../../../README.md) › [Courses](../../README.md) › [trackC](../README.md) › **C6c: the linked list**

**Time:** 75–120 min · **Before you start:** [C1a](../1a_classes/README.md), [C6a](../6a_dynamic_array/README.md), and swapping with `a, b = b, a` from [C6b](../6b_tuples/README.md)

**Ready?** What does `insert` at the front of a dynamic array cost? If you don't know, look at part 3 of [C6a](../6a_dynamic_array/README.md).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From C6a: a list has 1,000 values, and you insert one at the very front. What does the computer have to do?
   <details><summary>Answer</summary>Move all 1,000 values one place to the right.</details>
2. From C1a: what does <code>y = x</code> do, when <code>x</code> is an object?
   <details><summary>Answer</summary>It gives the same object a second name. Nothing is copied.</details>
3. From 2c: where does your PC send data for an address that isn't in its own network?
   <details><summary>Answer</summary>To the default gateway, the router. It passes it on.</details>

## Why it matters
Not everything lies side by side in memory. Investigators who read the memory of a hacked computer follow links from one process to the next, and a hidden process is one that somebody took out of that chain.

## You will be able to
- build a list from nodes
- put a node in and take one out, without losing the rest
- say when a linked list is better than an array

## New words
- **[node](../../course0-computerFoundations/GLOSSARY.md#node)**: one link of the chain: it holds a value, and knows the next node.
- **[linked list](../../course0-computerFoundations/GLOSSARY.md#linked-list)**: values in a chain of nodes.
- **[generator](../../course0-computerFoundations/GLOSSARY.md#generator)**: a function with `yield`: it hands out one value after the other.

## The idea

**1. A chain of [nodes](../../course0-computerFoundations/GLOSSARY.md#node).** It works like a treasure hunt: each note holds something, and tells you where the next note is. A node is a small object with two values: `value`, and `next`, which is the next node itself, or `None` at the end.

![head leads to the node 12, then 5, then 8, then None. tail leads to the node 8](list.svg)

In words: `head` is a name for the first node, and `tail` for the last one. `head.next` is the second node, and `head.next.value` is what it holds. Think of C1a, part 4: a second name isn't a second object. An arrow in the picture is exactly such a name.

To visit all nodes, start at the head and follow the arrows:

```python
wagon = first
while wagon is not None:
    print(wagon.load)
    wagon = wagon.next      # without this line, the loop never ends
```

**2. What's fast, and what isn't?** Compare it with the array from C6a:

| | array | [linked list](../../course0-computerFoundations/GLOSSARY.md#linked-list) |
|---|---|---|
| read the value at index 500 | O(1): jump there | O(n): follow 500 arrows |
| put a value in front | O(n): everything moves | O(1): one new arrow |
| put a value at the end | O(1) on average | O(1), if you remember the `tail` |
| how many? | O(1): the size | O(1), if you keep count |

In words: the list has to remember three things, `head`, `tail` and `_size`, and every method has to keep all three right. The most forgotten case is the list with **one** node: there, `head` and `tail` are the same node. When you take it out, both have to become `None`.

**3. Changing arrows: the order matters.**

![Above, a new node goes between 12 and 5: first its own next is set, then the next of 12. Below, 5 is taken out: the next of 12 now leads to 8](relink.svg)

In words: a new node first gets its own `next`. Only then does the old arrow change. The other way round, nobody would know any more where the rest of the list is.
To take a node out, you need the one **before** it, because its arrow has to change. So walk with two names, `previous` and `node`, and move both in each round. Three special cases: the node is the head (then there's no `previous`), it's the tail (then `tail` changes too), or nothing was found.

**4. Turning the list around** without new nodes: every arrow should point the other way. Go through the list once, with three names:

![Three names walk through the list: previous, node and after. The arrow of node turns around and leads to previous](reverse.svg)

In words: before you turn an arrow, save the rest of the list in `after`. Then turn `node.next`, and move all names one node on. At the start, `previous` is `None`, because the first node becomes the last one. At the end, `head` and `tail` have changed places.

**5. `yield` hands out one value at a time.** `__iter__` in the exercise is finished. It's what makes `for x in ll` and `list(ll)` work. A function with `yield` is called a [generator](../../course0-computerFoundations/GLOSSARY.md#generator):

```python
from collections.abc import Iterator

def count_down(n: int) -> Iterator[int]:
    while n > 0:
        yield n             # hand out n, then wait here
        n -= 1

print(list(count_down(5)))  # [5, 4, 3, 2, 1]
```

In words: `return` ends a function, `yield` only pauses it. The hint `Iterator[int]` says that whole numbers come out, one at a time. You'll write one yourself in the next lesson.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** hook up a train, and put a wagon in the middle.

```powershell
cd courses\trackC-dataStructures\6c_singly_linked
py demo.py
```

[`demo.py`](demo.py) builds a train from the back to the front, without any list. Draw it while you read. **You should see:**

```text
[mail] -> [milk] -> [coal] -> None
[mail] -> [cars] -> [milk] -> [coal] -> None
steps to the coal: mail.next.next.next is coal
yield gives 3
yield gives 2
yield gives 1
[5, 4, 3, 2, 1]
```

Now swap the two lines that hook up `cars`, and run it again. The program doesn't end any more: press Ctrl+C. Why? Draw where the arrows lead. (To start over: Discard changes.)

## More examples

More chains to draw. A pencil helps more than reading fast. You don't need them for the exercise.

**1. Stop at the last one, or behind it?** Two loops that look nearly the same:

```python
class Wagon:
    def __init__(self, load: str, next: "Wagon | None" = None) -> None:
        self.load = load
        self.next = next

train = Wagon("mail", Wagon("milk", Wagon("coal")))

wagon = train
while wagon is not None:
    wagon = wagon.next
print(wagon)

wagon = train
while wagon.next is not None:
    wagon = wagon.next
print(wagon.load)
```

```text
None
coal
```

The first loop runs until it has left the train. That's right for visiting every wagon. The second one stops while it still stands on the last wagon. That's right when you need the wagon itself. But the second one has a weak spot: if there's no train at all, `train` is `None`, and `None.next` is an error.

**2. Two trains, one end.** Two lists can lead to the same node:

```python
class Wagon:
    def __init__(self, load: str, next: "Wagon | None" = None) -> None:
        self.load = load
        self.next = next

shared = Wagon("coal")
north = Wagon("mail", shared)
south = Wagon("fish", shared)
north.next.load = "sand"
print(south.next.load)
```

```text
sand
```

We only changed something through `north`, but `south` leads to the same wagon. In a drawing you see it at once: two arrows end at one box. If a value changes "by itself", look for a second arrow.

**3. Now you.** A generator can have a loop, and more than one `yield` in it. What does this print?

```python
from collections.abc import Iterator

def alarm(times: int) -> Iterator[str | int]:
    for number in range(times):
        yield "beep"
        yield number
    yield "off"

print(list(alarm(2)))
```

<details><summary>Answer</summary>

<code>['beep', 0, 'beep', 1, 'off']</code>. After each <code>yield</code>, the function waits, and then goes on in the next line. So the values come out in exactly the order in which the lines are reached. <code>range(2)</code> gives 0 and 1.

</details>

## Your turn

Finish the class `LinkedList` in [`linked_list.py`](linked_list.py). `Node`, `__len__` and `__iter__` are given. In a `Node`, the hint `"Node | None"` means: another node, or nobody (the quotes are from C1a). `self.head: Node | None = None` is such a note for a variable: there's nobody yet, but later there can be a node.

Take a pencil: for each method, draw the list before and after, and count which arrows change. Go in the order of the file, and leave `reverse` for the end. After each method, ask three questions: is `head` right? Is `tail` right? Is `_size` right?

`pop_front` on an empty list has to `raise IndexError(...)`. Run `py linked_list.py` when all of them are there.

Then go back with `cd ..\..\..`, and check: `py check.py C6c`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `'NoneType' object has no attribute 'next'` | you're already past the end, or the list is empty | check for `None` before the dot |
| the program hangs | the step `node = node.next` is missing, or two nodes lead to each other | Ctrl+C, then draw the arrows |
| half of the list is gone | you changed an arrow before you saved where it led | new node first, old arrow second |
| "the values are right, but tail should ..." | `tail` still leads to a node that's gone | think of a list with one node, and of removing the last one |
| `remove` only works from the second value on | the head has no `previous` | treat it on its own: `self.head = node.next` |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py C6c`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You hold the first node of a list. How do you get to the third value, and why can't you jump there?

<details><summary>One good answer</summary>Follow <code>next</code> twice, then read the value. The nodes can lie anywhere in memory, and only the node before knows where the next one is. In an array the places are side by side, so the computer can calculate where the third one is.</details>

## Stop point
✅ Good place to stop, or carry on with [C6d: The deque](../6d_doubly_linked/README.md).

## Optional challenge
Somebody gives you a list whose last node leads back to an earlier one. How could you notice that without walking for ever? (Two walkers with different speeds are one way.) (Not graded.)

---
← [C6b: Tuples](../6b_tuples/README.md) · Next: **[C6d: The deque →](../6d_doubly_linked/README.md)**
