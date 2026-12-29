"""C1b: count steps instead of seconds.

A CountingList works like a list that you can only read, and it counts how often you do that. One read = one step.
You may use   names[i]   len(names)   and   for name in names   . It has no .index() and no slices.

Write the three functions so that they need few steps. The grader counts them:
    position         at most about n steps           (n is how many names there are)
    position_sorted  at most a few steps for each time you can halve n: 4000 names, about 12 looks into the middle
    first_double     at most about n steps

Try it:  py steps.py
"""
from collections.abc import Iterable


class CountingList:
    """GIVEN, don't edit. (The grader brings its own copy.)"""

    def __init__(self, items: Iterable[str]) -> None:
        self._items = list(items)
        self.reads = 0

    def __len__(self) -> int:
        return len(self._items)

    def __getitem__(self, index: int) -> str:
        value = self._items[index]
        self.reads += 1
        return value


def position(names: CountingList, wanted: str) -> int:
    """At which index is the first `wanted`? Return -1 if it isn't there. The names have no order.
    position(["web", "mail", "db"], "mail") gives 1."""
    # FILLMEIN
    raise NotImplementedError("FILLMEIN")


def position_sorted(names: CountingList, wanted: str) -> int:
    """The same question, but the names are sorted (and there are no doubles). Use that: look in the middle, and throw one half away.
    position_sorted(["db", "mail", "web"], "web") gives 2, and for "x" it gives -1."""
    # FILLMEIN hint: `low` and `high` are the first and the last index where the name can still be
    raise NotImplementedError("FILLMEIN")


def first_double(names: CountingList) -> str | None:
    """Go from left to right. Return the first name that you've already seen before, or None if there are no doubles.
    first_double(["a", "b", "c", "b", "a"]) gives "b": the second "b" comes before the second "a"."""
    # FILLMEIN hint: which data type from course5 answers `have I seen this?` in one step?
    raise NotImplementedError("FILLMEIN")


if __name__ == "__main__":
    print("names      position   position_sorted   first_double")
    for n in (1000, 2000, 4000):
        names = CountingList(f"pc-{i:05}" for i in range(n))
        steps = []
        for function, wanted in ((position, ["nobody"]), (position_sorted, ["nobody"]), (first_double, [])):
            names.reads = 0
            function(names, *wanted)
            steps.append(names.reads)
        print(f"{n:5}   {steps[0]:11}   {steps[1]:15}   {steps[2]:12}")
