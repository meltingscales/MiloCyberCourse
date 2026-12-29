"""L3: play the crates game:  py play.py     GIVEN: it uses your functions from crates.py."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import arcade  # noqa: E402
import crates  # noqa: E402

SIZE = 48
# #  a wall    .  a goal    $  a crate    *  a crate on a goal    @  the player    Everything else is floor.
# Make a level of your own: add one to the list. It needs a wall all around, and as many crates as goals.
LEVELS = [
    ["##########",
     "#        #",
     "#  $  .  #",
     "#   @    #",
     "#        #",
     "#        #",
     "##########"],
    ["##########",
     "#   #    #",
     "# $ #  . #",
     "#   $  . #",
     "# @ #    #",
     "#   #    #",
     "##########"],
    ["##########",
     "#   .    #",
     "# $ ##$  #",
     "#.  @  . #",
     "#  $ ##  #",
     "#        #",
     "##########"],
    ["##########",
     "#  .#    #",
     "# $   $  #",
     "#  .# #  #",
     "## ## #$ #",
     "#  @  .  #",
     "##########"],
]


def read_level(rows: list[str]) -> tuple[dict, dict]:
    """The picture made of text becomes the two dictionaries that crates.py explains."""
    found = {}
    for y, row in enumerate(rows):
        for x, sign in enumerate(row):
            found.setdefault(sign, set()).add((x, y))
    both = found.get("*", set())
    level = {"walls": found["#"], "goals": found.get(".", set()) | both}
    return level, {"player": min(found["@"]), "crates": found.get("$", set()) | both}


class Play(arcade.Game):
    title = "Crates"
    width, height = 10 * SIZE, 7 * SIZE
    help = "Arrow keys: walk and push.   U: undo   R: start this level again   N: next level"

    def __init__(self, number: int = 0) -> None:
        self.start(number)

    def start(self, number: int) -> None:
        self.number = number % len(LEVELS)
        self.level, state = read_level(LEVELS[self.number])
        self.history = [state]

    def key(self, name: str) -> None:
        if name in crates.DIRECTIONS:
            after = crates.move(self.level, self.history[-1], name)
            if after != self.history[-1]:
                self.history.append(after)
        elif name == "u":
            crates.undo(self.history)
        elif name == "r":
            self.start(self.number)
        elif name == "n":
            self.start(self.number + 1)

    def draw(self, scene: arcade.Scene) -> None:
        state = self.history[-1]
        scene.rect(0, 0, self.width, self.height, "#2b3d4d")
        for x, y in self.level["walls"]:
            scene.rect(x * SIZE, y * SIZE, SIZE, SIZE, "#5b6f80", "#2b3d4d")
        for x, y in self.level["goals"]:
            scene.circle(x * SIZE + SIZE / 2, y * SIZE + SIZE / 2, 9, "#f2c14e")
        for x, y in state["crates"]:
            color = "#58b368" if (x, y) in self.level["goals"] else "#b9803f"
            scene.rect(x * SIZE + 5, y * SIZE + 5, SIZE - 10, SIZE - 10, color, "#14202b")
            scene.line(x * SIZE + 13, y * SIZE + 13, (x + 1) * SIZE - 13, (y + 1) * SIZE - 13, "#14202b")
            scene.line(x * SIZE + 13, (y + 1) * SIZE - 13, (x + 1) * SIZE - 13, y * SIZE + 13, "#14202b")
        x, y = state["player"]
        scene.circle(x * SIZE + SIZE / 2, y * SIZE + SIZE / 2, 17, "#6bb7e0")
        scene.circle(x * SIZE + SIZE / 2 - 6, y * SIZE + SIZE / 2 - 4, 3, "#14202b")
        scene.circle(x * SIZE + SIZE / 2 + 6, y * SIZE + SIZE / 2 - 4, 3, "#14202b")
        if len(self.history) > 1 and crates.is_solved(self.level, state):
            scene.banner("Solved! Press N for the next level.")

    def status(self) -> str:
        return f"Level {self.number + 1} of {len(LEVELS)}     steps: {len(self.history) - 1}"


if __name__ == "__main__":
    arcade.run(Play())
