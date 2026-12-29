"""L5: play falling blocks:  py play.py     GIVEN: it uses your functions from blocks.py."""
import random
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import arcade  # noqa: E402
import blocks  # noqa: E402

SIZE = 24
COLUMNS, ROWS = 10, 20
#        size of the box, the cells in it, and the color
SHAPES = [
    (4, [(0, 1), (1, 1), (2, 1), (3, 1)], "#6bb7e0"),
    (2, [(0, 0), (1, 0), (0, 1), (1, 1)], "#f2c14e"),
    (3, [(1, 0), (0, 1), (1, 1), (2, 1)], "#b48ee0"),
    (3, [(1, 0), (2, 0), (0, 1), (1, 1)], "#58b368"),
    (3, [(0, 0), (1, 0), (1, 1), (2, 1)], "#e07a5f"),
    (3, [(0, 0), (0, 1), (1, 1), (2, 1)], "#5b8def"),
    (3, [(2, 0), (0, 1), (1, 1), (2, 1)], "#f29e4c"),
]


class Play(arcade.Game):
    title = "Falling blocks"
    width, height = COLUMNS * SIZE + 150, ROWS * SIZE
    tick_ms = 33
    help = "Left and right: move.   Up: turn.   Down: faster.   Space: drop.   P: pause   N: new game"

    def __init__(self, seed: int | None = None) -> None:
        self.rng = random.Random(seed)
        self.new_game()

    def new_game(self) -> None:
        self.well = [[""] * COLUMNS for _ in range(ROWS)]
        self.bag, self.score, self.rows, self.wait = [], 0, 0, 0
        self.over = self.paused = False
        self.next = self.from_bag()
        self.new_block()

    def from_bag(self) -> int:
        """All seven shapes, shuffled. Only when they're used up, seven new ones. So nobody waits forever for the long one."""
        if not self.bag:
            self.bag = list(range(len(SHAPES)))
            self.rng.shuffle(self.bag)
        return self.bag.pop()

    def new_block(self) -> None:
        self.size, self.cells, self.color = SHAPES[self.next]
        self.next = self.from_bag()
        self.x, self.y = (COLUMNS - self.size) // 2, -1

    @property
    def level(self) -> int:
        return 1 + self.rows // 10

    def try_to(self, cells: list[tuple[int, int]], dx: int, dy: int) -> bool:
        """The core of the game: put it there, but only if there's room."""
        room = blocks.fits(self.well, blocks.moved(cells, self.x + dx, self.y + dy))
        if room:
            self.cells, self.x, self.y = cells, self.x + dx, self.y + dy
        return room

    def down(self) -> bool:
        """One row further down, or land. True if it could still fall."""
        if self.try_to(self.cells, 0, 1):
            return True
        place = blocks.moved(self.cells, self.x, self.y)
        blocks.land(self.well, place, self.color)
        self.over = min(y for _, y in place) < 0        # something sticks out at the top
        self.well, full = blocks.clear_rows(self.well)
        self.score += blocks.points(full, self.level)
        self.rows += full
        self.new_block()
        return False

    def key(self, name: str) -> None:
        if name == "n":
            self.new_game()
        elif name == "p":
            self.paused = not self.paused
        elif self.over or self.paused:
            return
        elif name == "left":
            self.try_to(self.cells, -1, 0)
        elif name == "right":
            self.try_to(self.cells, 1, 0)
        elif name == "up":
            self.try_to(blocks.turn(self.cells, self.size), 0, 0)
        elif name == "down":
            self.down()
        elif name == "space":
            while self.down():
                pass

    def tick(self, seconds: float) -> None:
        if self.over or self.paused:
            return
        self.wait += seconds
        if self.wait > max(0.1, 0.8 - 0.07 * self.level):   # each level is a bit faster
            self.wait = 0
            self.down()

    def draw(self, scene: arcade.Scene) -> None:
        for y, row in enumerate(self.well):
            for x, color in enumerate(row):
                scene.rect(x * SIZE + 1, y * SIZE + 1, SIZE - 2, SIZE - 2, color or "#1b2a37")
        left = COLUMNS * SIZE + 75
        scene.text(left, 24, "next", 16, arcade.GREY)
        size, cells, color = SHAPES[self.next]
        for x, y in cells:
            scene.rect(left + (x - size / 2) * SIZE + 1, 48 + y * SIZE, SIZE - 2, SIZE - 2, color)
        for number, (name, value) in enumerate((("points", self.score), ("rows", self.rows), ("level", self.level))):
            scene.text(left, 160 + 70 * number, name, 16, arcade.GREY)
            scene.text(left, 184 + 70 * number, value, 24)
        if self.over:
            scene.banner("Game over. N: once more")
        elif self.paused:
            scene.banner("Pause")
        else:
            for x, y in blocks.moved(self.cells, self.x, self.y):
                if y >= 0:
                    scene.rect(x * SIZE + 1, y * SIZE + 1, SIZE - 2, SIZE - 2, self.color)


if __name__ == "__main__":
    arcade.run(Play())
