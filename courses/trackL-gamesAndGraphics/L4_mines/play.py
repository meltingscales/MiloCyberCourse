"""L4: play the mines game:  py play.py     GIVEN: it uses your functions from mines.py."""
import random
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import arcade  # noqa: E402
import mines as rules  # noqa: E402

SIZE = 36
COLUMNS, ROWS, MINES = 12, 10, 15       # more mines make it harder
COLORS = ["", "#6bb7e0", "#58b368", "#e07a5f", "#b48ee0", "#f2c14e", "#4fd1c5", "#f4f6f8", "#8a99a6"]


class Play(arcade.Game):
    title = "Mines"
    width, height = COLUMNS * SIZE, ROWS * SIZE
    help = "Left button: open a cell.   Right button, or F and then the left button: put a flag, or take it away.   N: new game"

    def __init__(self, seed: int | None = None) -> None:
        self.rng = random.Random(seed)
        self.new_game()

    def new_game(self) -> None:
        self.mines, self.opened, self.flags = set(), set(), set()
        self.flag_mode, self.lost, self.won = False, False, False

    def click(self, x: int, y: int, button: str) -> None:
        cell = (x // SIZE, y // SIZE)
        if self.lost or self.won or cell in self.opened:
            return
        if button == "right" or self.flag_mode:
            self.flags ^= {cell}        # in the set: out. Not in the set: in
            return
        if cell in self.flags:
            return
        if not self.mines:              # the first click: only now are the mines hidden, so nobody loses at once
            self.mines = rules.place_mines(COLUMNS, ROWS, MINES, cell, self.rng)
        if cell in self.mines:
            self.lost = True
            return
        self.opened = self.opened | rules.open_cells(self.mines, cell, COLUMNS, ROWS)
        self.flags -= self.opened
        self.won = rules.is_won(self.mines, self.opened, COLUMNS, ROWS)

    def key(self, name: str) -> None:
        if name == "n":
            self.new_game()
        elif name == "f":
            self.flag_mode = not self.flag_mode

    def draw(self, scene: arcade.Scene) -> None:
        for y in range(ROWS):
            for x in range(COLUMNS):
                scene.rect(x * SIZE + 1, y * SIZE + 1, SIZE - 2, SIZE - 2, "#223444" if (x, y) in self.opened else "#5b6f80")
                middle = (x * SIZE + SIZE / 2, y * SIZE + SIZE / 2)
                if (x, y) in self.mines and (self.lost or self.won):
                    scene.circle(*middle, 10, "#e07a5f" if self.lost else "#58b368")
                elif (x, y) in self.flags:
                    scene.line(middle[0] - 6, middle[1] + 10, middle[0] - 6, middle[1] - 10, "#14202b", 3)
                    scene.rect(middle[0] - 5, middle[1] - 11, 15, 11, "#f2c14e")
        for x, y in sorted(self.opened):
            number = rules.count_mines(self.mines, x, y, COLUMNS, ROWS)
            if number:
                scene.text(x * SIZE + SIZE / 2, y * SIZE + SIZE / 2, number, 20, COLORS[number])

    def status(self) -> str:
        if self.lost:
            return "That was a mine. N: try again"
        if self.won:
            return "All clear. You've won!"
        return f"Mines: {MINES}   flags: {len(self.flags)}" + ("   FLAG MODE" if self.flag_mode else "")


if __name__ == "__main__":
    arcade.run(Play())
