"""L21: hills out of one number:  py play.py     GIVEN: it uses your functions from hills.py.     py play.py 1234   starts with the seed 1234."""
import random
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import arcade  # noqa: E402
import hills  # noqa: E402

SIZE = 12                           # pixels per block
COLUMNS, ROWS = 56, 18              # the view from the side
MAP_ROWS = 26                       # the map below it, just as wide
TOP_OF_MAP = ROWS * SIZE + 8
LOW, HIGH = 3, 17                   # the posts are between these two heights
GAPS = [1, 2, 4, 8, 14]
COLORS = {"rock": "#7d828c", "soil": "#86603f", "grass": "#58a05a", "snow": "#f4f6f8", "brick": "#c05a44"}
# On the map: everything below this height has this color
LEVELS = [(6.5, "#3b6ea5"), (7.2, "#dcc88e"), (9, "#6fb35f"), (11, "#4c8c4a"), (13, "#8a8f98"), (99, "#f4f6f8")]


def in_one_go(colors: list[str]) -> list[tuple[int, int, str]]:
    """Neighbors with the same color become one long box: (first, how many, color). So the window has less to draw."""
    boxes = []
    for number, color in enumerate(colors):
        if boxes and boxes[-1][2] == color:
            first, many, _ = boxes[-1]
            boxes[-1] = (first, many + 1, color)
        else:
            boxes.append((number, 1, color))
    return boxes


class Play(arcade.Game):
    title = "Hills"
    width, height = COLUMNS * SIZE, TOP_OF_MAP + MAP_ROWS * SIZE
    help = "Right, left: the next seed, the one before.   R: any seed.   Up, down: posts farther apart, closer together.   Click into the hills: take a block away.   Right click: put a brick"

    def __init__(self, seed: int = 7) -> None:
        self.seed, self.gap, self.took = seed, 8, ""
        self.world = {}
        self.old = None             # for which seed and gap the world was made

    def key(self, name: str) -> None:
        self.took = ""
        if name in ("right", "left"):
            self.seed = max(self.seed + (1 if name == "right" else -1), 0)
        elif name == "r":
            self.seed = random.randrange(1000000)
        elif name in ("up", "down"):
            place = GAPS.index(self.gap) + (1 if name == "up" else -1)
            self.gap = GAPS[max(0, min(place, len(GAPS) - 1))]

    def click(self, x: int, y: int, button: str) -> None:
        if y < ROWS * SIZE:
            place = (x // SIZE, ROWS - 1 - y // SIZE)       # the screen counts from the top, the world from the bottom
            before = hills.put(self.world, place, "air" if button == "left" else "brick")
            self.took = f"     {place} was {before}"

    def draw(self, scene: arcade.Scene) -> None:
        scene.rect(0, 0, self.width, ROWS * SIZE, "#a9cbe8")
        if self.old != (self.seed, self.gap):
            self.world = {}
            heights = hills.posts(self.seed, COLUMNS // self.gap + 2, LOW, HIGH)
            self.world = hills.build(heights, COLUMNS, self.gap)
            self.old = (self.seed, self.gap)
        for y in range(ROWS):
            names = [self.world.get((x, y), "air") for x in range(COLUMNS)]
            for first, many, name in in_one_go(names):
                if name != "air":
                    scene.rect(first * SIZE, (ROWS - 1 - y) * SIZE, many * SIZE, SIZE, COLORS[name])
        wide, high = COLUMNS // self.gap + 2, MAP_ROWS // self.gap + 2
        table = hills.table_of(hills.posts(self.seed, wide * high, LOW, HIGH), wide)
        for y in range(MAP_ROWS):
            colors = []
            for x in range(COLUMNS):
                height = hills.map_height(table, x, y, self.gap)
                colors.append(next(color for limit, color in LEVELS if height < limit))
            for first, many, color in in_one_go(colors):
                scene.rect(first * SIZE, TOP_OF_MAP + y * SIZE, many * SIZE, SIZE, color)

    def status(self) -> str:
        return f"Seed: {self.seed}     a post every {self.gap} blocks     blocks in the world: {len(self.world)}{self.took}"


if __name__ == "__main__":
    arcade.run(Play(int(sys.argv[1])) if len(sys.argv) > 1 and sys.argv[1].isdecimal() else Play())
