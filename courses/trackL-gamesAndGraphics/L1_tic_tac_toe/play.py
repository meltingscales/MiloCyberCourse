"""L1: play tic-tac-toe, two people at one screen:  py play.py     GIVEN: it uses your functions from tictactoe.py."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import arcade  # noqa: E402
import tictactoe  # noqa: E402

SIZE = 120      # one square, in pixels
COLORS = {"X": "#f2c14e", "O": "#6bb7e0"}


def draw_board(scene: arcade.Scene, board: list[str], line: tuple[int, ...] = ()) -> None:
    """The lines, the X and O, and a green field behind the three that have won. (L2 has the same.)"""
    for square in range(9):
        left, top = square % 3 * SIZE, square // 3 * SIZE
        scene.rect(left + 3, top + 3, SIZE - 6, SIZE - 6, "#2f6b4f" if square in line else "#223444")
        x, y, r = left + SIZE / 2, top + SIZE / 2, 32
        if board[square] == "X":
            scene.line(x - r, y - r, x + r, y + r, COLORS["X"], 12)
            scene.line(x - r, y + r, x + r, y - r, COLORS["X"], 12)
        elif board[square] == "O":
            scene.circle(x, y, 38, COLORS["O"])
            scene.circle(x, y, 26, "#2f6b4f" if square in line else "#223444")


class Play(arcade.Game):
    title = "Tic-tac-toe"
    width = height = 3 * SIZE
    help = "Click on a square.   N: new game"

    def __init__(self) -> None:
        self.new_game()

    def new_game(self) -> None:
        self.board = [" "] * 9
        self.player = "X"
        self.won, self.draw_game = None, False

    def click(self, x: int, y: int, button: str) -> None:
        if self.won or self.draw_game:
            return
        square = y // SIZE * 3 + x // SIZE
        if tictactoe.is_legal(self.board, square):
            self.board[square] = self.player
            self.player = tictactoe.other(self.player)
            self.won = tictactoe.winner(self.board)
            self.draw_game = tictactoe.is_draw(self.board)

    def key(self, name: str) -> None:
        if name == "n":
            self.new_game()

    def draw(self, scene: arcade.Scene) -> None:
        line = ()
        if self.won:
            line = [line for line in tictactoe.all_lines() if all(self.board[s] == self.won for s in line)][0]
        draw_board(scene, self.board, line)
        if not self.won:
            for square in tictactoe.free_squares(self.board):   # a small dot in each free square
                scene.circle(square % 3 * SIZE + SIZE / 2, square // 3 * SIZE + SIZE / 2, 4, arcade.GREY)

    def status(self) -> str:
        if self.won:
            return f"{self.won} has won!"
        return "A draw." if self.draw_game else f"It's {self.player}'s turn."


if __name__ == "__main__":
    arcade.run(Play())
