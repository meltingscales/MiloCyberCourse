"""L7: watch Life:  py play.py     GIVEN: it uses your functions from life.py."""
import random
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import arcade  # noqa: E402
import life  # noqa: E402

SIZE = 12
COLUMNS, ROWS = 60, 40
PATTERNS = {
    "1": ("a block, a blinker and a toad", 25, 18, ["##........#",
                                                    "##........#.....###",
                                                    "..........#....###."]),
    "2": ("a glider", 3, 3, [".#.", "..#", "###"]),
    "3": ("five cells that keep busy for more than 1,000 generations", 29, 19, [".##", "##.", ".#."]),
    "4": ("a gun that shoots gliders", 2, 2, ["........................#...........",
                                              "......................#.#...........",
                                              "............##......##............##",
                                              "...........#...#....##............##",
                                              "##........#.....#...##..............",
                                              "##........#...#.##....#.#...........",
                                              "..........#.....#.......#...........",
                                              "...........#...#....................",
                                              "............##......................"]),
}


class Play(arcade.Game):
    title = "Life"
    width, height = COLUMNS * SIZE, ROWS * SIZE
    tick_ms = 100               # ten generations per second
    help = "Click: a cell on or off.   Space: run and stop   S: one step   C: empty   R: by chance   1, 2, 3, 4: patterns"

    def __init__(self, seed: int | None = None) -> None:
        self.rng = random.Random(seed)
        self.alive, self.running, self.generation, self.name = set(), False, 0, "an empty board"

    def step(self) -> None:
        self.alive = life.next_generation(self.alive, COLUMNS, ROWS)
        self.generation += 1

    def click(self, x: int, y: int, button: str) -> None:
        self.alive = self.alive ^ {(x // SIZE, y // SIZE)}

    def key(self, name: str) -> None:
        if name == "space":
            self.running = not self.running
        elif name == "s":
            self.running = False
            self.step()
        elif name in ("c", "r") or name in PATTERNS:
            self.generation, self.running, self.alive, self.name = 0, False, set(), "an empty board"
            if name == "r":
                self.name = "by chance"
                self.alive = {(x, y) for x in range(COLUMNS) for y in range(ROWS) if self.rng.random() < 0.25}
            elif name in PATTERNS:
                self.name, left, top, rows = PATTERNS[name]
                self.alive = life.cells_from_picture(rows, left, top, COLUMNS, ROWS)

    def tick(self, seconds: float) -> None:
        if self.running:
            self.step()

    def draw(self, scene: arcade.Scene) -> None:
        for x in range(COLUMNS + 1):
            scene.line(x * SIZE, 0, x * SIZE, self.height, "#1d2d3a", 1)
        for y in range(ROWS + 1):
            scene.line(0, y * SIZE, self.width, y * SIZE, "#1d2d3a", 1)
        for x, y in sorted(self.alive):
            scene.rect(x * SIZE + 1, y * SIZE + 1, SIZE - 2, SIZE - 2, "#7ddf9a")

    def status(self) -> str:
        return f"{self.name}     generation {self.generation}     alive: {len(self.alive)}" + ("" if self.running else "     (stopped)")


if __name__ == "__main__":
    arcade.run(Play())
