"""L16, extras: optional, and not graded. Each of these three functions brings something to life:  py play.py

As long as they aren't written, the water stands still, it's always noon, and the little robot waits where it is.
"""
import math

Place = tuple[int, int, int]    # (x, y, z): a block, in whole numbers
World = dict[Place, str]        # which block is where


def flow(world: World) -> set[Place]:
    """Water runs. Which places get water next? Returns a set of places. play.py asks again and again, until nothing new comes.

    For every place with "water": is there air directly below it? Then the water goes there. If not, it goes to each of the four sides that has air.
    (The to-do list of L4 isn't needed, because play.py repeats the step. That's why you can watch the water run.)
    """
    raise NotImplementedError("FILLMEIN")


def daylight(seconds: float) -> float:
    """How bright is it, this many seconds after the start? From 0.25 (midnight) to 1.0 (noon). One day lasts 240 seconds.

    A cosine goes up and down like this: 1 at the start, -1 after half a day, 1 again after a day. Bring it to the numbers from 0.25 to 1.0.
    """
    raise NotImplementedError("FILLMEIN")


def friend_step(world: World, friend: Place, you: Place) -> Place:
    """Somebody follows you. friend and you are places (whole numbers). Returns the friend's next place.

    Closer than 3 steps (x and z together): it stays. Otherwise, try the four places around it. On each, it may also go one up or one down.
    A place is possible if there's air, and a block under it. Take the one that's nearest to you.
    """
    raise NotImplementedError("FILLMEIN")
