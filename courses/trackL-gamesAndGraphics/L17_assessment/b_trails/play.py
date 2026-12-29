"""L17, version B: play Trails:  py play.py     GIVEN: it uses your functions from trails.py and paint.py."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
import arcade  # noqa: E402
import paint  # noqa: E402
import trails  # noqa: E402

SIZE = 22
COLUMNS, ROWS = 28, 20
SECONDS = 0.14      # for one step. Smaller: faster
COLORS = {"you": "#f2c14e", "computer": "#6bb7e0"}
LIT = {"you": "#4a4632", "computer": "#28455a"}
BACK = {"left": "right", "right": "left", "up": "down", "down": "up"}


class Play(arcade.Game):
    title = "Trails"
    width, height = COLUMNS * SIZE, ROWS * SIZE
    tick_ms = 30
    help = "Arrow keys: start, and turn.   R: a new game.   You are yellow."

    def __init__(self) -> None:
        self.points = {"you": 0, "computer": 0}
        self.new_game()

    def new_game(self) -> None:
        self.trails = {"you": [(7, 10)], "computer": [(20, 9)]}
        self.directions = {"you": "right", "computer": "left"}
        self.wanted, self.running, self.waited, self.winner, self.endless = "right", False, 0, None, False
        self.rules_work = True

    def key(self, name: str) -> None:
        if name == "r":
            self.new_game()
        elif name in BACK and self.winner is None:
            self.running = True
            if name != BACK[self.directions["you"]]:    # nobody can turn around on the spot
                self.wanted = name

    def tick(self, seconds: float) -> None:
        if not self.running:
            return
        self.waited += seconds
        if self.waited < SECONDS:
            return
        self.rules_work = False         # until the step is done: then the line under the picture is about the rules, and not about paint.py
        try:                    # if a function isn't right yet, nothing changes, and the line under the picture says so
            directions = {"you": self.wanted, "computer": trails.best_direction("computer", self.trails, COLUMNS, ROWS)}
            after = trails.drive(self.trails, directions)
            winner = trails.result(after, COLUMNS, ROWS)
        except KeyboardInterrupt:       # the workbench stops a loop that never ends. Don't start it again at once
            self.running, self.endless = False, True
            raise
        self.trails, self.directions, self.winner, self.waited = after, directions, winner, 0
        self.rules_work = True
        if self.winner is not None:
            self.running = False
            if self.winner in self.points:
                self.points[self.winner] += 1

    def draw(self, scene: arcade.Scene) -> None:
        for number in range(1, COLUMNS):
            scene.line(number * SIZE, 0, number * SIZE, self.height, "#1c2c3a", 1)
        for number in range(1, ROWS):
            scene.line(0, number * SIZE, self.width, number * SIZE, "#1c2c3a", 1)
        self.draw_trails(scene, gliding=False)
        if not self.rules_work:
            return
        # From here on, the functions from paint.py do the work. Until they're written, there's no light, and the drivers jump.
        blocked = set(self.trails["you"]) | set(self.trails["computer"])
        for name, trail in self.trails.items():
            for x, y in paint.headlight(trail[-1], trails.DIRECTIONS[self.directions[name]], blocked, COLUMNS, ROWS):
                scene.rect(x * SIZE + 1, y * SIZE + 1, SIZE - 2, SIZE - 2, LIT[name])
        for name, trail in self.trails.items():
            if len(trail) > 1:          # cover the newest place again: the driver is still on the way to it
                x, y = trail[-1]
                scene.rect(x * SIZE + 1, y * SIZE + 1, SIZE - 2, SIZE - 2, LIT[name])
        self.draw_trails(scene, gliding=True)
        if self.winner is not None:
            scene.banner({"you": "You win!", "computer": "The computer wins.", "draw": "Both crashed: a draw."}[self.winner] + "   R: again")

    def draw_trails(self, scene: arcade.Scene, gliding: bool) -> None:
        def middle(place: tuple[float, float]) -> tuple[float, float]:
            return (place[0] + 0.5) * SIZE, (place[1] + 0.5) * SIZE
        for name, trail in self.trails.items():
            head = trail[-1]
            if gliding and len(trail) > 1:
                head = paint.between(trail[-2], trail[-1], min(self.waited / SECONDS, 1) if self.running else 1)
            points = [middle(place) for place in [*trail[:-1], head]]
            for (x1, y1), (x2, y2) in zip(points, points[1:]):
                scene.line(x1, y1, x2, y2, COLORS[name], 10)
            x, y = points[-1]
            scene.circle(x, y, 9, COLORS[name], "#ffffff")
            scene.circle(x, y, 4, "#14202b")

    def status(self) -> str:
        text = f"You {self.points['you']} : {self.points['computer']} computer"
        if self.endless:
            return "One of your functions never ended. The terminal says which one."
        if self.winner is not None:
            return text + {"you": "     You win!", "computer": "     The computer wins.", "draw": "     A draw."}[self.winner]
        return text if self.running else text + "     Press an arrow key to start."


if __name__ == "__main__":
    arcade.run(Play())
