"""L7: the rules of Life. Fill in the five functions, then watch:  py play.py

alive is a set with all living cells. A cell is a tuple (x, y). x goes from 0 to width - 1, y from 0 to height - 1.
The board has no edge: whoever goes out on the right comes in on the left, and the same for the top and the bottom.
"""

Cell = tuple[int, int]      # (x, y)


def around(x: int, y: int, width: int, height: int) -> list[Cell]:
    """A list with the 8 cells around (x, y). At an edge, it goes on at the other side: on a board that's 10 wide, column 0 is right of column 9."""
    # FILLMEIN: like neighbors in L4, but without asking for the edges.   % width   brings the number back onto the board (5d)
    raise NotImplementedError("FILLMEIN")


def count_alive(alive: set[Cell], x: int, y: int, width: int, height: int) -> int:
    """How many of the 8 cells around (x, y) are alive?"""
    # FILLMEIN: as in L4
    raise NotImplementedError("FILLMEIN")


def lives_next(is_alive: bool, count: int) -> bool:
    """The rule for one cell. is_alive: does it live now? count: its living neighbors. Give back True if it lives in the next generation.

    A living cell goes on with 2 or 3 neighbors. An empty cell comes to life with exactly 3. In all other cases: False.
    """
    # FILLMEIN: two questions, one for each case
    raise NotImplementedError("FILLMEIN")


def next_generation(alive: set[Cell], width: int, height: int) -> set[Cell]:
    """Give back a NEW set with all cells that live in the next generation. The set alive must stay as it is."""
    # FILLMEIN: go through every cell of the board, and ask lives_next. Always count in the OLD set
    raise NotImplementedError("FILLMEIN")


def cells_from_picture(rows: list[str], left: int, top: int, width: int, height: int) -> set[Cell]:
    """Turn a picture made of text into cells. rows is a list of texts, and each "#" is a living cell. Everything else is empty.

    The first character of the first row goes to the cell (left, top). What sticks out goes on at the other side, as in around().
    cells_from_picture(["##", ".#"], 4, 2, 20, 20)   gives   {(4, 2), (5, 2), (5, 3)}
    """
    # FILLMEIN: range(len(rows)) gives the numbers of the rows, and range(len(rows[y])) the places in one row
    raise NotImplementedError("FILLMEIN")
