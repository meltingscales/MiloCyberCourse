"""L18: run and jump:  py play.py     GIVEN: it uses your functions from jump.py."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import arcade  # noqa: E402
import jump  # noqa: E402

SIZE = 28                   # pixels per cell
RUN, JUMP = 6, 12           # cells per second
LONGEST = 0.05              # one step is never longer than this, in cells
SLOW = 0.2                  # seconds per picture, if you play with "bad steps"

# "#" ground, "." air, "S" you start here, "o" a coin, "F" the flag. Build your own: all texts of a level need the same length.
LEVELS = [
    ["..........................",
     "..........................",
     "..........................",
     ".................o......F.",
     "....................######",
     ".....o..........###.......",
     "....###.......o...........",
     "............###...........",
     "o.........#...............",
     "###....................o..",
     "S....##...o........##.....",
     "##########..###..#########"],
    ["..........................",
     "F.......o.................",
     "###....###....o...........",
     ".............###..........",
     "..................###.....",
     "..........................",
     ".....................o.###",
     "..o.......................",
     ".####.....##..#......##...",
     "......#..................o",
     "S.........o....#...##..###",
     "####..########...........#"],
]


class Play(arcade.Game):
    title = "Jump"
    width, height = 26 * SIZE, 12 * SIZE
    tick_ms = 16                # about 60 pictures per second
    help = "Left and right (or A and D): run.   Space: jump.   R: from the start.   N: next level.   C: show the cells that you touch.   B: bad steps"

    def __init__(self, number: int = 1) -> None:
        self.number, self.show_cells, self.bad = number - 1, False, False
        self.held = set()
        self.start()

    def start(self) -> None:
        self.level = LEVELS[self.number]
        self.coins = {place for place in self.places("o")}
        self.flag = self.places("F")[0]
        self.back()

    def places(self, letter: str) -> list[tuple[int, int]]:
        return [(column, row) for row, line in enumerate(self.level) for column, cell in enumerate(line) if cell == letter]

    def back(self) -> None:
        """To the start of the level. The coins that you have stay yours."""
        column, row = self.places("S")[0]
        self.x, self.y = column + 0.1, row + 0.05
        self.speed, self.waited, self.won = 0.0, 0.0, False

    def key(self, name: str) -> None:
        if name == "r":
            self.start()
        elif name == "n":
            self.number = (self.number + 1) % len(LEVELS)
            self.start()
        elif name == "c":
            self.show_cells = not self.show_cells
        elif name == "b":
            self.bad = not self.bad
        elif name in ("space", "up", "w") and not self.won and jump.on_ground(self.level, self.x, self.y):
            self.speed = -JUMP              # minus is up
        self.held.add({"a": "left", "d": "right"}.get(name, name))

    def key_up(self, name: str) -> None:
        self.held.discard({"a": "left", "d": "right"}.get(name, name))

    def tick(self, seconds: float) -> None:
        if self.won:
            return
        if self.bad:                        # a slow computer that takes the whole way at once
            self.waited += seconds
            if self.waited >= SLOW:
                self.move(self.waited, 1)
                self.waited = 0.0
            return
        self.move(seconds, int(max(abs(self.speed), jump.FASTEST) * seconds / LONGEST) + 1)

    def move(self, seconds: float, steps: int) -> None:
        self.speed = jump.fall(self.speed, seconds)
        way = ("right" in self.held) - ("left" in self.held)        # 1, -1 or 0
        for _ in range(steps):
            dy = self.speed * seconds / steps
            old = self.y
            self.x, self.y = jump.step(self.level, self.x, self.y, way * RUN * seconds / steps, dy)
            if dy != 0 and self.y == old:
                self.speed = 0.0            # there's something under your feet, or above your head
            self.look_around()

    def look_around(self) -> None:
        for column in jump.cells(self.x, jump.WIDE):
            for row in jump.cells(self.y, jump.HIGH):
                self.coins.discard((column, row))
                if (column, row) == self.flag and not self.coins:
                    self.won = True
        if self.y > len(self.level) + 1:
            self.back()

    def draw(self, scene: arcade.Scene) -> None:
        for column, row in self.places("#"):
            scene.rect(column * SIZE, row * SIZE, SIZE, SIZE, "#5b4a3a")
            if row == 0 or self.level[row - 1][column] != "#":
                scene.rect(column * SIZE, row * SIZE, SIZE, 7, "#58b368")
        for column, row in sorted(self.coins):
            scene.circle((column + 0.5) * SIZE, (row + 0.5) * SIZE, 8, "#f2c14e")
        left, top = self.flag[0] * SIZE, self.flag[1] * SIZE
        scene.line(left + 8, top + 2, left + 8, top + SIZE, "#f4f6f8", 3)
        scene.rect(left + 9, top + 3, 15, 11, "#8a99a6" if self.coins else "#e07a5f")
        left, top = self.x * SIZE, self.y * SIZE
        scene.rect(left, top, jump.WIDE * SIZE, jump.HIGH * SIZE, "#6bb7e0")
        for eye in (0.28, 0.62):
            scene.circle(left + eye * jump.WIDE * SIZE + 1, top + 8, 2.5, "#14202b")
        if self.won:
            scene.banner("You've made it! N: next level")
        elif self.show_cells:
            for column in jump.cells(self.x, jump.WIDE):
                for row in jump.cells(self.y, jump.HIGH):
                    left, right, top, bottom = column * SIZE + 1, column * SIZE + SIZE - 1, row * SIZE + 1, row * SIZE + SIZE - 1
                    for x1, y1, x2, y2 in ((left, top, right, top), (left, bottom, right, bottom), (left, top, left, bottom), (right, top, right, bottom)):
                        scene.line(x1, y1, x2, y2, "#f2c14e")

    def status(self) -> str:
        bad = "     BAD STEPS: 5 long steps per second" if self.bad else ""
        return f"Level {self.number + 1}     coins left: {len(self.coins)}     speed: {self.speed:.0f}{bad}"


if __name__ == "__main__":
    arcade.run(Play())
