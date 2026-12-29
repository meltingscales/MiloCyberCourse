"""L16, milestone 5: a bag for what you dig. Write the four functions, then collect something:  py play.py

The bag is a list of slots. An empty slot is None. A full one is a list [name, how many], for example ["stone", 12].
    bag = [["stone", 12], None, ["earth", 25], None]
"""

Slot = list | None      # [name, how many], or None if it's empty
Bag = list[Slot]
LIMIT = 25   # so many blocks fit into one slot


def add(bag: Bag, name: str) -> bool:
    """Put ONE block into the bag. Returns True, or False if there's no room (then the bag stays as it is).

    1. Is there a slot with this name and fewer than LIMIT? One more goes in there. Take the first one.
    2. If not: the first empty slot becomes [name, 1].
    3. If there's no empty slot either: False.
    """
    raise NotImplementedError("FILLMEIN")


def take(bag: Bag, number: int) -> str | None:
    """Take ONE block out of the slot with this number (the first is 0). Returns its name, or None if the slot is empty.

    When the last one is gone, the slot becomes None. There's never a slot with 0 blocks.
    """
    raise NotImplementedError("FILLMEIN")


def count(bag: Bag, name: str) -> int:
    """How many blocks with this name are in the whole bag? They may be in several slots."""
    raise NotImplementedError("FILLMEIN")


def next_slot(bag: Bag, number: int, step: int) -> int:
    """You go `step` slots to the right (or to the left, if step is below 0). Which slot is it then?

    After the last one comes the first one again, and before the first one comes the last one. Empty slots count, too.
    """
    raise NotImplementedError("FILLMEIN")
