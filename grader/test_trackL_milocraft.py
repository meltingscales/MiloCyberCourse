"""trackL, L16 "MiloCraft": one test for each milestone. The learner's functions against the reference, on many inputs. No window is opened.

The helpers (compare, watch, ...) are those of the graphics lessons.
"""
import copy
import math
import random

import pytest

from helpers import check_answers, learner, load_module, reference
from test_trackL_graphics import P, close, compare, show, watch

C = "trackL-gamesAndGraphics"
L = f"{P}/L16_milocraft"
QUIZ = f"{L}/quiz.txt"
WORLD, LOOK, MOVE, DIG, BAG, CRAFT, SAVE = (f"{L}/{name}.py" for name in ("m1_world", "m2_look", "m3_move", "m4_dig", "m5_bag", "m6_craft", "m7_save"))
NAMES = {"grass", "earth", "stone", "sand", "water", "trunk", "leaves", "crystal", "base", "boards", "bricks", "tiles", "lamp"}


@pytest.mark.item(C, "L16", "quick quiz", files=[QUIZ])
def test_L16_quiz(note):
    note(f"{check_answers(QUIZ)} answers correct")


def small(value) -> str:
    """As show(), but a world with hundreds of places is only counted."""
    if isinstance(value, dict) and len(value) > 6:
        return f"<a world with {len(value)} blocks>"
    if isinstance(value, list) and len(value) > 6 and isinstance(value[0], list):
        return f"<a table with {len(value)} rows>"
    if callable(value):
        return "add"
    return show(value)


def explained(rel, name, cases):
    """For answers with True and False: each case has a sentence about what it's for, because the wrong answer alone says little."""
    mine, ref = load_module(learner(rel)), load_module(reference(rel))
    with watch(rel) as w:
        for args, why in cases:
            w.doing = f"{name}({', '.join(map(small, args))})"
            given = copy.deepcopy(args)
            got, expected = getattr(mine, name)(*given), getattr(ref, name)(*copy.deepcopy(args))
            assert got == expected and (got is None) == (expected is None), f"should be {show(expected)}, but it's {show(got)}. {why}"
            assert given == args, "the answer is right, but the function changed the world. It should only look"


def changes_its_input(rel, name, cases, tolerance=1e-6, look="the list"):
    """For functions that change what they get: compare the answer, and what the first value is afterwards."""
    mine, ref = load_module(learner(rel)), load_module(reference(rel))
    with watch(rel) as w:
        for args in cases:
            w.doing = f"{name}({', '.join(map(small, args))})"
            a, b = copy.deepcopy(args), copy.deepcopy(args)
            got, expected = getattr(mine, name)(*a), getattr(ref, name)(*b)
            if a[0] != b[0]:
                raise AssertionError(f"afterwards, {look} should be {small(b[0])}, but it's {small(a[0])}")
            assert close(got, expected, tolerance), f"{look} is right afterwards, but the function should return {show(expected)}, and it returned {show(got)}"


# ---------------- 1 the world ----------------
@pytest.mark.item(C, "L16", "milestone 1: the world", files=[WORLD])
def test_L16_world():
    rng = random.Random(16)
    compare(WORLD, "corner_heights", [(3, 2), (3, 3), (99, 7), (12345, 4)], mistakes=[
        (lambda seed, many: [[random.Random(seed).uniform(4, 14)] * many for _ in range(many)], "Every number is the same: make the generator once, before the loops"),
        (lambda seed, many: [list(row) for row in zip(*load_module(reference(WORLD)).corner_heights(seed, many))], "Rows and columns are swapped. Fill the whole first row first"),
    ])
    flat = [[8, 8, 8], [8, 8, 8], [8, 8, 8]]
    slope = [[4, 12, 12], [4, 12, 12], [4, 12, 12]]
    hill = [[rng.uniform(4, 14) for _ in range(7)] for _ in range(7)]
    plain = [[10, 6, 12], [4, 8, 14], [5, 13, 9]]
    ref = load_module(reference(WORLD))
    compare(WORLD, "height_at", [(flat, 3, 5), (slope, 0, 0), (slope, 4, 0), (slope, 0, 4), (slope, 8, 3), (plain, 0, 2), (plain, 2, 6), (plain, 6, 1), (plain, 10, 13), (plain, 15, 9)] + [(hill, rng.randrange(48), rng.randrange(48)) for _ in range(60)], shown=small, mistakes=[
        (lambda c, x, z: ref.height_at(c, z, x), "x and z are swapped: x chooses the column, z the row"),
        (lambda c, x, z: int(c[z // 8][x // 8]), "That's only the nearest corner. All four count, more or less"),
        (lambda c, x, z: round(_exact(c, x, z)), "Cut off the decimals with int, and don't round"),
        (lambda c, x, z: int(_exact([row[::-1] for row in c[z // 8:z // 8 + 2]][::-1], 8 * (len(c) - 2 - x // 8) + x % 8, z % 8)), "The weights are swapped: the nearer corner counts more. At right = 0, it's all the left one"),
        (lambda c, x, z: int(_exact([c[z // 8 + 1], c[z // 8]], x, z % 8)), "Top and bottom are swapped: at down = 0, it's all the top"),
        (_exact, "The height should be a whole number: int(...)"),
    ])
    compare(WORLD, "column", [(h,) for h in (12, 8, 7, 6, 4, 9, 5, 14)], mistakes=[
        (lambda h: ref.column(h)[::-1], "The list should begin at the bottom"),
        (lambda h: ["base"] + ["stone"] * (h - 4) + ["earth", "earth", "grass"], "And what about a beach? Low ground is sand"),
        (lambda h: ["base"] + ["stone"] * (h - 4) + (["sand"] * 3 if h < 7 else ["earth", "earth", "grass"]), "BEACH itself is still a beach: or less"),
    ])
    mine = load_module(learner(WORLD))
    with watch(WORLD) as w:
        for x, y, z in ((5, 6, 7), (20, 9, 31)):
            w.doing = f"tree({x}, {y}, {z})"
            got, expected = mine.tree(x, y, z), ref.tree(x, y, z)
            assert isinstance(got, dict), f"should return a dictionary {{place: name}}, but it returned {show(got)}"
            for place in sorted(expected):
                assert place in got, f"there should be {expected[place]} at {place}, but there's nothing"
                assert got[place] == expected[place], f"there should be {expected[place]} at {place}, but it's {got[place]}. If two loops write the same place, the last one wins"
            extra = sorted(set(got) - set(expected))
            assert not extra, f"there's a block too many at {extra[0]}"
    world = {(1, 1, 1): "stone", (47, 23, 47): "sand", (0, 0, 0): "base"}
    changes_its_input(WORLD, "set_block", [(world, p, b) for p, b in (
        ((2, 3, 4), "sand"), ((1, 1, 1), "bricks"), ((1, 1, 1), "air"), ((9, 9, 9), "air"), ((47, 23, 47), "air"), ((0, 0, 0), "stone"),
        ((-1, 3, 3), "sand"), ((48, 3, 3), "sand"), ((3, 24, 3), "sand"), ((3, -1, 3), "air"), ((3, 3, 48), "sand"), ((3, 3, -1), "air"))], look="the world")


def _exact(corners, x, z):
    a, b, i, j = x % 8 / 8, z % 8 / 8, x // 8, z // 8
    return (corners[j][i] * (1 - a) + corners[j][i + 1] * a) * (1 - b) + (corners[j + 1][i] * (1 - a) + corners[j + 1][i + 1] * a) * b


# ---------------- 2 looking ----------------
@pytest.mark.item(C, "L16", "milestone 2: looking", files=[LOOK])
def test_L16_look():
    rng, ref = random.Random(2), load_module(reference(LOOK))
    compare(LOOK, "direction", [(0, 0), (90, 0), (0, 90), (180, -45), (30, 60)] + [(rng.uniform(0, 360), rng.uniform(-89, 89)) for _ in range(20)], mistakes=[
        (lambda v, t: (math.cos(v) * math.cos(t), math.sin(t), math.sin(v) * math.cos(t)), "The angles are in degrees, and Python's sin and cos want math.radians"),
        (lambda v, t: (math.cos(math.radians(v)), math.sin(math.radians(t)), math.sin(math.radians(v))), "This arrow is longer than 1. What's left for the ground, if you look up?"),
        (lambda v, t: (ref.direction(v, t)[0], -ref.direction(v, t)[1], ref.direction(v, t)[2]), "Up and down are swapped"),
        (lambda v, t: (ref.direction(v, t)[2], ref.direction(v, t)[1], ref.direction(v, t)[0]), "dx and dz are swapped"),
    ])
    lonely = {(5, 2, 5): "stone"}
    cases = [(lonely, (2.5, 2.5, 5.5), (1, 0, 0), 9), (lonely, (8.5, 2.5, 5.5), (-1, 0, 0), 9), (lonely, (5.5, 6.25, 5.5), (0, -1, 0), 9), (lonely, (5.5, 0.5, 5.5), (0, 1, 0), 9),
             (lonely, (5.5, 2.5, 1.5), (0, 0, 1), 9), (lonely, (5.5, 2.5, 9.5), (0, 0, -1), 9), (lonely, (2.5, 2.5, 5.5), (1, 0, 0), 2), (lonely, (2.5, 2.5, 5.5), (0, 0, 1), 5),
             (lonely, (5.5, 2.5, 5.5), (1, 0, 0), 5)]
    for _ in range(150):
        world = {(rng.randrange(8), rng.randrange(6), rng.randrange(8)): "stone" for _ in range(40)}
        eye = tuple(rng.uniform(1, 7) for _ in range(3))
        cases.append((world, eye, tuple(part * rng.choice((1, 1.4)) for part in ref.direction(rng.uniform(0, 360), rng.uniform(-80, 80))), rng.choice((4, 9, 20))))
    mine = load_module(learner(LOOK))
    with watch(LOOK) as w:
        w.zero = "In a direction with 0, you never cross a line, so you must not take a step there. Compare all three numbers"
        for args in cases:
            world, eye, way, far = args
            w.doing = f"cast({small(world)}, {show(eye)}, {show(way)}, {far})"
            got, expected = mine.cast(*copy.deepcopy(args)), ref.cast(*args)
            if close(got, expected):
                continue
            here = tuple(math.floor(part) for part in eye)
            if got is None:
                raise AssertionError(f"should be {show(expected)}, but it's None. The block is near enough")
            if expected is None:
                raise AssertionError(f"should be None: there's no block up to {far}. But it's {show(got)}")
            assert isinstance(got, tuple) and len(got) == 3, f"should return three things: (place, side, distance). It is {show(got)}"
            if close(got[0], here):
                raise AssertionError("it stopped at the place where you start. Take the first step before you look for a block")
            assert close(got[0], expected[0]), f"should meet the block at {expected[0]} first, but it's {show(got[0])}"
            assert got[1] == expected[1], f"the block is right, but the side should be {expected[1]!r}, and it's {got[1]!r}. Which kind of line did you cross last?"
            raise AssertionError(f"block and side are right, but the distance should be {show(expected[2])}, and it's {show(got[2])}. It's the one before you add 1 / abs(...)")
    points = [((3.25, 2.75, 7.5), s) for s in "xyz"] + [((rng.uniform(0, 48), rng.uniform(0, 24), rng.uniform(0, 48)), rng.choice("xyz")) for _ in range(30)]
    compare(LOOK, "face_uv", points, mistakes=[
        (lambda p, s: (p[2] % 1, p[1] % 1) if s == "x" else (p[0] % 1, p[1] % 1) if s == "z" else (p[0] % 1, p[2] % 1), "The picture is upside down: v grows down, and y grows up"),
        (lambda p, s: ref.face_uv(p, {"x": "z", "z": "x", "y": "y"}[s]), "On the side \"x\", x is the same everywhere. So z has to say where you are"),
    ])
    compare(LOOK, "light", [("x", 0.5), ("x", -0.5), ("z", 0.1), ("y", -0.7), ("y", 0.7), ("z", -0.1)], mistakes=[
        (lambda s, dy: ref.light(s, -dy), "Top and bottom are swapped. If you look down, you see the top"),
    ])


# ---------------- 3 moving ----------------
def room_of(rng):
    """A floor, some water, and some blocks that stand around."""
    world = {(x, 0, z): "stone" for x in range(10) for z in range(10)}
    for _ in range(14):
        world[rng.randrange(10), rng.randrange(1, 5), rng.randrange(10)] = rng.choice(("stone", "stone", "water"))
    return world


@pytest.mark.item(C, "L16", "milestone 3: moving", files=[MOVE])
def test_L16_move():
    rng, ref = random.Random(3), load_module(reference(MOVE))
    floor = {(x, 0, z): "stone" for x in range(10) for z in range(10)}
    block, wet, above = floor | {(5, 1, 5): "stone"}, floor | {(5, 1, 5): "water"}, floor | {(5, 2, 5): "leaves"}
    explained(MOVE, "is_free", [
        ((floor, 5.5, 1.0, 5.5), "You stand on the ground, and there's nothing around you"),
        ((floor, 5.5, 0.9, 5.5), "Your feet are in the ground"),
        ((block, 4.5, 1.0, 5.5), "The block at x = 5 is next to you, and you don't touch it"),
        ((block, 4.8, 1.0, 5.5), "Your right side is at 5.1, in the block. Loop up to math.floor(x + HALF), and that one included"),
        ((block, 6.2, 1.0, 5.5), "Your left side is at 5.9, in the block. Begin at math.floor(x - HALF)"),
        ((block, 5.5, 1.0, 4.8), "It's the same with z: the block begins at z = 5, and you reach 5.1"),
        ((block, 5.5, 1.0, 6.2), "It's the same with z: the block ends at z = 6, and you begin at 5.9"),
        ((above, 5.5, 1.0, 5.5), "There's a block at your head: go up to math.floor(y + HIGH), and that one included"),
        ((above, 5.5, 0.2, 5.5), "Your feet are in the ground"),
        ((wet, 5.5, 1.0, 5.5), "You can be in water: see THROUGH"),
        ((block, 4.8, 1.0, 4.8), "Only a corner of your box is in the block, but that counts"),
        ((floor, 0.2, 1.0, 5.5), "Your left side would be outside of the world"), ((floor, 5.5, 1.0, 0.1), "One side would be outside of the world, below z = 0"),
        ((floor, 47.8, 1.0, 5.5), "Your right side would be outside of the world: 48 is too far"), ((floor, 5.5, 1.0, 47.9), "One side would be outside of the world: z = 48 is too far"),
        ((floor, 5.5, 30.0, 5.5), "Above the world, it's open"), (({}, 5.5, -0.5, 5.5), "That's below the world: y may not be below 0"),
        ((block, 5.5, 2.0, 5.5), "You stand on the block")])
    compare(MOVE, "is_free", [(room_of(rng), rng.uniform(0, 10), rng.uniform(1, 4), rng.uniform(0, 10)) for _ in range(150)], shown=small)
    steps = [(block, (4.65, 1.0, 5.5), (0.2, 0, 0.1)), (block, (4.65, 1.0, 5.5), (0.2, 0.0, -0.1)), (floor, (5.5, 1.02, 5.5), (0.1, -0.1, 0)), (floor, (5.5, 3.0, 5.5), (0.1, -0.1, 0.1)),
             (block, (4.65, 1.0, 4.65), (0.1, 0, 0.1)), (floor, (0.35, 1.0, 5.5), (-0.1, 0, 0.1)), (block, (4.65, 1.96, 5.5), (0.1, 0.1, 0))]
    while len(steps) < 160:
        world, you = room_of(rng), (rng.uniform(0.4, 9.6), rng.uniform(1, 4), rng.uniform(0.4, 9.6))
        if ref.is_free(world, *you):
            steps.append((world, you, tuple(rng.uniform(-0.4, 0.4) for _ in range(3))))
    compare(MOVE, "walk", steps, shown=small, mistakes=[
        (lambda w, p, d: tuple(a + b for a, b in zip(p, d)) if ref.is_free(w, *(a + b for a, b in zip(p, d))) else p, "The step was refused as a whole. Try x, y and z one after the other: then you slide along walls"),
        (lambda w, p, d: tuple(a + b for a, b in zip(p, d)), "That's inside of a block. Ask is_free for each part, and ask from where you are after the part before it"),
        (lambda w, p, d: tuple(p[i] + d[i] if ref.is_free(w, *(p[k] + (d[k] if k == i else 0) for k in range(3))) else p[i] for i in range(3)), "Each part was tested from the old place. Test y from where you are after x, and z after both"),
    ])
    explained(MOVE, "is_standing", [
        ((floor, (5.5, 1.0, 5.5)), "Your feet are on the ground. If you could NOT go down, you're standing"), ((floor, (5.5, 1.04, 5.5)), "That's near enough to the ground: try it 0.05 lower"),
        ((floor, (5.5, 1.2, 5.5)), "You're in the air"), ((block, (4.8, 2.0, 5.5)), "One side of your feet is on the block. Ask is_free, it knows your whole box"),
        ((block, (4.6, 2.0, 5.5)), "The block is next to you, and not under you"), ((wet, (5.5, 1.5, 5.5)), "You're in water, and can go down")])
    compare(MOVE, "new_speed", [(0, 0.03, True, False), (0, 0.03, True, True), (7.5, 0.1, False, False), (0, 0.5, False, False), (-19.9, 0.1, False, False), (3, 0.1, False, True), (-5, 0.02, True, False)], mistakes=[
        (lambda s, t, st, j: 7.5 if j else 0 if st else max(s - 22 * t, -20), "You can't jump in the air"),
        (lambda s, t, st, j: (7.5 if j else 0) if st else s - 22 * t, "Nobody falls faster than FASTEST. It's below 0, so you need max"),
        (lambda s, t, st, j: (7.5 if j else 0) if st else -20, "min and max: which one keeps the number above -20?"),
        (lambda s, t, st, j: (7.5 if j else 0) if st else max(s - 22, -20), "GRAVITY is for a whole second. Take it times the seconds"),
    ])



# ---------------- 4 digging and building ----------------
@pytest.mark.item(C, "L16", "milestone 4: digging and building", files=[DIG])
def test_L16_dig():
    rng, ref = random.Random(4), load_module(reference(DIG))
    ways = [(0.5, -0.6, 0.6), (-0.5, 0.6, -0.6)]
    cases = [((5, 2, 8), side, way) for side in "xyz" for way in ways] + [(tuple(rng.randrange(1, 20) for _ in range(3)), rng.choice("xyz"), tuple(rng.choice((-1, 1)) * rng.uniform(0.1, 1) for _ in range(3))) for _ in range(30)]
    compare(DIG, "place_in_front", cases, mistakes=[
        (lambda p, s, w: ref.place_in_front(p, s, tuple(-part for part in w)), "That's the place BEHIND the block. If you fly to the right, you came from the left"),
        (lambda p, s, w: tuple(a - (1 if b > 0 else -1) for a, b in zip(p, w)), "Only the direction of `side` changes. The other two stay"),
    ])
    world = {(1, 0, 1): "base", (1, 1, 1): "stone", (1, 2, 1): "grass", (2, 1, 1): "water", (3, 1, 1): "lamp", (4, 1, 1): "earth"}
    compare(DIG, "dig", [(world, place) for place in [*world, (9, 9, 9)]], shown=small, mistakes=[
        (lambda w, p: w.get(p), "Which blocks can't be dug, and what does grass give you?"),
        (lambda w, p: w.get(p, "air"), "Air isn't a block that you can put into a bag: None"),
        (lambda w, p: None if w.get(p, "air") in ("air", "water", "base") else w[p], "grass gives you earth"),
        (lambda w, p: w[p], "grass gives you earth, and base and water can't be dug"),
    ])
    you = (5.5, 3.0, 5.5)
    explained(DIG, "inside_you", [
        (((5, 3, 5), you), "Your feet are there"), (((5, 4, 5), you), "Your head is there: you go up to 4.7"), (((5, 2, 5), you), "It's under your feet, and only touches you: < and not <="),
        (((5, 5, 5), you), "It's above your head. The height counts, too"), (((6, 3, 5), you), "It's next to you: you go up to x = 5.8. They must overlap in ALL three directions: and, not or"),
        (((6, 3, 5), (5.8, 3.0, 5.5)), "Your right side is at 6.1"), (((4, 3, 5), (5.2, 3.0, 5.5)), "Your left side is at 4.9"), (((5, 3, 6), (5.5, 3.0, 5.9)), "You go up to z = 6.2"),
        (((5, 5, 5), (5.5, 3.4, 5.5)), "Your head is at 5.1"), (((6, 4, 6), (5.8, 3.0, 5.8)), "Only a corner of your box is in it, but that counts")])
    compare(DIG, "inside_you", [((rng.randrange(4, 8), rng.randrange(2, 7), rng.randrange(4, 8)), (rng.uniform(4.5, 7), rng.uniform(2, 5), rng.uniform(4.5, 7))) for _ in range(120)])
    edge = "Look at the end of the world: x and z go from 0 to WIDE - 1, and y from 0 to TALL - 1"
    explained(DIG, "can_build", [((world, (7, 3, 5), you), "There's air, and nobody is in the way"), ((world, (1, 1, 1), you), "There's a block already"), ((world, (2, 1, 1), you), "Water makes room for a block: see THROUGH"),
                                 ((world, (5, 3, 5), you), "You'd be inside of the block"), ((world, (5, 2, 5), you), "Under your feet is fine")]
              + [((world, place, you), edge) for place in ((-1, 3, 3), (48, 3, 3), (47, 23, 47), (0, 0, 0), (3, 24, 3), (3, 3, 48), (3, -1, 3), (3, 3, -1))])


# ---------------- 5 the bag ----------------
def bag_of(rng, slots=5):
    return [None if rng.random() < 0.35 else [rng.choice(("stone", "sand", "earth")), rng.choice((1, 2, 7, 24, 25))] for _ in range(slots)]


@pytest.mark.item(C, "L16", "milestone 5: the bag", files=[BAG])
def test_L16_bag():
    rng = random.Random(5)
    changes_its_input(BAG, "add", [([None, None], "sand"), ([["sand", 3], None], "sand"), ([None, ["sand", 3]], "sand"), ([["sand", 25], None], "sand"), ([["sand", 25], ["sand", 24]], "sand"),
                                   ([["sand", 25], ["stone", 1]], "sand"), ([["sand", 4], ["sand", 4]], "sand")] + [(bag_of(rng), rng.choice(("stone", "sand", "lamp"))) for _ in range(80)], look="the bag")
    changes_its_input(BAG, "take", [([["sand", 3], None], 0), ([["sand", 1], ["stone", 2]], 0), ([None, ["stone", 2]], 0), ([None, ["stone", 2]], 1)] + [(bag_of(rng), rng.randrange(5)) for _ in range(40)], look="the bag")
    compare(BAG, "count", [([None, None], "sand"), ([["sand", 3], None, ["sand", 25], ["stone", 9]], "sand")] + [(bag_of(rng), "stone") for _ in range(30)], mistakes=[
        (lambda bag, name: sum(slot is not None and slot[0] == name for slot in bag), "You counted slots. How many blocks are in them?"),
        (lambda bag, name: next((slot[1] for slot in bag if slot and slot[0] == name), 0), "That's only the first slot. There may be more of them"),
    ])
    eight = [None] * 8
    compare(BAG, "next_slot", [(eight, 2, 1), (eight, 7, 1), (eight, 0, -1), (eight, 5, 4), ([None] * 3, 2, 1), ([None] * 3, 0, -1)], mistakes=[
        (lambda bag, n, step: n + step, "After the last slot, it begins at 0 again. Which sign makes a circle out of numbers?"),
        (lambda bag, n, step: (n + step) % 8, "A bag may have another number of slots: len(bag)"),
    ])


# ---------------- 6 the workshop ----------------
RECIPES = [{"makes": "boards", "many": 4, "needs": {"trunk": 1}}, {"makes": "lamp", "many": 2, "needs": {"crystal": 1, "boards": 2}}, {"makes": "stone", "many": 3, "needs": {"sand": 30}},
           {"makes": "bricks", "many": 4, "needs": {"earth": 2, "sand": 2}}]


@pytest.mark.item(C, "L16", "milestone 6: the workshop", files=[CRAFT])
def test_L16_craft():
    rng, ref, add = random.Random(6), load_module(reference(CRAFT)), load_module(reference(BAG)).add
    bag = [["boards", 1], None, ["sand", 25], ["sand", 6]]
    compare(CRAFT, "missing", [(bag, {"crystal": 1, "boards": 4}), (bag, {"boards": 1}), (bag, {"sand": 31}), (bag, {"sand": 33, "boards": 1}), ([None], {"trunk": 1})] + [(bag_of(rng), {"stone": rng.randrange(1, 40), "sand": rng.randrange(1, 9)}) for _ in range(30)], mistakes=[
        (lambda b, needs: {name: many for name, many in needs.items() if ref.count(b, name) < many}, "Say how many MORE are needed: what's there already doesn't count"),
        (lambda b, needs: {name: max(many - ref.count(b, name), 0) for name, many in needs.items()}, "What isn't missing shouldn't be in the dictionary"),
        (lambda b, needs: {name: many - ref.count(b, name) for name, many in needs.items()}, "What isn't missing shouldn't be in the dictionary"),
    ])
    cases = [([["sand", 5], None], "sand", 2), ([["sand", 5], None], "sand", 5), ([["sand", 5], ["stone", 3], ["sand", 25]], "sand", 9), ([["sand", 5], ["sand", 5]], "sand", 5)]
    for _ in range(40):
        some = bag_of(rng)
        if ref.count(some, "stone"):
            cases.append((some, "stone", rng.randint(1, ref.count(some, "stone"))))
    changes_its_input(CRAFT, "take_out", cases, look="the bag")
    full = [["sand", 25], ["sand", 25], ["trunk", 2]]
    tries = [([["trunk", 3], None], RECIPES[0]), ([["trunk", 1]], RECIPES[0]), ([["sand", 3], None], RECIPES[0]), (full, RECIPES[0]), ([["boards", 24], ["trunk", 2]], RECIPES[0]), ([["boards", 22], ["trunk", 2], None], RECIPES[0]),
             ([["crystal", 1], ["boards", 2]], RECIPES[1]), ([["crystal", 1], ["boards", 1], None], RECIPES[1]), ([["sand", 25], ["sand", 6]], RECIPES[2]), ([["earth", 2], ["sand", 9], ["stone", 25], ["lamp", 1]], RECIPES[3])]
    mine = load_module(learner(CRAFT))
    with watch(CRAFT) as w:
        for bag, recipe in tries:
            w.doing = f"craft({bag}, {recipe}, add)"
            given = copy.deepcopy(bag)
            got, expected = mine.craft(given, copy.deepcopy(recipe), add), ref.craft(bag, recipe, add)
            assert given == bag, f"the old bag was changed. It's {given} now. Work on copy_bag(bag)"
            if expected is None:
                why = "something is missing" if ref.missing(bag, recipe["needs"]) else "there's no room for all of it"
                assert got is None, f"should be None, because {why}. But it's {got}"
            assert got == expected, f"should be {expected}, but it's {got}"
        w.doing = "craft with an add that never has room"
        assert mine.craft([["trunk", 3], None], RECIPES[0], lambda bag, name: False) is None, "should be None. Use the add that the function gets, and look at what it returns"


# ---------------- 7 saving ----------------
@pytest.mark.item(C, "L16", "milestone 7: saving and loading", files=[SAVE])
def test_L16_save():
    ref, mine = load_module(reference(SAVE)), load_module(learner(SAVE))
    start = {(1, 1, 1): "stone", (1, 2, 1): "grass", (2, 1, 1): "sand"}
    compare(SAVE, "changes", [(start, dict(start)), (start, {(1, 1, 1): "stone", (2, 1, 1): "sand"}), (start, start | {(5, 5, 5): "lamp"}), (start, start | {(2, 1, 1): "bricks"}), (start, {}), ({}, start)], mistakes=[
        (lambda a, b: {p: n for p, n in b.items() if a.get(p) != n}, "What was dug away is missing. It should be there with \"air\""),
        (lambda a, b: {p: n for p, n in b.items() if p not in a} | {p: "air" for p in a if p not in b}, "A block can also be replaced by another one"),
        (lambda a, b: b, "Only what's different. Everything else comes from the seed again"),
    ])
    empty = {"seed": 0, "you": (1.5, 7, 2.25), "bag": [None] * 8, "blocks": {}}
    full = {"seed": 7, "you": (12.5, 9.001, 20.25), "bag": [["stone", 12], None, ["lamp", 1]] + [None] * 5, "blocks": {(10, 8, 7): "air", (3, 9, 7): "bricks", (3, 8, 12): "lamp", (3, 8, 7): "air"}}
    with watch(SAVE) as w:
        for save in (empty, full):
            w.doing = f"to_text({show(save)})"
            got, expected = mine.to_text(copy.deepcopy(save)), ref.to_text(save)
            assert isinstance(got, str), f"should return one text, but it returned {show(got)}"
            for number, (a, b) in enumerate(zip(got.splitlines(), expected.splitlines()), start=1):
                assert a == b, f"line {number} should be: {b}   But it's: {a}"
            assert len(got.splitlines()) == len(expected.splitlines()), f"should have {len(expected.splitlines())} lines, but it has {len(got.splitlines())}"
            assert got == expected, "every line is right, but each one needs a \\n at its end, also the last one"
        for text, low, high in (("5", 1, 9), ("1", 1, 9), ("9", 1, 9), ("-3", -5, 0)):
            w.doing = f"whole_number({text!r}, {low}, {high})"
            got = mine.whole_number(text, low, high)
            assert got == int(text) and isinstance(got, int), f"should be {text}, but it's {show(got)}. (Is it a number, and not a text?)"
        for text, low, high in (("0", 1, 9), ("10", 1, 9), ("999999999", 1, 25), ("-1", 0, 5), ("cat", 1, 9), ("", 1, 9), ("2.5", 1, 9)):
            w.doing = f"whole_number({text!r}, {low}, {high})"
            refused(mine.whole_number, (text, low, high), text)
        names = {"stone", "lamp", "sand"}
        for line in ("seed 7", "seed 0", "you 12.5 9 20.25", "bag empty", "bag stone 12", "bag lamp 25", "block 3 8 7 air", "block 47 23 0 lamp", "block 0 1 47 sand"):
            w.doing = f"read_line({line!r}, names)"
            got, expected = mine.read_line(line, set(names)), ref.read_line(line, names)
            assert close(got, expected), f"should be {show(expected)}, but it's {show(got)}"
        for line, why in (("bag stone 99999", "99999 is more than LIMIT"), ("bag stone 0", "a slot has at least 1 block"), ("bag gold 5", "this block doesn't exist"), ("bag stone", "the number is missing"),
                          ("bag stone 3 4", "that's one word too many"), ("block 3 0 7 air", "the base has the height 0, and nobody digs that"), ("block 48 8 7 air", "x goes up to 47"), ("block 3 24 7 air", "y goes up to 23"),
                          ("block 3 8 -1 air", "z starts at 0"), ("block 3 8 48 air", "z goes up to 47"), ("block 3 8 7 cheese", "this block doesn't exist"), ("block 3 8 7", "the name is missing"), ("block 3 eight 7 air", "eight isn't a number"), ("seed", "the number is missing"),
                          ("seed -4", "it's below 0"), ("seed 1000000", "it's above 999999"), ("seed 1 2", "that's one word too many"), ("you 1 2", "one number is missing"), ("you 1 2 inf", "you would be outside of the world"),
                          ("you nan 9 9", "that isn't a number"), ("speed 100", "there's no such word"), ("", "the line is empty"), ("bag air 3", "air isn't a block")):
            w.doing = f"read_line({line!r}, names)"
            refused(mine.read_line, (line, set(names)), None, why)
        w.doing = "saving and loading"
        assert close(mine.from_text(mine.to_text(copy.deepcopy(full)), NAMES), full), "after to_text and from_text, it should be the same save again"


def refused(function, args, has, why=""):
    """It must raise ValueError, and nothing else."""
    try:
        got = function(*args)
    except ValueError as error:
        assert has is None or has in str(error), f"raises ValueError, as it should. But its message should have {has!r} in it: {error}"
        return
    except (IndexError, TypeError, KeyError) as error:
        raise AssertionError(f"should raise ValueError{', because ' + why if why else ''}. But it crashed with {type(error).__name__}: {error}. Look at how many words there are before you use them") from None
    raise AssertionError(f"should raise ValueError{', because ' + why if why else ''}. But it returned {show(got)}")
