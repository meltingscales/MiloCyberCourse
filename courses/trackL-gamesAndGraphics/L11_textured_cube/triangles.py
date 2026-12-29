"""L11: put a picture on a triangle. Write the five functions.

A point on the screen is a tuple (x, y), with y growing downwards. The corners of a triangle are a, b and c.
"""
TINY = 0.000001  # calculating with decimals makes tiny errors: a weight is only "below 0" if it's below -TINY


def edge(a, b, p):
    """On which side of the line from a to b is the point p? Returns a number:

    (b.x - a.x) * (p.y - a.y) - (b.y - a.y) * (p.x - a.x)
    More than 0: p is on the right when you walk from a to b. Less than 0: on the left. 0: on the line.
    The number itself is twice the area of the triangle a, b, p.
    """
    raise NotImplementedError("FILLMEIN")


def weights(a, b, c, p):
    """How much does each corner count at the point p? Returns (weight of a, weight of b, weight of c), which make 1 together.

    The weight of a corner is the area of the triangle that p makes with the OTHER two corners, divided by the whole area:
    edge(b, c, p) / edge(a, b, c) for a, edge(c, a, p) / edge(a, b, c) for b, and edge(a, b, p) / edge(a, b, c) for c.
    None if p is outside (one of them is below -TINY), or if the triangle has no area at all.
    """
    raise NotImplementedError("FILLMEIN")


def faces_you(a, b, c):
    """The corners of each face are listed clockwise, as seen from the outside of the cube.
    Do you see them clockwise on the screen, too? Then the face looks at you: True. If not, or if you see it exactly from the side: False.
    """
    raise NotImplementedError("FILLMEIN")


def mix(shares, uvs):
    """The quick way: shares are three weights, uvs is a list of three (u, v), one for each corner.
    Returns (u, v): each corner's u times its weight, added up, and the same for v.
    """
    raise NotImplementedError("FILLMEIN")


def mix_deep(shares, uvs, depths):
    """The right way: a corner that is far away counts less. depths has the z of each corner.

    First divide each weight by the depth of its corner. Then divide the three results by their sum, so that they make 1 again.
    With these new weights, go on as in `mix`.
    """
    raise NotImplementedError("FILLMEIN")
