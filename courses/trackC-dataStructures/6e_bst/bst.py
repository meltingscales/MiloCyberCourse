"""6e: a BINARY SEARCH TREE, from scratch.

Every node has up to two children. Everything in the LEFT subtree is smaller than the node,
everything in the RIGHT subtree is bigger. So searching is like a guessing game:
each comparison throws away half the tree (when it's balanced): O(log n).

            8
          /   \\
         3     10
        / \\      \\
       1   6      14

Rules:
  * No duplicate keys: insert() of an existing key does nothing and returns False.
  * contains() must only walk ONE path from the root (the grader counts .left/.right reads).
  * height(): empty tree = 0, a single node = 1.
  * remove() of a node with two children: replace its key with the smallest key in its RIGHT subtree
    (the "in-order successor"), then remove that node instead. Draw this one on paper!
Recursion makes trees much easier: a tree is a node plus two smaller trees.
"""


class Node:
    """GIVEN, don't edit (the grader swaps in a version that counts .left/.right reads)."""

    def __init__(self, key: int) -> None:
        self.key = key
        self.left: "Node | None" = None
        self.right: "Node | None" = None


class BST:
    def __init__(self) -> None:
        self.root: Node | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def insert(self, key: int) -> bool:
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def contains(self, key: int) -> bool:
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def min(self) -> int:
        """Smallest key. ValueError if empty."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def max(self) -> int:
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def inorder(self) -> list[int]:
        """All keys in sorted order (left subtree, node, right subtree)."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def height(self) -> int:
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def remove(self, key: int) -> bool:
        """Remove key if present; return True if it was removed. Cases: leaf, one child, two children."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")


if __name__ == "__main__":
    t = BST()
    for k in (8, 3, 10, 1, 6, 14, 4, 7, 13):
        t.insert(k)
    print(t.inorder(), t.height(), t.contains(6), t.remove(3), t.inorder())
