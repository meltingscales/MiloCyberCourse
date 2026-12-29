"""L1: the rules of tic-tac-toe. Fill in the five functions, then play:  py play.py

The board is a list with nine texts, one for each square. Each text is "X", "O" or " " (a space: free).
These are the numbers of the squares:

     0 | 1 | 2
    ---+---+---
     3 | 4 | 5
    ---+---+---
     6 | 7 | 8
"""

Board = list[str]               # the nine squares
Line = tuple[int, int, int]     # the numbers of three squares


def other(player: str) -> str:
    """GIVEN. Who comes after this player?"""
    return "O" if player == "X" else "X"


def free_squares(board: Board) -> list[int]:
    """Give back a list with the numbers of all free squares, from small to big.

    ["X", " ", " ",  "O", "O", "X",  " ", "X", "O"]   gives   [1, 2, 6]
    """
    # FILLMEIN: start with an empty list, and go through the numbers with   for square in range(9):
    raise NotImplementedError("FILLMEIN")


def is_legal(board: Board, square: int) -> bool:
    """May somebody play on this square? Give back True or False.

    True only if the number is on the board (0 to 8), and the square is free. A number like 9 or -1 gives False, not an error.
    """
    # FILLMEIN: which of the two questions has to come first?
    raise NotImplementedError("FILLMEIN")


def all_lines() -> list[Line]:
    """Give back a list with the 8 lines that win. Each line is a tuple with three numbers, like (0, 1, 2) for the top row.

    3 rows, 3 columns and 2 diagonals. The order doesn't matter.
    """
    # FILLMEIN: look at the picture with the numbers. You can write them all down, or calculate the rows and columns in a loop
    raise NotImplementedError("FILLMEIN")


def winner(board: Board) -> str | None:
    """Who has three in a line? Give back "X" or "O", or None if nobody has."""
    # FILLMEIN: go through all_lines(). A line is won if its three squares are the same, and not free
    raise NotImplementedError("FILLMEIN")


def is_draw(board: Board) -> bool:
    """Is it over without a winner? True if no square is free AND nobody has won. Otherwise False."""
    # FILLMEIN: you've already written both parts of the question
    raise NotImplementedError("FILLMEIN")
