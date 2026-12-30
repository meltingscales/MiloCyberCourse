"""L22: which block do you mean? Write the six functions, then dig:  py play.py

The world is a dictionary, as in L21: world[(3, 5)] is the name of the block in column 3 with 5 blocks below it. What isn't in there is air.
x grows to the right, and y grows UP: it's the height. A block (x, y) goes from x to x + 1, and from y to y + 1.
Your body is a box, WIDE and HIGH. (x, y) is its corner at the bottom left. All angles are in degrees.
"""
import math

Place = tuple[int, int]             # (x, y): a block, in whole numbers
World = dict[Place, str]            # which block is where
Point = tuple[float, float]         # (x, y): any place, also between the lines
Arrow = tuple[float, float]         # (dx, dy): how much x and y change while you fly 1
Hit = tuple[Place, str, float]      # (which block, through which side, how far away)

COLUMNS, ROWS = 32, 20              # x goes from 0 to 31, y from 0 to 19
WIDE, HIGH = 0.7, 0.9               # your body


def aim(angle: float) -> Arrow:
    """The arrow of length 1 for this angle: (dx, dy). 0 points to the right, 90 straight up, 180 to the left, -90 straight down.

    It's the clock hand of L10: the cosine is the way to the right, the sine the way up. y grows up here, so there's no minus.
    """
    # FILLMEIN: math.radians first
    raise NotImplementedError("FILLMEIN")


def look(world: World, eye: Point, way: Arrow, far: float) -> Hit | None:
    """Fly from the eye in the direction `way`, until you meet a block. Give back (place, side, distance). If there's nothing up to `far`: None.

    It's `cast` from L13. The new things: a cell is full if it's in the dictionary, and you give up after `far`.
    1. x and y: the cell where the eye is (math.floor). next_x and next_y: how far to the next x line and y line (to_next_line).
    2. The nearer one is the distance now. Go one cell on (+ 1 or - 1), and the next line of that kind is 1 / abs(dx) or 1 / abs(dy) farther.
    3. Is the distance more than far? None. Is (x, y) in the world? Then that's it. If not, go back to 2.
    side is "x" or "y": which kind of line you crossed last. The cell where you start doesn't count. way is never (0, 0).
    """
    # FILLMEIN: start with your `cast` from L13. Before you ask the dictionary, ask if you're already too far
    raise NotImplementedError("FILLMEIN")


def in_front(place: Place, side: str, way: Arrow) -> Place:
    """The ray met the block `place` through this side. Which place is directly before it: the last free one on the way?

    side "x": the ray crossed an x line, so only x is different. If it flew to the right (dx above 0), it came from the left: x - 1. Otherwise x + 1.
    side "y": the same with y and dy.
    in_front((6, 2), "x", (0.8, -0.6))   gives   (5, 2)
    """
    # FILLMEIN: only one of the two numbers changes, and only by 1. Against the direction of the flight
    raise NotImplementedError("FILLMEIN")


def may_build(world: World, place: Place, you: Point) -> bool:
    """May a block be put at this place? True only if all three are right:

    1. the place is in the world: x from 0 to COLUMNS - 1, y from 0 to ROWS - 1
    2. there's air
    3. the block wouldn't cover a piece of your body. That's `overlap` from L6: you go from your_x to your_x + WIDE, and from your_y to your_y + HIGH.
       If they only touch, it's fine: you may build directly under your feet.
    """
    # FILLMEIN: three questions, one after the other. The first two can `return False` at once
    raise NotImplementedError("FILLMEIN")


# ---------------- getting ready for three directions ----------------
def nearest(next_x: float, next_y: float, next_z: float) -> str:
    """Three kinds of lines, and the way to the next one of each. Which one comes first? "x", "y" or "z".

    Any of them can be math.inf. If two are equally near, take the one that's earlier in the alphabet.
    """
    # FILLMEIN: next_x is the nearest if it's not bigger than next_y AND not bigger than next_z. And after that, only two are left
    raise NotImplementedError("FILLMEIN")


def beam(turn: float, lift: float, length: float) -> tuple[float, float, float]:
    """A searchlight stands on a mast. Where does its beam end, seen from the lamp? Give back (east, up, north).

    turn: 0 points to the east, 90 to the north.   lift: 0 is level, 90 straight up, -90 straight down.   length: how long the beam is.
    First only lift: the end is length * sin(lift) up, and length * cos(lift) is left for the ground.
    Then turn shares out what's left for the ground: its cosine goes to the east, its sine to the north.
    """
    # FILLMEIN: math.radians for both angles. Calculate what's left for the ground first, because you need it twice
    raise NotImplementedError("FILLMEIN")


# ---------------- given ----------------
def to_next_line(position: float, direction: float) -> float:
    """GIVEN, from L13: how far until the next whole number, if the position changes by `direction` while you fly 1? Never: math.inf."""
    if direction == 0:
        return math.inf
    if direction > 0:
        return (math.floor(position) + 1 - position) / direction
    return (math.floor(position) - position) / direction
