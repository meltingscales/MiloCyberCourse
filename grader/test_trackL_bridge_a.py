"""trackL, L18 (jump), L21 (hills) and L22 (digger): the learner's functions against the reference, on many inputs. No window is opened.

The helpers (compare, watch, ...) are those of the graphics lessons.
"""
import copy
import math
import random

import pytest

from helpers import check_answers, learner, load_module, reference
from test_trackL_graphics import P, close, compare, show, watch

C = "trackL-gamesAndGraphics"
JUMP = f"{P}/L18_jump/jump.py"
HILLS = f"{P}/L21_hills/hills.py"
DIGGER = f"{P}/L22_digger/digger.py"
LESSONS = ["L18_jump", "L21_hills", "L22_digger"]


@pytest.mark.parametrize("rel", [
    pytest.param(f"{P}/{lesson}/quiz.txt", id=lesson.split("_")[0], marks=pytest.mark.item(C, f"{lesson.split('_')[0]}", "quick quiz", files=[f"{P}/{lesson}/quiz.txt"]))
    for lesson in LESSONS])
def test_quiz(note, rel):
    note(f"{check_answers(rel)} answers correct")


def small(value) -> str:
    """As show(), but a level or a big world is only named."""
    if isinstance(value, list) and value and isinstance(value[0], str):
        return "level"
    if isinstance(value, dict) and len(value) > 4:
        return f"<a world with {len(value)} blocks>"
    return show(value)


def explained(rel, name, cases, before=""):
    """For answers with True and False: each case has a sentence about what it's for, because the wrong answer alone says little."""
    mine, ref = load_module(learner(rel)), load_module(reference(rel))
    with watch(rel) as w:
        for args, why in cases:
            w.doing = f"{before}{name}({', '.join(map(small, args))})"
            given = copy.deepcopy(args)
            got, expected = getattr(mine, name)(*given), getattr(ref, name)(*copy.deepcopy(args))
            assert got is expected, f"should be {show(expected)}, but it's {show(got)}. {why}"
            assert given == args, "the answer is right, but the function changed what it got. It should only look"


# ---------------- L18 jump ----------------
ROOM = ["......",
        "......",
        "...#..",
        "#.....",
        "##..##"]
HERE = 'level = ["......", "......", "...#..", "#.....", "##..##"]: '


def rooms(rng):
    return ["".join("#" if rng.random() < 0.25 else "." for _ in range(8)) for _ in range(7)]


@pytest.mark.item(C, "L18", "Jump: gravity, and the cells that you touch", files=[JUMP])
def test_L18_fall_cells():
    compare(JUMP, "fall", [(-20, 0.1), (0, 0.1), (0, 0.02), (2.5, 0.2), (-12, 0.1), (-1, 0.1), (14.9, 0.1), (15, 0.5), (0, 3), (-12, 0)], mistakes=[
        (lambda s, t: s + 30 * t, "Nobody falls faster than FASTEST"),
        (lambda s, t: 15, "min and max: which one keeps the number from getting ABOVE 15?"),
        (lambda s, t: min(s + 30, 15), "GRAVITY is for a whole second. Take it times the seconds"),
        (lambda s, t: max(s - 30 * t, -15), "y grows down here, so falling makes the speed bigger"),
        (lambda s, t: min(30 * t, 15), "The old speed counts, too: gravity only adds to it"),
        (lambda s, t: min(s + 30 * t, 15) * t, "That's the way. This function only gives back the speed"),
    ])
    rng = random.Random(18)
    cases = [(3.1, 0.7), (3.5, 0.7), (0.0, 0.7), (4.3, 1.9), (2.0, 1.0), (-0.4, 0.7), (-1.5, 0.3), (6.25, 0.5)] + [(rng.uniform(-3, 20), rng.uniform(0.1, 4)) for _ in range(60)]
    mine, ref = load_module(learner(JUMP)), load_module(reference(JUMP))
    with watch(JUMP) as w:
        for start, size in cases:
            w.doing = f"cells({show(start)}, {show(size)})"
            got, expected = mine.cells(start, size), ref.cells(start, size)
            assert not isinstance(got, range), "is right, but it's still a range. Make a list out of it: list(range(...))" if list(got) == expected else f"should be {expected}, but it's {got}"
            assert isinstance(got, list), f"should give back a list, {expected}, but it gave {show(got)}"
            if got != expected:
                tip = ("The last one is missing: a range stops BEFORE its end" if got == expected[:-1] else
                       "Below 0, int goes the wrong way: int(-0.4) is 0. math.floor(-0.4) is -1" if start < 0 else
                       f"It begins at {show(start)} and ends at {show(start + size)}. math.floor of both")
                raise AssertionError(f"should be {expected}, but it's {show(got)}. {tip}")
            assert all(type(n) is int for n in got), f"should have whole numbers in it, but it's {show(got)}"


@pytest.mark.item(C, "L18", "Jump: is there room?", files=[JUMP])
def test_L18_has_room():
    rng = random.Random(19)
    explained(JUMP, "has_room", [
        ((ROOM, 1.1, 0.05), "There's only air around you"),
        ((ROOM, 3.1, 2.05), "You'd be in the block in column 3, row 2"),
        ((ROOM, 2.6, 2.05), "Your left side is in the air, but your right side is in column 3. Look at every cell that you touch"),
        ((ROOM, 3.6, 2.05), "Your left side is still in column 3. One full cell is enough for a no"),
        ((ROOM, 3.1, 1.5), "Your feet are at 2.4, in row 2, and there's a block"),
        ((ROOM, 3.1, 2.8), "Your head is at 2.8, in row 2, and there's a block"),
        ((ROOM, 2.2, 2.05), "The block is next to you, and you don't touch it: you end at 2.9"),
        ((ROOM, 0.2, 2.0), "You go down to 2.9. The block below begins at 3"),
        ((ROOM, -0.2, 0.05), "Your left side would be outside of the level. There's a wall"),
        ((ROOM, 5.2, 0.05), "You end at 5.9, and the last column is 5. That's still inside"),
        ((ROOM, 5.5, 0.05), "Your right side would be in column 6, and the last one is 5. There's a wall"),
        ((ROOM, 2.2, -0.5), "Above the level, it's open"), ((ROOM, 2.2, -3.0), "Above the level, it's open"),
        ((ROOM, 1.2, -1.5), "Above the level, it's open. And careful: level[-1] is the LAST row"),
        ((ROOM, 2.2, 4.5), "You fall out through a gap: below the level, it's open"), ((ROOM, 0.2, 7.0), "Below the level, it's open"),
        ((ROOM, -3.0, 9.0), "The walls on the left and right have no end, neither above nor below the level")], HERE)
    explained(JUMP, "has_room", [((level := rooms(rng), rng.uniform(-0.5, 8), rng.uniform(-1, 7)), f"The level is {level}") for _ in range(200)])


@pytest.mark.item(C, "L18", "Jump: a step in two parts, and standing", files=[JUMP])
def test_L18_step():
    rng, ref = random.Random(20), load_module(reference(JUMP))
    steps = [(ROOM, 1.1, 0.05, 0.2, 0.1), (ROOM, 2.2, 2.05, 0.2, 0.1), (ROOM, 1.1, 2.05, -0.2, 0.3), (ROOM, 4.05, 2.05, -0.2, -0.1), (ROOM, 4.2, 3.05, 0.1, 0.2), (ROOM, 2.25, 0.95, 0.1, 0.2),
             (ROOM, 5.2, 0.05, 0.2, 0.0), (ROOM, 0.1, 2.05, 0.0, 0.2)]
    while len(steps) < 200:
        level, x, y = rooms(rng), rng.uniform(0, 7.3), rng.uniform(0, 6)
        if ref.has_room(level, x, y):
            steps.append((level, x, y, rng.uniform(-0.5, 0.5), rng.uniform(-0.5, 0.5)))
    compare(JUMP, "step", steps, shown=small, mistakes=[
        (lambda v, x, y, dx, dy: (x + dx, y + dy) if ref.has_room(v, x + dx, y + dy) else (x, y), "The step was refused as a whole. Try x and y one after the other: a wall on the side doesn't stop you from falling"),
        (lambda v, x, y, dx, dy: (x + dx, y + dy), "That's inside of a block. Ask has_room for each part"),
        (lambda v, x, y, dx, dy: (x + dx if ref.has_room(v, x + dx, y) else x, y + dy if ref.has_room(v, x, y + dy) else y), "Both parts were tested from the old place. Test the second one from the x that you have after the first"),
        (lambda v, x, y, dx, dy: ref.step(v, x, y, dx, 0) if not ref.has_room(v, x, y + dy) else (x + dx if ref.has_room(v, x + dx, y + dy) else x, y + dy), "First x, and then y, not the other way round"),
    ])
    explained(JUMP, "on_ground", [
        ((ROOM, 0.2, 2.08), "You go down to 2.98, and the ground begins at 3. 0.05 lower, there's no room"), ((ROOM, 0.2, 1.9), "The ground is still 0.2 away"),
        ((ROOM, 0.8, 2.08), "Only one foot is on the block, but that's enough. Ask has_room: it knows your whole body"), ((ROOM, 1.2, 2.08), "The block is next to the place below you, and not under you"),
        ((ROOM, 2.4, 3.08), "You're over the gap in the last row"), ((ROOM, 3.1, 1.09), "You stand on the block in row 2"),
        ((ROOM, 3.1, 3.02), "There's a block above your head, and not under your feet"), ((ROOM, 2.2, 8.0), "You've fallen out of the level")], HERE)


# ---------------- L21 hills ----------------
@pytest.mark.item(C, "L21", "Hills: posts, and the way between them", files=[HILLS])
def test_L21_hill():
    rng, ref = random.Random(21), load_module(reference(HILLS))
    compare(HILLS, "posts", [(4, 5, 3, 17), (4, 1, 3, 17), (99, 12, 0, 1), (12345, 30, 5, 9), (0, 3, 2, 4)], mistakes=[
        (lambda seed, many, low, high: [random.Random(seed).uniform(low, high)] * many, "Every number is the same: make the generator once, before the loop"),
        (lambda seed, many, low, high: ref.posts(seed, many + 1, low, high), "That's one too many"),
        (lambda seed, many, low, high: [r := random.Random(seed), [r.randint(low, high) for _ in range(many)]][1], "uniform gives numbers with decimals, randint doesn't"),
    ])
    compare(HILLS, "mix", [(10, 20, 0.5), (10, 20, 0), (10, 20, 1), (20, 10, 0.25), (3.5, 3.5, 0.7), (0, 8, 0.75), (-4, 4, 0.125)], mistakes=[
        (lambda a, b, part: a * part + b * (1 - part), "The weights are swapped. With part = 0, you're still at a"),
        (lambda a, b, part: (a + b) / 2, "That's always the middle. part says how much b counts"),
        (lambda a, b, part: a + b * part, "The weights have to make 1 together: b gets part, and a gets 1 - part"),
    ])
    some = [5.0, 13.0, 9.0, 4.0]
    compare(HILLS, "hill", [(some, 0, 8), (some, 8, 8), (some, 2, 8), (some, 6, 8), (some, 12, 8), (some, 23, 8), (some, 3, 4), (some, 1, 1), (some, 2, 1), (some, 7, 5)]
            + [([rng.uniform(3, 17) for _ in range(9)], rng.randrange(8 * gap), gap) for gap in (1, 2, 4, 8, 14) for _ in range(12)], mistakes=[
        (lambda h, x, gap: ref.mix(h[x // gap], h[x // gap + 1], x % gap / gap), "The height should be a whole number: int(...)"),
        (lambda h, x, gap: round(ref.mix(h[x // gap], h[x // gap + 1], x % gap / gap)), "Cut off the decimals with int, and don't round"),
        (lambda h, x, gap: int(h[x // gap]), "That's only the post on the left. The one after it counts, too"),
        (lambda h, x, gap: int(ref.mix(h[x // gap + 1], h[x // gap], x % gap / gap)), "The two posts are swapped: the one on the left comes first"),
        (lambda h, x, gap: int(ref.mix(h[x // 8], h[x // 8 + 1], x % 8 / 8)), "The posts aren't always 8 apart: use gap"),
        (lambda h, x, gap: int(ref.mix(h[x // gap], h[x // gap + 1], x % gap)), "The part goes from 0 to 1, so divide by gap"),
    ])


@pytest.mark.item(C, "L21", "Hills: a map between four posts", files=[HILLS])
def test_L21_map():
    rng, ref = random.Random(22), load_module(reference(HILLS))
    table = [[6, 10, 3], [12, 4, 8], [5, 13, 9]]
    many = [[rng.uniform(3, 17) for _ in range(7)] for _ in range(6)]
    compare(HILLS, "map_height", [(table, 0, 0, 8), (table, 4, 0, 8), (table, 0, 4, 8), (table, 4, 4, 8), (table, 6, 2, 8), (table, 13, 9, 8), (table, 3, 7, 4)]
            + [(many, rng.randrange(6 * gap), rng.randrange(5 * gap), gap) for gap in (1, 2, 4, 8) for _ in range(12)], shown=lambda v: small(v) if v is not many else "table", mistakes=[
        (lambda t, x, y, gap: ref.map_height([list(row) for row in zip(*t)], x, y, gap), "Rows and columns are swapped. The row comes first, and it comes from y: table[row][column]"),
        (lambda t, x, y, gap: ref.map_height(t, x, y // gap * gap, gap), "Only the two posts above you count here. The two below you are missing, or the last mix"),
        (lambda t, x, y, gap: t[y // gap][x // gap], "That's only one of the four posts"),
        (lambda t, x, y, gap: int(ref.map_height(t, x, y, gap)), "Keep the decimals here: the map needs them for its colors"),
        (lambda t, x, y, gap: sum(t[y // gap + b][x // gap + a] for a in (0, 1) for b in (0, 1)) / 4, "That's the average of the four. The nearer ones have to count more"),
        (lambda t, x, y, gap: ref.mix(ref.mix(t[y // gap][x // gap], t[y // gap][x // gap + 1], x % gap / gap), ref.mix(t[y // gap + 1][x // gap], t[y // gap + 1][x // gap + 1], x % gap / gap), 1 - y % gap / gap),
         "Top and bottom are swapped in the last mix. At down = 0, it's all the top"),
    ])


@pytest.mark.item(C, "L21", "Hills: a column, and a world as a dictionary", files=[HILLS])
def test_L21_world():
    ref, mine = load_module(reference(HILLS)), load_module(learner(HILLS))
    compare(HILLS, "layers", [(h,) for h in (6, 11, 12, 13, 3, 4, 17)], mistakes=[
        (lambda h: ref.layers(h)[::-1], "The list should begin at the bottom"),
        (lambda h: ["rock"] * (h - 2) + ["soil", "grass"], "High ground has snow on top: SNOW or more"),
        (lambda h: ["rock"] * (h - 2) + ["soil", "snow" if h > 12 else "grass"], "SNOW itself has snow already: >= and not >"),
        (lambda h: ["rock"] * h + ref.layers(h)[-2:], "The list should have exactly `height` names. Two of them are for soil and the top"),
    ])
    world = {(3, 0): "rock", (3, 1): "soil", (3, 2): "grass"}
    with watch(HILLS) as w:
        for place, name in (((3, 3), "brick"), ((3, 2), "air"), ((3, 1), "brick"), ((9, 9), "air"), ((0, 0), "rock"), ((3, 0), "air"), ((3, 0), "rock")):
            w.doing = f"put({world}, {place}, {name!r})"
            a, b = dict(world), dict(world)
            got, expected = mine.put(a, place, name), ref.put(b, place, name)
            if a != b:
                tip = " Air isn't stored: take the place out" if "air" in a.values() else ""
                raise AssertionError(f"afterwards, the world should be {b}, but it's {a}.{tip}")
            if got != expected:
                tip = "Is there a return?" if got is None else "That's what's there now. Ask with get BEFORE you change the world" if got == name else "What was there before?"
                raise AssertionError(f"the world is right afterwards, but the function should give back {expected!r}, and it gave {show(got)}. {tip}")


# ---------------- L22 digger ----------------
@pytest.mark.item(C, "L22", "Digger: an angle, and the block that you mean", files=[DIGGER])
def test_L22_look():
    rng, ref = random.Random(23), load_module(reference(DIGGER))
    compare(DIGGER, "aim", [(0,), (90,), (180,), (-90,), (30,), (-45,), (200,), (750,)], mistakes=[
        (lambda a: (math.cos(a), math.sin(a)), "The angle is in degrees, and Python's sin and cos want math.radians"),
        (lambda a: (math.cos(math.radians(a)), -math.sin(math.radians(a))), "Up and down are swapped: y grows UP here, so there's no minus"),
        (lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a))), "dx and dy are swapped: at 0 degrees, everything goes to the right"),
    ])
    lonely = {(5, 2): "rock"}
    cases = [(lonely, (2.5, 2.5), (1, 0), 9), (lonely, (8.5, 2.5), (-1, 0), 9), (lonely, (5.5, 6.25), (0, -1), 9), (lonely, (5.5, 0.5), (0, 1), 9), (lonely, (2.5, 2.5), (1, 0), 2), (lonely, (2.5, 2.5), (0, 1), 5),
             (lonely, (2.5, 2.5), (1, 0), 2.5), (lonely, (5.5, 2.5), (1, 0), 4)]
    for _ in range(200):
        world = {(rng.randrange(9), rng.randrange(9)): "rock" for _ in range(12)}
        cases.append((world, (rng.uniform(1, 8), rng.uniform(1, 8)), ref.aim(rng.uniform(0, 360)), rng.choice((2, 4.5, 20))))
    mine = load_module(learner(DIGGER))
    with watch(DIGGER) as w:
        w.zero = "In a direction with 0, you never cross a line, so you must not take a step there. Take the smaller one of next_x and next_y"
        for args in cases:
            world, eye, way, far = args
            w.doing = f"look({small(world)}, {show(eye)}, {show(way)}, {far})"
            got, expected = mine.look(*copy.deepcopy(args)), ref.look(*args)
            if close(got, expected):
                continue
            here = tuple(map(math.floor, eye))
            if got is None:
                raise AssertionError(f"should be {show(expected)}, but it's None. The block is near enough")
            if expected is None:
                raise AssertionError(f"should be None: there's no block up to {far}. But it's {show(got)}")
            assert isinstance(got, tuple) and len(got) == 3, f"should give back three things: (place, side, distance). It is {show(got)}"
            if close(got[0], here):
                raise AssertionError("it stopped in the cell where you start. Take the first step before you look for a block")
            assert close(got[0], expected[0]), f"should meet the block {expected[0]} first, but it's {show(got[0])}"
            assert got[1] == expected[1], f"the block is right, but the side should be {expected[1]!r}, and it's {got[1]!r}. Which kind of line did you cross last?"
            raise AssertionError(f"block and side are right, but the distance should be {show(expected[2])}, and it's {show(got[2])}. It's the number before you add 1 / abs(...)")


@pytest.mark.item(C, "L22", "Digger: the place in front, and may I build?", files=[DIGGER])
def test_L22_build():
    rng, ref = random.Random(24), load_module(reference(DIGGER))
    ways = [(0.8, -0.6), (-0.8, 0.6), (0.6, 0.8), (-0.6, -0.8)]
    compare(DIGGER, "in_front", [((6, 2), side, way) for side in "xy" for way in ways] + [((rng.randrange(1, 30), rng.randrange(1, 18)), rng.choice("xy"), rng.choice(ways)) for _ in range(20)], mistakes=[
        (lambda p, s, w: ref.in_front(p, s, (-w[0], -w[1])), "That's the place BEHIND the block. If you fly to the right, you came from the left"),
        (lambda p, s, w: (p[0] - (1 if w[0] > 0 else -1), p[1] - (1 if w[1] > 0 else -1)), "Only the number of `side` changes. The other one stays"),
        (lambda p, s, w: ref.in_front(p, "y" if s == "x" else "x", w), "x and y are swapped: on the side \"x\", only x changes"),
    ])
    world, you = {(4, 3): "rock", (5, 2): "grass", (0, 0): "base"}, (5.1, 3.0)
    edge = "Look at the end of the world: x goes from 0 to COLUMNS - 1, and y from 0 to ROWS - 1"
    explained(DIGGER, "may_build", [
        ((world, (8, 3), you), "There's air, and nobody is in the way"), ((world, (4, 3), you), "There's a block already"), ((world, (5, 3), you), "You're standing there"),
        ((world, (5, 1), you), "It's below your feet, and there's air"), (({}, (5, 2), you), "Under your feet is fine: it only touches you. < and not <="),
        ((world, (5, 4), you), "You go up to 3.9, so the place above your head is free"), ((world, (5, 4), (5.1, 3.4)), "Your head is at 4.3, in this place"),
        ((world, (6, 3), you), "It's next to you: you go up to x = 5.8. Both directions must overlap: and, not or"), ((world, (6, 3), (5.6, 3.0)), "Your right side is at 6.3, in this place"),
        (({}, (4, 3), (4.8, 3.0)), "Your left side is at 4.8, in this place"), (({}, (4, 3), (5.0, 3.0)), "You begin at 5.0, so you only touch it"),
        ((world, (4, 8), (4.0, 2.0)), "It's above you, but far away. Both directions must overlap")]
        + [((world, place, you), edge) for place in ((-1, 3), (32, 3), (31, 19), (0, 1), (3, 20), (3, -1), (31, 0), (0, 19))])
    compare(DIGGER, "may_build", [({}, (rng.randrange(3, 7), rng.randrange(3, 7)), (rng.uniform(3, 7), rng.uniform(3, 7))) for _ in range(150)])


@pytest.mark.item(C, "L22", "Digger: ready for three directions", files=[DIGGER])
def test_L22_three():
    rng, ref, inf = random.Random(25), load_module(reference(DIGGER)), math.inf
    numbers = (0.5, 1.5, 2.5, inf)
    compare(DIGGER, "nearest", [(2, 5, 9), (5, 2, 9), (9, 5, 2), (5, 9, 2), (inf, inf, 3), (inf, 4, inf), (2, 2, 7), (7, 2, 2), (2, 7, 2), (3, 3, 3)]
            + [three for three in ((a, b, c) for a in numbers for b in numbers for c in numbers) if three != (inf, inf, inf)], mistakes=[
        (lambda a, b, c: "x" if a <= b else "y" if b <= c else "z", "x is smaller than y, but what about z? x has to be compared with both"),
        (lambda a, b, c: "x" if a < b and a < c else "y" if b < c else "z", "If two are equally near, the earlier letter wins: <= and not <"),
        (lambda a, b, c: min(a, b, c), "Give back which one it is, \"x\", \"y\" or \"z\", and not the number"),
        (lambda a, b, c: "xyz"[[a, b, c].index(max(a, b, c))], "That's the farthest one"),
    ])
    r = math.radians
    compare(DIGGER, "beam", [(0, 0, 10), (90, 0, 10), (0, 90, 10), (0, -30, 4), (180, 60, 20), (40, 50, 1), (-90, 45, 2)] + [(rng.uniform(0, 360), rng.uniform(-90, 90), rng.uniform(1, 50)) for _ in range(20)], mistakes=[
        (lambda t, u, n: (n * math.cos(u) * math.cos(t), n * math.sin(u), n * math.cos(u) * math.sin(t)), "The angles are in degrees, and Python's sin and cos want math.radians"),
        (lambda t, u, n: (n * math.cos(r(t)), n * math.sin(r(u)), n * math.sin(r(t))), "This beam is longer than `length`. If it's lifted, less is left for the ground: length * cos(lift)"),
        (lambda t, u, n: ref.beam(t, u, n)[::-1], "East and north are swapped: at turn = 0, it all goes to the east"),
        (lambda t, u, n: (ref.beam(t, u, n)[0], ref.beam(t, u, n)[2], ref.beam(t, u, n)[1]), "The order is east, up, north: the height is in the middle"),
        (lambda t, u, n: tuple(part / n for part in ref.beam(t, u, n)), "The beam isn't 1 long: take it times length"),
        (lambda t, u, n: ref.beam(u, t, n), "turn and lift are swapped"),
    ])
