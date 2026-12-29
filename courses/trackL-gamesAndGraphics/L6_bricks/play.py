"""L6: play bricks:  py play.py     GIVEN: it uses your functions from bricks.py."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import arcade  # noqa: E402
import bricks  # noqa: E402

COLORS = ["#e07a5f", "#f29e4c", "#f2c14e", "#58b368", "#6bb7e0"]
BALL, SPEED = 12, 300           # pixels, and pixels per second
PADDLE_WIDTH, PADDLE_TOP, PADDLE_SPEED = 90, 370, 420


class Play(arcade.Game):
    title = "Bricks"
    width, height = 480, 400
    tick_ms = 16                # about 60 pictures per second
    help = "Space: start the ball.   Left and right (or A and D): move the paddle.   N: new game"

    def __init__(self) -> None:
        self.new_game()

    def new_game(self) -> None:
        self.bricks = {(10 + 58 * column, 40 + 24 * row, 54, 20): COLORS[row] for row in range(5) for column in range(8)}
        self.balls, self.score = 3, 0
        self.held = set()
        self.paddle = (self.width - PADDLE_WIDTH) / 2
        self.new_ball()

    def new_ball(self) -> None:
        self.flying = False
        self.x, self.y = self.paddle + PADDLE_WIDTH / 2 - BALL / 2, PADDLE_TOP - BALL - 1
        self.vx, self.vy = SPEED * 0.5, -SPEED * 0.866     # 30 degrees to the right

    def key(self, name: str) -> None:
        if name == "n":
            self.new_game()
        elif name == "space" and self.balls and self.bricks:
            self.flying = True
        self.held.add({"a": "left", "d": "right"}.get(name, name))

    def key_up(self, name: str) -> None:
        self.held.discard({"a": "left", "d": "right"}.get(name, name))

    def tick(self, seconds: float) -> None:
        way = ("right" in self.held) - ("left" in self.held)        # 1, -1 or 0
        self.paddle = max(0, min(self.width - PADDLE_WIDTH, self.paddle + way * PADDLE_SPEED * seconds))
        if not self.flying:
            self.new_ball()
            return
        steps = int(SPEED * seconds / 5) + 1            # never more than 5 pixels at once, so the ball can't jump over a brick
        for _ in range(steps):
            if self.flying:
                self.step(seconds / steps)

    def step(self, seconds: float) -> None:
        self.x, self.y = bricks.fly(self.x, self.y, self.vx, self.vy, seconds)
        ball = (self.x, self.y, BALL, BALL)
        self.vx, self.vy = bricks.bounce_walls(ball, self.vx, self.vy, self.width)
        paddle = (self.paddle, PADDLE_TOP, PADDLE_WIDTH, 14)
        if self.vy > 0 and bricks.overlap(ball, paddle):
            self.vx, self.vy = bricks.off_the_paddle(self.x + BALL / 2, self.paddle, PADDLE_WIDTH, SPEED)
        for brick in list(self.bricks):
            if bricks.overlap(ball, brick):
                if bricks.hit_side(ball, brick) == "side":
                    self.vx = -self.vx
                else:
                    self.vy = -self.vy
                del self.bricks[brick]
                self.score += 10
                break                                   # one brick per step
        if self.y > self.height:
            self.balls -= 1
            self.new_ball()
        elif not self.bricks:
            self.flying = False

    def draw(self, scene: arcade.Scene) -> None:
        for (left, top, width, height), color in self.bricks.items():
            scene.rect(left, top, width, height, color)
        scene.rect(self.paddle, PADDLE_TOP, PADDLE_WIDTH, 14, "#f4f6f8")
        if not self.bricks:
            scene.banner("All bricks are gone. You've won!")
        elif not self.balls:
            scene.banner("No balls left. N: once more")
        else:
            scene.rect(self.x, self.y, BALL, BALL, "#f4f6f8")

    def status(self) -> str:
        return f"Points: {self.score}     balls: {self.balls}"


if __name__ == "__main__":
    arcade.run(Play())
