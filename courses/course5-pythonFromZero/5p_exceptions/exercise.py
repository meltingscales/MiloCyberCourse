"""5p: three functions that don't crash on bad input.

Run it:  py exercise.py     The lines at the bottom try your functions. Behind each one you see what it should print.
"""


def read_port(text: str) -> int | None:
    """Turn a text into a port number. A port is a whole number from 1 to 65535.

    read_port("443") gives back 443. Everything that isn't a port ("web", "", "0", "70000") gives back None.
    """
    # FILLMEIN hint: first the conversion, which can fail. Then check the number.
    raise NotImplementedError("FILLMEIN")


def percent(part: int, total: int) -> float:
    """How many percent of total is part? percent(1, 4) gives back 25.0. If total is 0, give back 0.0."""
    raise NotImplementedError("FILLMEIN")


def add_up(texts: list[str]) -> tuple[int, int]:
    """Add up all the whole numbers in a list of texts. Give back two values: the sum, and how many texts were no number.

    add_up(["5", "oops", "7"]) gives back (12, 1).
    """
    # FILLMEIN hint: one bad text mustn't stop the rest. Does the try go around the loop, or into it?
    raise NotImplementedError("FILLMEIN")


print(read_port("443"))                # 443
print(read_port("web"))                # None
print(read_port("70000"))              # None
print(percent(1, 4))                   # 25.0
print(percent(3, 0))                   # 0.0
print(add_up(["5", "oops", "7"]))      # (12, 1)
