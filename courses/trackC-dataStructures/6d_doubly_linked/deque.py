"""6d: a DOUBLY LINKED LIST used as a DEQUE (double-ended queue), from scratch.

Each node points both ways (prev and next), so you can add/remove at BOTH ends in O(1),
and remove a node you already hold in O(1). Python's collections.deque works like this inside.

    None <- [a] <-> [b] <-> [c] -> None
            head            tail

Big-O rules (the grader counts .next/.prev reads):
  * push_front, push_back, pop_front, pop_back, len()   O(1)
  * remove_node(node)                                    O(1): you already have the node!
No Python list/dict/deque as storage.
"""


class Node:
    """GIVEN, don't edit (the grader swaps in a version that counts .next/.prev reads)."""

    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class Deque:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self):
        node = self.head
        while node is not None:
            yield node.value
            node = node.next

    def __reversed__(self):
        # FILLMEIN: walk from tail using .prev
        raise NotImplementedError("FILLMEIN")

    def push_front(self, value) -> Node:
        """Add at the front and RETURN the new node (so callers can remove it later in O(1))."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def push_back(self, value) -> Node:
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def pop_front(self):
        """Remove and return the first value. IndexError if empty."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def pop_back(self):
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def remove_node(self, node: Node):
        """Unlink `node` (which is in this deque). Handle: it's the head, the tail, both, or in the middle."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")


if __name__ == "__main__":
    d = Deque()
    middle = None
    for v in "abcde":
        n = d.push_back(v)
        if v == "c":
            middle = n
    d.remove_node(middle)
    print(list(d), list(reversed(d)), d.pop_front(), d.pop_back(), len(d))  # [a b d e] [e d b a] a e 2
