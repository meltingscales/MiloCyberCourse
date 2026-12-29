"""L10: points in space, turned, and drawn on a flat screen. Write the five functions.

A point is a tuple (x, y, z): x to the right, y UP, z away from you. Your eye is at (0, 0, 0) and looks along z.
Angles are in degrees: 90 is a quarter turn. math.sin and math.cos want radians: math.sin(math.radians(angle)).
"""
import math

Point3D = tuple[float, float, float]    # (x, y, z): a place in space
Point = tuple[float, float]             # (x, y): a place on the flat screen


def turn(a: float, b: float, angle: float) -> tuple[float, float]:
    """Turn the flat point (a, b) around (0, 0). Returns the new (a, b).

    new a = a * cos - b * sin        new b = a * sin + b * cos
    turn(1, 0, 90) is (0, 1), apart from a tiny rounding error.
    """
    raise NotImplementedError("FILLMEIN")


def turn_y(point: Point3D, angle: float) -> Point3D:
    """Turn a point around the y axis, like a merry-go-round: y stays, and `turn` changes x and z (in this order)."""
    raise NotImplementedError("FILLMEIN")


def turn_x(point: Point3D, angle: float) -> Point3D:
    """Turn a point around the x axis, like a wheel that rolls away from you: x stays, and `turn` changes y and z (in this order)."""
    raise NotImplementedError("FILLMEIN")


def project(point: Point3D, width: int, height: int, zoom: float) -> Point | None:
    """Where on a screen of width x height pixels do you see this point? Returns (x, y) on the screen, not rounded.

    screen x = width / 2 + zoom * x / z
    screen y = height / 2 - zoom * y / z       (minus: on the screen, y grows downwards)
    A point with z below 0.1 is behind you, or in your eye: return None.
    """
    raise NotImplementedError("FILLMEIN")


def edges(corners: list[Point3D]) -> list[tuple[int, int]]:
    """Which corners of a box are joined by an edge? Two corners are, if exactly ONE of their three numbers is different.

    corners: a list of points. Returns a list of pairs (i, j) of places in that list, with i smaller than j. A cube has 12.
    """
    raise NotImplementedError("FILLMEIN")
