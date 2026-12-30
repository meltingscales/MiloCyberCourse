"""L19: a backpack with rules. Write the six functions, then go to the market:  py play.py

A backpack is a list of slots. An empty slot is None. A used one is a list [thing, how many], for example ["shell", 4].
    pack = [["shell", 5], ["rope", 2], None, None]
There's room for LIMIT things in one slot, and they're all of the same kind.
"""
from collections.abc import Callable

Slot = list | None                  # [thing, how many], or None if it's empty
Pack = list[Slot]
Offer = tuple[str, int, str, int]   # (what you pay with, how many, what you get, how many)
LIMIT = 5


def find_slot(pack: Pack, thing: str) -> int | None:
    """Where does ONE more of this thing go? Give back the number of the slot (the first one is 0). Nothing changes yet.

    1. The first slot that has this thing in it already, and fewer than LIMIT.
    2. If there's none: the first empty slot.
    3. If there's none either: None.
    find_slot([None, ["rope", 2]], "rope")   gives   1        find_slot([None, ["rope", 5]], "rope")   gives   0
    """
    # FILLMEIN: two loops, one after the other. enumerate gives you the number and the slot. Ask first if the slot is None, and only then what's in it
    raise NotImplementedError("FILLMEIN")


def put_in(pack: Pack, thing: str) -> bool:
    """Put ONE thing into the backpack, where find_slot says. This function changes the pack.

    Give back True if it's in, and False if there was no room. Then the pack stays as it was.
    """
    # FILLMEIN: ask find_slot, and act on its answer. Is the slot empty? Then it becomes a new list
    raise NotImplementedError("FILLMEIN")


def how_many(pack: Pack, wanted: Callable[[str], bool]) -> int:
    """How many things in the whole backpack are wanted? wanted is a FUNCTION: wanted("rope") says True or False.

    Add up the numbers of all slots with a wanted thing. (The game asks: how many things are food? And: how many are a raft?)
    """
    # FILLMEIN: go through the slots. Call wanted(...) with the name of the thing
    raise NotImplementedError("FILLMEIN")


def take_away(pack: Pack, thing: str, many: int) -> int:
    """Take up to this many of the thing out of the backpack. They may be in several slots: start with the first one.

    A slot that's used up becomes None. There's never a slot with 0 things.
    Give back how many you really took. That's fewer than `many` if there weren't enough.
    """
    # FILLMEIN: in each slot with this thing: how many do you still need, and how many are here? The smaller one of the two goes out
    raise NotImplementedError("FILLMEIN")


def real_copy(pack: Pack) -> Pack:
    """A new backpack with the same things in it. Whatever happens to the copy, the old one must not notice."""
    # FILLMEIN: a new list, and in it a new list for each used slot. None stays None
    raise NotImplementedError("FILLMEIN")


def trade(pack: Pack, offer: Offer) -> Pack | None:
    """Pay, and get something for it: all or nothing.

    trade(pack, ("shell", 3, "rope", 2)):   3 shells go out, and 2 ropes come in.
    Give back the NEW backpack. If you can't pay, or if not everything fits in: None.
    The old pack stays as it was, in every case. So do all the work on a real_copy.
    """
    # FILLMEIN: pay, price, get, many = offer      then make the copy, take away, and put in one by one. After each part, ask if it worked
    raise NotImplementedError("FILLMEIN")
