"""L19: trade at the market:  py play.py     GIVEN: it uses your functions from backpack.py."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import arcade  # noqa: E402
import backpack  # noqa: E402

SLOTS = 4
FOOD_NEEDED = 3
#         you pay, how many, you get, how many
OFFERS = [("shell", 2, "bread", 1),
          ("shell", 3, "rope", 2),
          ("rope", 1, "bread", 2),
          ("rope", 4, "wood", 3),
          ("wood", 6, "raft", 1)]
SELLERS = ["the baker", "the rope maker", "the hungry sailor", "the carpenter", "the boat builder"]


def is_food(thing: str) -> bool:
    return thing == "bread"


def is_raft(thing: str) -> bool:
    return thing == "raft"


def draw_thing(scene: arcade.Scene, thing: str, x: float, y: float) -> None:
    """A small picture of a thing, about 30 pixels wide. x and y are the middle."""
    if thing == "shell":
        scene.circle(x, y, 13, "#f7dfc8")
        for dx in (-7, 0, 7):
            scene.line(x, y + 10, x + dx, y - 8, "#d99873")
    elif thing == "rope":
        for radius, color in ((14, "#c9a15a"), (10, "#7d5f2c"), (8, "#c9a15a"), (4, "#7d5f2c")):
            scene.circle(x, y, radius, color)
    elif thing == "bread":
        scene.line(x - 8, y, x + 8, y, "#c77f3a", 18)
        for dx in (-6, 1, 8):
            scene.line(x + dx - 2, y + 4, x + dx + 2, y - 5, "#f6dcae")
    elif thing == "wood":
        for dy in (-9, 0, 9):
            scene.line(x - 11, y + dy, x + 11, y + dy, "#a4703f", 7)
            scene.circle(x + 12, y + dy, 3, "#e8c79a")
    elif thing == "raft":
        scene.line(x - 13, y + 10, x + 13, y + 10, "#a4703f", 6)
        scene.line(x, y + 8, x, y - 14, "#e8c79a", 2)
        scene.rect(x + 2, y - 13, 12, 14, "#f4f6f8")


class Play(arcade.Game):
    title = "The market"
    width, height = 560, 430
    help = "Space: pick up a shell.   1 to 5: trade.   Click on a slot: throw one of these away.   N: new game"

    def __init__(self) -> None:
        self.new_game()

    def new_game(self) -> None:
        self.pack: backpack.Pack = [None] * SLOTS
        self.moves, self.food, self.done = 0, 0, False
        self.message = "You want to leave the island. Collect shells, and trade them."

    def key(self, name: str) -> None:
        if name == "n":
            self.new_game()
        elif self.done:
            return
        elif name == "space":
            if backpack.put_in(self.pack, "shell"):
                self.after_a_move("You found a shell.")
            else:
                self.message = "No room for one more shell. It stays on the beach."
        elif name in ("1", "2", "3", "4", "5"):
            self.deal(int(name) - 1)

    def deal(self, number: int) -> None:
        pay, price, get, many = OFFERS[number]
        new = backpack.trade(self.pack, OFFERS[number])
        if new is None:
            have = backpack.how_many(self.pack, lambda thing: thing == pay)
            why = f"you have {have} {pay}, and it costs {price}" if have < price else f"there's no room for {many} {get}"
            self.message = f"No deal: {why}. Your backpack is as it was."
        else:
            self.pack = new
            self.after_a_move(f"{price} {pay} for {many} {get}: done.")

    def after_a_move(self, message: str) -> None:
        self.moves += 1
        self.message = message
        self.food = backpack.how_many(self.pack, is_food)
        self.done = self.food >= FOOD_NEEDED and backpack.how_many(self.pack, is_raft) >= 1

    def click(self, x: int, y: int, button: str) -> None:
        number = (x - 20) // 130
        slot = self.pack[number] if y >= 290 and 0 <= number < SLOTS else None
        if slot is not None and not self.done:
            thing = slot[0]
            backpack.take_away(self.pack, thing, 1)
            self.after_a_move(f"You threw one {thing} away.")

    def draw(self, scene: arcade.Scene) -> None:
        for number, (pay, price, get, many) in enumerate(OFFERS):
            y = 32 + 46 * number
            scene.rect(20, y - 20, 520, 40, "#1f3140")
            scene.text(44, y, number + 1, 20, "#f2c14e")
            scene.text(150, y, SELLERS[number], 16)
            scene.text(270, y, price, 18)
            draw_thing(scene, pay, 300, y)
            scene.text(365, y, "for", 15, arcade.GREY)
            scene.text(420, y, many, 18)
            draw_thing(scene, get, 450, y)
        scene.text(self.width / 2, 263, self.message, 15, "#f2c14e")
        for number, slot in enumerate(self.pack):
            left = 20 + 130 * number
            scene.rect(left, 290, 120, 120, "#1f3140", "#5a6975")
            scene.text(left + 14, 304, number, 13, arcade.GREY)
            if slot is not None:
                draw_thing(scene, slot[0], left + 60, 330)
                scene.text(left + 60, 366, slot[0], 15)
                scene.text(left + 60, 391, f"{slot[1]} of {backpack.LIMIT}", 16, "#f2c14e" if slot[1] == backpack.LIMIT else arcade.LIGHT)
        if self.done:
            scene.banner(f"You sail away, after {self.moves} moves!")

    def status(self) -> str:
        return f"You need: a raft, and {FOOD_NEEDED} bread (you have {self.food}).     Moves: {self.moves}"


if __name__ == "__main__":
    arcade.run(Play())
