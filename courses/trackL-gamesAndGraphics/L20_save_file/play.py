"""L20: a garden that you can save:  py play.py     GIVEN: it uses your functions from savefile.py."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import arcade  # noqa: E402
import savefile  # noqa: E402

HERE = Path(__file__).resolve().parent
COLUMNS, ROWS = "ABCD", "123"
GOAL = 100
#            coins for the seed, days until it's ripe, coins that you get for it, its color
KINDS = {"radish": (1, 1, 2, "#e0567a"), "lettuce": (3, 3, 8, "#7fd069"), "pumpkin": (8, 6, 28, "#f29e4c")}


class Play(arcade.Game):
    title = "The garden"
    width, height = 560, 430
    help = ("Arrows: choose a bed.   1, 2, 3: plant.   Space: harvest.   Enter: sleep until the next day.   "
            "K: save.   L: load.   B: load the garden of your neighbor   N: new game")

    def __init__(self, folder: Path = HERE) -> None:
        self.mine, self.neighbor = folder / "my_garden.txt", folder / "neighbor.txt"
        self.new_game()

    def new_game(self) -> None:
        self.garden: savefile.Garden = {"day": 1, "coins": 5, "beds": {}}
        self.x, self.y = 0, 0
        self.message = "Plant something: 1, 2 or 3."

    @property
    def place(self) -> str:
        return COLUMNS[self.x] + ROWS[self.y]

    def key(self, name: str) -> None:
        if name == "n":
            self.new_game()
        elif name in ("left", "right"):
            self.x = (self.x + (1 if name == "right" else -1)) % len(COLUMNS)
        elif name in ("up", "down"):
            self.y = (self.y + (1 if name == "down" else -1)) % len(ROWS)
        elif name in ("1", "2", "3"):
            self.plant(list(KINDS)[int(name) - 1])
        elif name == "space":
            self.harvest()
        elif name == "enter":
            self.sleep()
        elif name == "k":
            self.save()
        elif name == "l":
            self.load(self.mine)
        elif name == "b":
            self.load(self.neighbor)

    def plant(self, plant: str) -> None:
        price = KINDS[plant][0]
        if self.place in self.garden["beds"]:
            self.message = f"There's something in {self.place} already."
        elif self.garden["coins"] < price:
            self.message = f"A {plant} costs {price}."
        else:
            self.garden["coins"] -= price
            self.garden["beds"][self.place] = (plant, 0)
            self.message = f"You planted a {plant} in {self.place}."

    def harvest(self) -> None:
        plant, age = self.garden["beds"].get(self.place, (None, 0))
        if plant is None:
            self.message = f"There's nothing in {self.place}."
        elif age < KINDS[plant][1]:
            self.message = f"The {plant} in {self.place} isn't ripe yet: {age} of {KINDS[plant][1]} days."
        else:
            del self.garden["beds"][self.place]
            self.garden["coins"] = min(self.garden["coins"] + KINDS[plant][2], savefile.MAX_COINS)
            self.message = f"You sold a {plant} for {KINDS[plant][2]}."

    def sleep(self) -> None:
        if self.garden["day"] == savefile.MAX_DAY:
            self.message = "This is the last day. N: new game"
            return
        self.garden["day"] += 1
        beds = self.garden["beds"]
        for place, (plant, age) in beds.items():
            beds[place] = (plant, min(age + 1, savefile.MAX_AGE))
        self.message = "Good morning."

    def save(self) -> None:
        text = savefile.save_text(self.garden)
        with open(self.mine, "w", encoding="utf-8", newline="\n") as file:
            file.write(text)
        self.message = f"Saved in {self.mine.name}. Have a look at it in VS Code."

    def load(self, path: Path) -> None:
        if not path.exists():
            self.message = f"There's no {path.name} yet. K saves your garden."
            return
        with open(path, encoding="utf-8-sig", errors="replace") as file:     # a strange letter becomes a question mark, and no crash
            text = file.read()
        try:
            garden = savefile.from_text(text)
        except ValueError as error:         # the garden that you have stays as it is
            self.message = f"{path.name}, {error}"[:110]
            return
        before, self.garden = self.garden, garden
        self.message = f"Loaded {path.name}."
        new, changed, gone = savefile.compare(before["beds"], garden["beds"])
        for name, places in (("new", new), ("changed", changed), ("gone", gone)):
            if places:
                self.message += f"  {name}: {' '.join(places)}"

    def draw(self, scene: arcade.Scene) -> None:
        beds = self.garden["beds"]
        for y, row in enumerate(ROWS):
            for x, column in enumerate(COLUMNS):
                left, top = 20 + 90 * x, 20 + 110 * y
                scene.rect(left, top, 80, 98, "#6b4a2f", "#f2c14e" if (x, y) == (self.x, self.y) else "#4b3320")
                scene.text(left + 14, top + 12, column + row, 12, "#d9c3ad")
                if column + row in beds:
                    self.draw_plant(scene, *beds[column + row], left + 40, top + 58)
        for number, (plant, (price, days, sells, color)) in enumerate(KINDS.items()):
            top = 30 + 74 * number
            scene.circle(404, top + 8, 9, color)
            scene.text(480, top, f"{number + 1}: {plant}", 16)
            scene.text(480, top + 20, f"costs {price}, sells for {sells}", 12, arcade.GREY)
            scene.text(480, top + 36, f"ripe after {days} days" if days > 1 else "ripe after 1 day", 12, arcade.GREY)
        scene.text(465, 270, f"day {self.garden['day']}", 22)
        scene.text(465, 302, f"{self.garden['coins']} coins", 22, "#f2c14e")
        if self.garden["coins"] >= GOAL:
            scene.text(465, 332, "Goal reached!", 18, "#58b368")
        for number, line in enumerate(self.two_lines()):
            scene.text(self.width / 2, 376 + 24 * number, line, 14, "#f2c14e")

    def two_lines(self) -> list[str]:
        """The message, cut at a space if it's too long for one line."""
        if len(self.message) <= 66:
            return [self.message]
        cut = self.message.rfind(" ", 0, 66)
        cut = cut if cut > 0 else 66
        return [self.message[:cut], self.message[cut:].strip()]

    def draw_plant(self, scene: arcade.Scene, plant: str, age: int, x: float, y: float) -> None:
        _, days, _, color = KINDS[plant]
        grown = min(age / days, 1)          # from 0 (a seed) to 1 (ripe)
        for dx in (-1, 1):
            scene.line(x, y + 14, x + dx * (4 + 10 * grown), y + 6 - 22 * grown, "#58b368", 3)
        if grown == 1:
            scene.circle(x, y + 8, {"radish": 11, "lettuce": 16, "pumpkin": 21}[plant], color)
            scene.text(x, y + 9, "ripe", 11, arcade.DARK)
        else:
            scene.text(x, y + 28, f"{age} of {days}", 12)

    def status(self) -> str:
        return f"Bed {self.place}     goal: {GOAL} coins, in as few days as you can"


if __name__ == "__main__":
    arcade.run(Play())
