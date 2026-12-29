"""L6: the rules of bricks. Fill in the five functions, then play:  py play.py

All numbers are pixels. x grows to the right, y grows DOWN.
A speed is in pixels per second: vx to the right (minus: to the left), vy down (minus: up).
A box is a tuple (left, top, width, height). The ball is a box, each brick is one, and so is the paddle.
"""
import math

Box = tuple[float, float, float, float]     # (left, top, width, height)


def fly(x: float, y: float, vx: float, vy: float, seconds: float) -> tuple[float, float]:
    """Where is the ball after this time? Give back the new x and the new y.

    fly(100, 50, 200, -40, 0.5)   gives   (200.0, 30.0)
    """
    # FILLMEIN: the way is the speed times the time
    raise NotImplementedError("FILLMEIN")


def bounce_walls(ball: Box, vx: float, vy: float, width: float) -> tuple[float, float]:
    """The field has a wall on the left (x = 0), on the right (x = width) and at the top (y = 0). There's none at the bottom.

    Give back the new vx and the new vy.
    If the ball sticks out on the left, it has to fly to the right from now on. On the right: to the left. At the top: down.
    It must also work if the ball flies in that direction already: then nothing changes.
    """
    # FILLMEIN: left, top, size, _ = ball      abs(vx) is vx without its minus, so it always goes to the right, and -abs(vx) always to the left
    raise NotImplementedError("FILLMEIN")


def overlap(a: Box, b: Box) -> bool:
    """Do these two boxes cover each other, at least a little? True or False. If they only touch at the edge: False."""
    # FILLMEIN: they do NOT if one is completely left of the other, or right of it, or above it, or below it
    raise NotImplementedError("FILLMEIN")


def hit_side(ball: Box, brick: Box) -> str:
    """The ball has just flown into this brick. From where?

    Give back "side" if it came from the left or right (then vx turns around), or "top" if it came from above or below (then vy turns around).
    Look at the piece that they share: if it's higher than it's wide, it's "side". Otherwise "top".
    """
    # FILLMEIN: the shared piece goes from the bigger one of the two left edges to the smaller one of the two right edges. The same for top and bottom
    raise NotImplementedError("FILLMEIN")


def off_the_paddle(ball_middle: float, paddle_left: float, paddle_width: float, speed: float) -> tuple[float, float]:
    """The ball hits the paddle. Give back its new vx and vy. The place on the paddle decides about the angle:

    in the middle: straight up (0 degrees).   At the right end: 60 degrees to the right.   At the left end: 60 degrees to the left.
    In between, it grows evenly. ball_middle can be a bit outside of the paddle: then it's still 60 degrees, and not more.
    """
    # FILLMEIN: place = how far from the middle of the paddle, from -1 (left end) over 0 to 1 (right end). Limit it with min and max
    # angle = math.radians(60 * place)      then   vx = speed * math.sin(angle)   and   vy = -speed * math.cos(angle)
    raise NotImplementedError("FILLMEIN")
