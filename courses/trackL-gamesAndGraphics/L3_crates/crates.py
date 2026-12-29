"""L3: the rules of the crates game. Fill in the five functions, then play:  py play.py

A place is a tuple (x, y). x grows to the right, y grows DOWN. (0, 0) is the corner at the top left.

level   what never changes: a dictionary with two sets of places
            level["walls"]     {(0, 0), (1, 0), ...}
            level["goals"]     where the crates have to go
state   what changes with each step: a dictionary
            state["player"]    one place
            state["crates"]    a set of places
"""

Place = tuple[int, int]         # (x, y)
Level = dict[str, set[Place]]   # "walls" and "goals"
State = dict                    # "player" is one place, "crates" is a set of places
DIRECTIONS = {"left": (-1, 0), "right": (1, 0), "up": (0, -1), "down": (0, 1)}


def next_place(place: Place, direction: str) -> Place:
    """The place next to this one. next_place((3, 1), "down") gives (3, 2). direction is a key of DIRECTIONS."""
    # FILLMEIN: unpack both tuples into x, y and dx, dy
    raise NotImplementedError("FILLMEIN")


def can_move(level: Level, state: State, direction: str) -> bool:
    """May the player go one step in this direction? Give back True or False, and change nothing.

    A wall: no.   A crate: only if the place BEHIND it has no wall and no other crate.   Otherwise: yes.
    """
    # FILLMEIN: call next_place once for the place in front of the player, and once more for the place behind that
    raise NotImplementedError("FILLMEIN")


def move(level: Level, state: State, direction: str) -> State:
    """Do the step, and give back a NEW state. The old state must stay as it is, because undo needs it.

    If the step isn't possible, give back the old state. If there's a crate in front, it moves one place on, too.
    """
    # FILLMEIN: set(state["crates"]) makes a copy of the crates. Change only the copy (discard, add), and put it into a new dictionary
    raise NotImplementedError("FILLMEIN")


def is_solved(level: Level, state: State) -> bool:
    """True if there is a crate on every goal. (Every level has as many crates as goals.)"""
    # FILLMEIN: both are sets, and you can compare two sets with ==
    raise NotImplementedError("FILLMEIN")


def undo(history: list[State]) -> None:
    """history is a list of states. The last one is the state that we see now. Take it away, so that the one before it counts again.

    The first state always stays, however often somebody presses undo. This function changes the list, and gives nothing back.
    """
    # FILLMEIN: history.pop() takes the last thing out of a list. When must you not do that?
    raise NotImplementedError("FILLMEIN")
