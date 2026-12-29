"""6b: tuples: lists you can't change. That turns out to be a feature.

Because a tuple can never change, Python can HASH it, so tuples can be dict keys and set members
(lists can't: try {[1, 2]: "x"} in the REPL). Coordinates like (x, y) are the classic use.
Also: "packing" and "unpacking":   point = (3, 4)   ->   x, y = point

Part 1: answer the questions (try them in the REPL first!). Delete `FILLMEIN = None` when done.
Part 2: implement the functions.
"""
from collections.abc import Iterable

FILLMEIN = None

# Q1: what does  (1, 2) + (3,)  give? (write the tuple)
CONCAT = FILLMEIN
# Q2: what is  type((5))  -- careful! -- as a string like "int" or "tuple"
TYPE_OF_PAREN_5 = FILLMEIN
# Q3: and  type((5,))  ?
TYPE_OF_PAREN_5_COMMA = FILLMEIN
# Q4: t = (1, 2, 3); t[0] = 9   raises which exception? (just its name)
ASSIGN_ERROR = FILLMEIN
# Q5: {[1, 2]: "x"}   raises which exception?
LIST_KEY_ERROR = FILLMEIN
# Q6: after   a, *rest = (1, 2, 3, 4)   what is rest? (careful: it's not a tuple)
STAR_REST = FILLMEIN


def min_max(numbers: Iterable[int]) -> tuple[int, int]:
    """Return (smallest, largest) in ONE pass over numbers (no min()/max()/sorted()). ValueError if empty."""
    # FILLMEIN
    raise NotImplementedError("FILLMEIN")


def count_visits(path: list[tuple[int, int]]) -> dict[tuple[int, int], int]:
    """path is a list of (x, y) tuples a robot visited. Return {(x, y): times_visited}."""
    # FILLMEIN
    raise NotImplementedError("FILLMEIN")


def neighbors(cell: tuple[int, int], width: int, height: int) -> set[tuple[int, int]]:
    """The up/down/left/right neighbors of cell=(x, y) that are inside a width x height grid
    (0 <= x < width, 0 <= y < height), as a set of tuples."""
    # FILLMEIN
    raise NotImplementedError("FILLMEIN")
