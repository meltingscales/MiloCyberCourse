"""L22: dig and build:  py play.py     GIVEN: it uses your functions from digger.py.     py play.py 5   starts another world."""
import math
import random
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import arcade  # noqa: E402
import digger  # noqa: E402

SIZE = 24                               # pixels per block
RUN, JUMP, GRAVITY, FASTEST = 5, 9, 25, -14     # blocks per second. y grows up, so falling is below 0
LONGEST = 0.05                          # one step is never longer than this
FAR = 4.5                               # so far reaches your arm
EYE = (0.35, 0.65)                      # from the corner of your body to your eye
COLORS = {"rock": "#7d828c", "soil": "#86603f", "grass": "#58a05a", "base": "#3a4048", "gem": "#7fe0d6", "brick": "#c05a44"}


def make_world(seed: int) -> digger.World:
    """Hills as in L21, a floor that nobody can dig, four gems deep down, and one that floats in the air."""
    rng = random.Random(seed)
    posts = [rng.uniform(6, 11) for _ in range(digger.COLUMNS // 8 + 2)]
    world: digger.World = {}
    for x in range(digger.COLUMNS):
        height = int(posts[x // 8] * (1 - x % 8 / 8) + posts[x // 8 + 1] * (x % 8 / 8))
        for y in range(height):
            world[(x, y)] = "base" if y == 0 else "grass" if y == height - 1 else "soil" if y == height - 2 else "rock"
    for quarter in range(4):
        world[(rng.randrange(quarter * 8 + 1, quarter * 8 + 7), rng.randrange(1, 5))] = "gem"
    world[(rng.randrange(6, 26), 17)] = "gem"
    return world


class Play(arcade.Game):
    title = "Digger"
    width, height = digger.COLUMNS * SIZE, digger.ROWS * SIZE
    tick_ms = 25                # about 40 pictures per second
    help = "A, D: run.   W or space: jump.   Left, right: turn your arm.   F: dig.   E: build.   Or click: dig there.   Right click: build there.   N: a new world"

    def __init__(self, seed: int = 1) -> None:
        self.seed = seed
        self.held = set()
        self.start()

    def start(self) -> None:
        self.world = make_world(self.seed)
        self.x, self.y, self.speed = 2.15, float(digger.ROWS - 4), 0.0
        self.angle, self.bricks, self.gems = -30.0, 5, 0
        self.said = ""

    # ---- your arm ----
    def eye(self) -> digger.Point:
        return self.x + EYE[0], self.y + EYE[1]

    def target(self) -> tuple[digger.Arrow, digger.Hit | None]:
        way = digger.aim(self.angle)
        return way, digger.look(self.world, self.eye(), way, FAR)

    def dig(self) -> None:
        _, hit = self.target()
        if hit is None:
            self.said = "Nothing is near enough."
            return
        name = self.world[hit[0]]
        if name == "base":
            self.said = "Nobody can dig that."
            return
        del self.world[hit[0]]
        if name == "gem":
            self.gems += 1
        else:
            self.bricks += 1
        self.said = f"You got: {name}"

    def build(self) -> None:
        way, hit = self.target()
        if hit is None:
            self.said = "Nothing is near enough to build on."
            return
        place = digger.in_front(hit[0], hit[1], way)
        if not self.bricks:
            self.said = "You have no bricks left. Dig first."
        elif digger.may_build(self.world, place, (self.x, self.y)):
            self.world[place] = "brick"
            self.bricks -= 1
            self.said = ""
        else:
            self.said = "You can't build here."

    # ---- keys and mouse ----
    def key(self, name: str) -> None:
        if name == "n":
            self.seed += 1
            self.start()
        elif name == "f":
            self.dig()
        elif name == "e":
            self.build()
        elif name in ("space", "w", "up") and not self.room(self.x, self.y - 0.05):
            self.speed = JUMP
        self.held.add(name)

    def key_up(self, name: str) -> None:
        self.held.discard(name)

    def click(self, x: int, y: int, button: str) -> None:
        eye_x, eye_y = self.eye()
        self.angle = math.degrees(math.atan2(digger.ROWS - y / SIZE - eye_y, x / SIZE - eye_x))    # the angle to where you clicked
        if button == "left":
            self.dig()
        else:
            self.build()

    # ---- your body: L18, but upside down, because y grows up ----
    def room(self, x: float, y: float) -> bool:
        for column in range(math.floor(x), math.floor(x + digger.WIDE) + 1):
            if not 0 <= column < digger.COLUMNS:
                return False
            for row in range(math.floor(y), math.floor(y + digger.HIGH) + 1):
                if (column, row) in self.world:
                    return False
        return True

    def tick(self, seconds: float) -> None:
        self.angle += 120 * seconds * (("left" in self.held) - ("right" in self.held))
        self.speed = max(self.speed - GRAVITY * seconds, FASTEST)
        way = ("d" in self.held) - ("a" in self.held)
        steps = int(-FASTEST * seconds / LONGEST) + 1
        for _ in range(steps):
            dx, dy = way * RUN * seconds / steps, self.speed * seconds / steps
            if self.room(self.x + dx, self.y):
                self.x += dx
            if self.room(self.x, self.y + dy):
                self.y += dy
            else:
                self.speed = 0.0

    # ---- the picture ----
    def draw(self, scene: arcade.Scene) -> None:
        def place_on_screen(x: float, y: float) -> tuple[float, float]:
            return x * SIZE, (digger.ROWS - y) * SIZE       # the ONLY place that knows that the screen counts down

        scene.rect(0, 0, self.width, self.height, "#22344a")
        for (x, y), name in sorted(self.world.items()):
            left, top = place_on_screen(x, y + 1)           # a block's top edge is at y + 1
            scene.rect(left, top, SIZE, SIZE, COLORS[name], "#2b3440")
            if name == "gem":
                scene.circle(left + SIZE / 2, top + SIZE / 2, 5, "#f4f6f8")
        left, top = place_on_screen(self.x, self.y + digger.HIGH)
        scene.rect(left, top, digger.WIDE * SIZE, digger.HIGH * SIZE, "#f2c14e")
        eye_x, eye_y = place_on_screen(*self.eye())
        scene.circle(eye_x, eye_y, 3, "#14202b")
        if self.gems == 5:
            scene.banner("You have all five gems! N: a new world")
            return
        way = digger.aim(self.angle)
        end_x, end_y = place_on_screen(self.x + EYE[0] + way[0] * FAR, self.y + EYE[1] + way[1] * FAR)
        scene.line(eye_x, eye_y, end_x, end_y, "#8a99a6", 1)
        hit = digger.look(self.world, self.eye(), way, FAR)
        if hit is None:
            return
        self.frame(scene, *place_on_screen(hit[0][0], hit[0][1] + 1), "#ffffff")
        end_x, end_y = place_on_screen(self.x + EYE[0] + way[0] * hit[2], self.y + EYE[1] + way[1] * hit[2])
        scene.circle(end_x, end_y, 4, "#ffffff")
        free = digger.in_front(hit[0], hit[1], way)
        color = "#7be08a" if digger.may_build(self.world, free, (self.x, self.y)) else "#e07a5f"
        self.frame(scene, *place_on_screen(free[0], free[1] + 1), color)

    def frame(self, scene: arcade.Scene, left: float, top: float, color: str) -> None:
        right, bottom = left + SIZE - 1, top + SIZE - 1
        for x1, y1, x2, y2 in ((left, top, right, top), (left, bottom, right, bottom), (left, top, left, bottom), (right, top, right, bottom)):
            scene.line(x1, y1, x2, y2, color, 2)

    def status(self) -> str:
        return f"Gems: {self.gems} of 5     bricks: {self.bricks}     {self.said}"


if __name__ == "__main__":
    arcade.run(Play(int(sys.argv[1])) if len(sys.argv) > 1 and sys.argv[1].isdecimal() else Play())
