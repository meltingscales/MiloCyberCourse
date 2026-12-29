# C6e: The binary search tree

[README](../../../README.md) › [Courses](../../README.md) › [trackC](../README.md) › **C6e: the binary search tree**

**Time:** 90–150 min · **Before you start:** [C1c: a function that calls itself](../1c_recursion/README.md) and [C6c: the linked list](../6c_singly_linked/README.md)

**Ready?** What are the two halves of a recursive function? If you're not sure, look at part 2 of [C1c](../1c_recursion/README.md).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From C1c: what is a base case?
   <details><summary>Answer</summary>The smallest case, where the function returns without calling itself.</details>
2. From C6c: how do you walk through a linked list?
   <details><summary>Answer</summary>Start at the head, and follow <code>next</code> until it's None.</details>
3. From 2d: who controls <code>login.shop.example.com</code>: the owner of <code>shop.com</code>, or the owner of <code>example.com</code>?
   <details><summary>Answer</summary>The owner of <code>example.com</code>. You read a name from the right.</details>

## Why it matters
A sorted array finds things fast, but inserting is slow. A linked list inserts fast, but searching is slow. A tree can do both, as long as it doesn't grow crooked.

## You will be able to
- search and insert in a tree, by going down one path
- go through a whole tree with recursion
- explain how a tree can become slow

## New words
- **[tree](../../course0-computerFoundations/GLOSSARY.md#tree)**: nodes with children, starting from one root.
- **[binary search tree](../../course0-computerFoundations/GLOSSARY.md#binary-search-tree)**: a tree where smaller things are on the left and bigger ones on the right.
- **[balanced](../../course0-computerFoundations/GLOSSARY.md#balanced)**: a tree is balanced when no side is much deeper than the other.

## The idea

**1. Nodes with two arrows.** Take the node from C6c, and give it two links: `left` and `right`. Now it's no chain any more, it branches. The node at the top is the **root**, the nodes below another one are its **children**, and a node without children is a **leaf**. You know such [trees](../../course0-computerFoundations/GLOSSARY.md#tree) already: folders (1c), and the names in DNS (2d).

**2. One rule makes it a search tree:** everything on the *left* side of a node is smaller, everything on the *right* side is bigger. That's true for every node, and for the whole side, not only for the next node.

![Looking for 45: from the root 40 to the right to 60, to the left to 50, to the left to 45](search.svg)

In words: compare, then go left or right, and never look at the other side. It's the halving from C1b again, built into the arrows. Each level has room for twice as many keys as the one above: 1, 2, 4, 8 ... So 1,000 keys fit into 10 levels, and a million into 20.
You **insert** in the same way: walk down as if you were searching. Where the way ends, with `None`, is the place for the new node. If you meet the key on the way, it's already there.

**3. A tree can grow crooked.** Put 1, 2, 3, 4, 5 into an empty tree, in this order. Each one is bigger than all before, so each goes to the right. That's no tree any more, that's a linked list, and searching is O(n). With mixed-up keys, a tree stays more or less [balanced](../../course0-computerFoundations/GLOSSARY.md#balanced). An attacker who may choose the keys can make it crooked on purpose, and slow a server down that way. Real programs use trees that straighten themselves out. You'll see one way in C6f.

**4. The whole tree: recursion.** A tree is a node with two smaller trees below it, and each of them may be empty. So a function on a tree nearly always looks like this:

```python
def count(node: Node | None) -> int:
    if node is None:            # the empty tree: the base case
        return 0
    return 1 + count(node.left) + count(node.right)
```

In words: "me, and what my left side says, and what my right side says". For the *height* you don't add the two sides, you take the bigger one (`max(a, b)`): the way down only goes through one of them.
For all keys **in order**: first everything on the left, then the node itself, then everything on the right. The rule from part 2 makes sure that this comes out sorted.
The methods in the exercise have no parameter `node`. So write a helper: `def _height(self, node: Node | None) -> int:`, and let `height` call it with `self.root`.

**5. Removing a node** has three cases:

* **no children:** the link that leads to it becomes `None`.
* **one child:** the link leads to that child instead, as in a linked list.
* **two children:** you can't hang two children on one link. So the node stays, and only its key is replaced.

![20 has two children. 25, the smallest key on its right side, takes its place, and the old node 25 is removed](remove.svg)

In words: which key may stand in this place, so that the rule still holds? The next bigger one. It's the smallest key on the right side: go right once, and then left as far as you can. This node has no left child, otherwise you'd have gone on. So removing it is one of the two easy cases.
Don't forget: the node you remove can be the root. Then `self.root` changes.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see the same six names as a tree and as a chain.

```powershell
cd courses\trackC-dataStructures\6e_bst
py demo.py
```

[`demo.py`](demo.py) hooks up a tree of animals by hand. `show` is recursive, and goes 4 spaces further in for each level. **You should see:**

```text
horse
    cat
        bee
        fox
    owl
        wolf
animals in the tree: 6  in the chain: 6
steps to the wolf in the tree: 3
steps to the wolf in the chain: 6
```

Where would a `dog` go? Follow the rule from the root down. Then hook it up in the program, and look for it with `steps_to`.

## More examples

Trees are best done on paper. Here are four more, and you may skip them.

**1. Where does a new key go?** The root is 40. On its left is 20, on its right is 60. Below 20, there's 30 on the right. Now 33 comes in:

| We stand at | 33 is | so go |
|---|---|---|
| 40 | smaller | left |
| 20 | bigger | right |
| 30 | bigger | right, and there's nobody |

So 33 becomes the right child of 30. Only three comparisons, and the whole side of 60 was never touched.

**2. Each child looks right, and the tree is still wrong.** Look at this one:

```
        40
       /  \
     20    60
       \
        45
```

45 is bigger than 20, so it's on the correct side of 20. But it's also on the *left* side of 40, and there, everything has to be smaller than 40. What happens when somebody looks for 45? At the 40 the search goes to the right, then left of 60, and there's nothing. The key is in the tree, and nobody can find it. The rule is about the whole side, and not only about the direct child.

**3. Numbers stored as text.** You read port numbers from a file, and forget `int(...)`:

```python
print(sorted([443, 80, 8080]))
print(sorted(["443", "80", "8080"]))
print("9" < "80")
```

```text
[80, 443, 8080]
['443', '80', '8080']
False
```

A tree with texts works, it only has another order: sign by sign, as in a dictionary. It gets bad when you mix both. If you put in `80` and look for `"80"`, Python stops with a `TypeError`, because it can't say which of the two is smaller.

**4. Now you.** You want to put the keys 1 to 7 into an empty tree, and it should have only 3 levels. Which key do you put in first? And then?

<details><summary>Answer</summary>

First 4, the one in the middle. Then 2 and 6, and then 1, 3, 5 and 7. It's the halving from C1b: take the middle, then the middle of each half. There are other orders that work, for example 4, 2, 1, 3, 6, 5, 7. But 4 has to come first, because the first key stays the root.

</details>

## Your turn

Finish the class `BST` in [`bst.py`](bst.py). Go in this order: `insert`, `contains`, `min`, `max` (loops are enough), then `inorder` and `height` (recursion), and `remove` at the very end. The hints say `key: int`, because we use numbers here. Python doesn't check them, so a tree with texts works too.

`min` and `max` of an empty tree have to `raise ValueError(...)`. `py bst.py` calls everything, so it only works at the end. Before that, try your methods with a few lines of your own.

For `remove`, take the tree at the top of the file, and remove 14, then 10, then 3, on paper. Which case is each of them? And take a break before it: many people do `remove` on another day.

Then go back with `cd ..\..\..`, and check: `py check.py C6e`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `'NoneType' object has no attribute 'key'` | you're past the end of a path, or the tree is empty | check for `None` first |
| "Walk down ONE path" | you call it for `left` *and* `right` | one comparison, one side |
| `inorder` gives `[8]`, or lists in lists | the results of the calls aren't put together | `left + [node.key] + right` |
| after `remove` a whole side is gone | you cut the link, but the node still had a child | hand the child on to the node above |
| `remove` works, except for the root | there's no node above it | change `self.root` |
| the length is wrong after `remove` | `_size` changed twice, or not at all | in the case with two children, you remove only one node |

If you've been at this for more than 300 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py C6e`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

When is a search tree fast, and when isn't it?

<details><summary>One good answer</summary>It's fast when it's balanced: then each step throws away about half. When the keys come in sorted order, each new node hangs below the last one. Then it's one long chain, and a search goes through all of it.</details>

## Stop point
✅ Good place to stop, or carry on with [C6f: The B-tree](../6f_btree/README.md).

## Optional challenge
Put 1,000 mixed-up numbers into your tree (`random.sample(range(100000), 1000)`), and print the height. The best possible is 10. How close is it? (Not graded.)

---
← [C1c: A function that calls itself](../1c_recursion/README.md) · Next: **[C6f: The B-tree →](../6f_btree/README.md)**
