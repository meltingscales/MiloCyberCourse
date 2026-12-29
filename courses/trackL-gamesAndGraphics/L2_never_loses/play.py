"""L2: play against your own program:  py play.py     GIVEN: it uses your functions from computer.py, and through it those from L1."""
import random
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import arcade  # noqa: E402
import computer  # noqa: E402
import tictactoe  # noqa: E402     (computer.py told Python where it is)

SIZE = 120
COLORS = {"X": "#f2c14e", "O": "#6bb7e0"}
LEVELS = {"1": "chance only", "2": "looks one move ahead", "3": "never loses"}
XRAY = {1: ("you win", "#58b368"), 0: ("draw", "#8a99a6"), -1: ("you lose", "#e07a5f")}


class Play(arcade.Game):
    title = "Tic-tac-toe against your program"
    width = height = 3 * SIZE
    help = "You are X. Click on a square.   N: new game (you take turns with the first move)   1, 2, 3: how well it plays   V: look into its head"

    def __init__(self, seed: int | None = None) -> None:
        self.rng = random.Random(seed)
        self.level, self.xray, self.first = "2", False, "X"
        self.new_game()

    def new_game(self) -> None:
        self.board = [" "] * 9
        self.won, self.draw_game = None, False
        if self.first == "O":       # on an empty board, chance is good enough: every first move leads to a draw. (And it saves half a million boards)
            self.board[self.rng.randrange(9)] = "O"

    def look(self) -> bool:
        self.won, self.draw_game = tictactoe.winner(self.board), tictactoe.is_draw(self.board)
        return not self.won and not self.draw_game

    def click(self, x: int, y: int, button: str) -> None:
        square = y // SIZE * 3 + x // SIZE
        if self.won or self.draw_game or not tictactoe.is_legal(self.board, square):
            return
        board = list(self.board)        # a copy: if your function stops with an error, the game goes back to before the click
        self.board[square] = "X"
        try:
            if self.look():
                if self.level == "1":
                    answer = self.rng.choice(tictactoe.free_squares(self.board))
                elif self.level == "2":
                    answer = computer.quick_move(self.board, "O", self.rng)
                else:
                    answer = computer.best_move(self.board, "O")
                self.board[answer] = "O"
                self.look()
        except BaseException:
            self.board = board
            raise

    def key(self, name: str) -> None:
        if name == "n":
            self.first = tictactoe.other(self.first)
            self.new_game()
        elif name in LEVELS:
            self.level = name
        elif name == "v":
            self.xray = not self.xray

    def draw(self, scene: arcade.Scene) -> None:
        for square in range(9):
            left, top = square % 3 * SIZE, square // 3 * SIZE
            scene.rect(left + 3, top + 3, SIZE - 6, SIZE - 6, "#223444")
            x, y, r = left + SIZE / 2, top + SIZE / 2, 32
            if self.board[square] == "X":
                scene.line(x - r, y - r, x + r, y + r, COLORS["X"], 12)
                scene.line(x - r, y + r, x + r, y - r, COLORS["X"], 12)
            elif self.board[square] == "O":
                scene.circle(x, y, 38, COLORS["O"])
                scene.circle(x, y, 26, "#223444")
        if self.won:
            scene.banner("You have won!" if self.won == "X" else "The computer has won.")
        elif self.draw_game:
            scene.banner("A draw.")
        elif self.xray and self.board != [" "] * 9:
            for square in tictactoe.free_squares(self.board):   # what happens if you play here, and nobody makes a mistake from then on?
                self.board[square] = "X"
                answer = computer.value(self.board, "O", "X")
                self.board[square] = " "
                text, color = XRAY[answer]
                scene.text(square % 3 * SIZE + SIZE / 2, square // 3 * SIZE + SIZE / 2, text, 18, color)

    def status(self) -> str:
        return f"Level {self.level}: {LEVELS[self.level]}"


if __name__ == "__main__":
    arcade.run(Play())
