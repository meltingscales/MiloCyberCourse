"""L15: which wall is in front of which, without rays and without a grid. Write the four functions.

A point is (x, y), with y growing down the map. A wall is a tuple (start, end, picture): two points and the name of its picture.
Walls may stand at any angle. The FRONT of a wall is the side on your right when you walk from start to end.
"""
Point = tuple[float, float]             # (x, y): a place on the map
Wall = tuple[Point, Point, str | tuple] # start, end, and its picture. (play.py puts a tuple there, with the name and more. You only copy it.)
Tree = dict                             # {"wall": a wall, "front": a tree or None, "back": a tree or None}
TINY = 0.000001  # calculating with decimals makes tiny errors: a number between -TINY and TINY counts as 0


def side(wall: Wall, point: Point) -> float:
    """On which side of the wall (made longer in both directions, without an end) is the point?

    Above 0: in front. Below 0: behind. Between -TINY and TINY: on the line, return exactly 0.
    It's `edge` from L11: (end.x - start.x) * (point.y - start.y) - (end.y - start.y) * (point.x - start.x)
    """
    raise NotImplementedError("FILLMEIN")


def split(wall: Wall, cutter: Wall) -> tuple[Wall | None, Wall | None]:
    """Where is `wall`, seen from `cutter`? Returns (the part in front, the part behind). A part that doesn't exist is None.

    * nothing of it is behind (both ends 0 or more): (wall, None)
    * nothing of it is in front (both ends 0 or less): (None, wall)
    * the line of the cutter goes through it: cut it. If the ends have the numbers s and e (from `side`), the cut is
      s / (s - e) of the way from start to end. Both parts keep the picture and the direction: (start, cut, picture) and (cut, end, picture).
    """
    raise NotImplementedError("FILLMEIN")


def build(walls: list[Wall]) -> Tree | None:
    """Make the tree. No walls: None. Otherwise the FIRST wall of the list becomes the cutter:

    split all the others with it, and collect the parts in front and the parts behind (in the order of the list).
    Returns a dictionary: {"wall": the first wall, "front": build(the parts in front), "back": build(the parts behind)}
    """
    raise NotImplementedError("FILLMEIN")


def far_to_near(tree: Tree | None, eye: Point) -> list[Wall]:
    """All walls of the tree as a list, in the order in which they have to be painted: what's far comes first.

    No tree (None): []. Otherwise ask on which side of tree["wall"] the eye is.
    In front (0 or more): first everything behind the wall, then the wall itself, then everything in front of it. If not: the other way round.
    """
    raise NotImplementedError("FILLMEIN")
