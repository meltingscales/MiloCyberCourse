"""L17, version A: play Bubbles:  py play.py     GIVEN: it uses your functions from bubbles.py and paint.py."""
import random
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
import arcade  # noqa: E402
import bubbles  # noqa: E402
import paint  # noqa: E402

SIZE = 48
COLUMNS, ROWS = 12, 9
SMALL = 6       # the picture behind the bubbles is painted with squares of this size
BAR = 34
COLORS = {"red": (228, 87, 86), "blue": (76, 142, 218), "yellow": (242, 193, 78)}
BLACK, WHITE, RED, GREEN = (20, 32, 43), (255, 255, 255), (228, 87, 86), (88, 179, 104)
# The picture behind the bubbles, one letter for each of its pixels. Paint your own if you like.
PAINTS = {"s": (252, 176, 98), "p": (232, 122, 106), "o": (255, 236, 170), "w": (52, 102, 150), "l": (112, 164, 200),
          "g": (58, 138, 84), "b": (120, 78, 48), "y": (236, 206, 140), "c": (255, 214, 190)}
PICTURE = [[PAINTS[letter] for letter in row] for row in (
    "ppppppppppppppppppppp",
    "pppcccppppppppppppppp",
    "ppcccccppppppppggpggp",
    "pppppppppppppggpgbgpg",
    "sssssssssssssspggbggs",
    "sssooossssssssgssbsgs",
    "ssooooosssscccsssbsss",
    "sooooooosscccccssbsss",
    "sooooooossssssssbbsss",
    "ssooooossssssssybbyss",
    "wwoooowwwwwwwyyyyyyyy",
    "wwwllwwwwwwyyyyyyyyyy",
    "wwllllwwwwwwwyyyyyyyy",
    "wwwllwwwllwwwwwwyyyyy",
    "wwwwwwwwwwwwwwllwwwww",
)]


def hexa(color: tuple[int, int, int]) -> str:
    """(255, 0, 16) becomes "#ff0010", the way in which the window wants it."""
    return "#%02x%02x%02x" % color


class Play(arcade.Game):
    title = "Bubbles"
    width, height = COLUMNS * SIZE, ROWS * SIZE + BAR
    help = "Click on two or more bubbles of the same color that hang together.   R: a new game"

    def __init__(self, seed: int | None = None) -> None:
        self.rng = random.Random(seed)
        self.new_game()

    def new_game(self) -> None:
        self.board = [[self.rng.choice(list(COLORS)) for _ in range(COLUMNS)] for _ in range(ROWS)]
        self.clicks, self.rules_work = 0, True

    def left(self) -> int:
        return sum(color != "" for row in self.board for color in row)

    def click(self, x: int, y: int, button: str) -> None:
        self.rules_work = False         # until pop comes back: then the line under the picture is about pop, and not about paint.py
        after = bubbles.pop(self.board, x // SIZE, y // SIZE)
        self.rules_work = True
        if after != self.board:
            self.board = after
            self.clicks += 1

    def key(self, name: str) -> None:
        if name == "r":
            self.new_game()

    def draw(self, scene: arcade.Scene) -> None:
        places = [(x, y, color) for y, row in enumerate(self.board) for x, color in enumerate(row) if color]
        for x, y, color in places:
            scene.circle((x + 0.5) * SIZE, (y + 0.5) * SIZE, 21, hexa(COLORS[color]))
        if not self.rules_work:
            return
        # From here on, the functions from paint.py do the work. Until they're written, the bubbles are flat.
        for x, y, color in places:
            for number in range(6):         # six circles, one in the other, each one a bit lighter
                shift = number * 1.6
                scene.circle((x + 0.5) * SIZE - shift, (y + 0.5) * SIZE - shift, 21 - number * 3.2, hexa(paint.mix(COLORS[color], WHITE, number * 0.11)))
        cleared = 1 - self.left() / (COLUMNS * ROWS)
        for strip in range(int(self.width / 8 * cleared)):
            scene.rect(strip * 8, ROWS * SIZE + 4, 8, BAR - 4, hexa(paint.mix(RED, GREEN, strip * 8 / self.width)))
        wide, high, per_place = COLUMNS * SIZE // SMALL, ROWS * SIZE // SMALL, SIZE // SMALL
        for y in range(high):
            for x in range(wide):
                if not self.board[y // per_place][x // per_place]:
                    scene.rect(x * SMALL, y * SMALL, SMALL, SMALL, hexa(paint.behind(PICTURE, x, y, wide, high)))

    def status(self) -> str:
        text = f"Bubbles left: {self.left()}     clicks: {self.clicks}"
        if self.rules_work and bubbles.is_over(self.board):
            text = f"All gone, in {self.clicks} clicks! Press R." if self.left() == 0 else f"Over: nothing can pop any more, and {self.left()} are left. Press R."
        return text


if __name__ == "__main__":
    arcade.run(Play())
