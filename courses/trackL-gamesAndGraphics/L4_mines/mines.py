"""L4: the rules of the mines game. Fill in the five functions, then play:  py play.py

A cell is a tuple (x, y). x goes from 0 to width - 1, y goes from 0 to height - 1, and y grows DOWN.
mines and opened are sets of cells.
"""
import random

Cell = tuple[int, int]      # (x, y)


def neighbors(x: int, y: int, width: int, height: int) -> list[Cell]:
    """A list with all cells around (x, y): left, right, above, below and at the corners. Not the cell itself, and nothing outside the board.

    In the middle of a board that's 8, at an edge 5, and in a corner 3. The order doesn't matter.
    """
    # FILLMEIN: two loops, one in the other:   for dy in (-1, 0, 1):   and   for dx in (-1, 0, 1):   . Then two questions, before you append
    raise NotImplementedError("FILLMEIN")


def count_mines(mines: set[Cell], x: int, y: int, width: int, height: int) -> int:
    """How many of the cells around (x, y) have a mine? That's the number that the player sees."""
    # FILLMEIN: neighbors does the hard part
    raise NotImplementedError("FILLMEIN")


def place_mines(width: int, height: int, number: int, first: Cell, rng: random.Random) -> set[Cell]:
    """Give back a set with this many mines, at random places. Never at first: that's the cell of the player's first click.

    rng is a random generator (5q).   rng.sample(cells, number)   picks that many different things from a list.
    """
    # FILLMEIN: first collect all cells of the board except   first   in a list
    raise NotImplementedError("FILLMEIN")


def open_cells(mines: set[Cell], start: Cell, width: int, height: int) -> set[Cell]:
    """The player opens the cell start, which has no mine. Give back a set with all cells that open now.

    start always opens. If a cell has the number 0, then all the cells around it open as well, and so on.
    A cell with another number opens, but the opening doesn't go on from there.
    """
    # FILLMEIN: opened = {start}   and   todo = [start]
    # as long as something is on the list: take one cell away with   x, y = todo.pop()   . Is its number 0?
    # then add each of its neighbors that isn't open yet to opened AND to the list
    raise NotImplementedError("FILLMEIN")


def is_won(mines: set[Cell], opened: set[Cell], width: int, height: int) -> bool:
    """True if every cell without a mine is open, and no mine is. Flags don't matter."""
    # FILLMEIN: how many cells does the board have, and how many of them have no mine? And   mines & opened   is what's in both sets
    raise NotImplementedError("FILLMEIN")
