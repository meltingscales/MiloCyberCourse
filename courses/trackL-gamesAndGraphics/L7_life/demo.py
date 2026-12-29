"""A world that's only one row. Each cell looks at its two neighbors, and the row bites its own tail: the last cell is next to the first."""

WIDTH = 32


def lives_next(left: bool, right: bool) -> bool:
    """The rule: it lives in the next generation if exactly ONE of its two neighbors lives now."""
    return left != right


def next_row(alive: set[int]) -> set[int]:
    new = set()                         # the old row stays as it is, until every cell has looked at it
    for x in range(WIDTH):
        left = (x - 1) % WIDTH in alive
        right = (x + 1) % WIDTH in alive
        if lives_next(left, right):
            new.add(x)
    return new


print("next to cell 0:", (0 - 1) % WIDTH, "and", (0 + 1) % WIDTH)
print("next to cell 31:", (31 - 1) % WIDTH, "and", (31 + 1) % WIDTH)

alive = {16}
for generation in range(16):
    line = ""
    for x in range(WIDTH):
        line = line + ("#" if x in alive else " ")
    print(line.rstrip())
    alive = next_row(alive)
print("generation 16:", len(alive), "alive")
