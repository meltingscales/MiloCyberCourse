"""trackL, L8 to L15: the learner's functions against the reference, on many inputs. No window is opened, and nothing needs tkinter.

Numbers are compared with a small tolerance, colors with 1 step of rounding. `mistakes` are typical wrong ways: if the learner's answer is what such a way
gives, the message says so.
"""
import copy
import math
import random
import sys
import time
import traceback

import pytest

from helpers import check_answers, learner, load_module, reference

C = "trackL-gamesAndGraphics"
P = "courses/trackL-gamesAndGraphics"
PIXELS = f"{P}/L8_pixels/pixels.py"
TEXTURES = f"{P}/L9_textures/textures.py"
WIRE = f"{P}/L10_wire_cube/wire.py"
TRIANGLES = f"{P}/L11_textured_cube/triangles.py"
PLANET = f"{P}/L12_planet/planet.py"
RAYS = f"{P}/L13_maze_rays/rays.py"
WALLS = f"{P}/L14_maze_textures/walls.py"
BSP = f"{P}/L15_doom/bsp.py"

LESSONS = ["L8_pixels", "L9_textures", "L10_wire_cube", "L11_textured_cube", "L12_planet", "L13_maze_rays", "L14_maze_textures", "L15_doom"]


@pytest.mark.parametrize("rel", [
    pytest.param(f"{P}/{lesson}/quiz.txt", id=lesson.split("_")[0], marks=pytest.mark.item(C, f"{lesson.split('_')[0]}", "quick quiz", files=[f"{P}/{lesson}/quiz.txt"]))
    for lesson in LESSONS])
def test_L_graphics_quiz(note, rel):
    note(f"{check_answers(rel)} answers correct")


# ---------------- messages a beginner can use ----------------
class Endless(Exception):
    pass


class watch:
    """with watch(rel) as w: `w.doing` says what is being tried. A crash or an endless loop becomes one readable line with its line number."""

    def __init__(self, rel, seconds=8):
        self.path, self.doing, self.seconds = str(learner(rel)), "", seconds
        self.zero = "Which special case does the task mention?"  # the advice for a division by 0

    def __enter__(self):
        self.old = sys.gettrace()
        if self.old is None:  # (a debugger uses the same hook: then there's no time limit)
            deadline = time.monotonic() + self.seconds

            def tracer(frame, event, arg):
                if frame.f_code.co_filename != self.path:
                    return None
                if time.monotonic() > deadline:
                    raise Endless
                return tracer

            sys.settrace(tracer)
        return self

    def __exit__(self, kind, err, tb):
        sys.settrace(self.old)
        if err is None or isinstance(err, NotImplementedError) or not isinstance(err, Exception):
            return False  # fine, not written yet, or pytest's own (fail, skip)
        if isinstance(err, AssertionError):
            pytest.fail(f"{self.doing}: {str(err).splitlines()[0]}", pytrace=False)
        lines = [f.lineno for f in traceback.extract_tb(tb) if f.filename == self.path]
        where = f"line {lines[-1]}: " if lines else ""
        if isinstance(err, Endless):
            text = f"{where}it didn't end after {self.seconds} seconds. Is there a loop that never stops? What has to change in each round?"
        elif isinstance(err, RecursionError):
            text = f"{where}the function calls itself without an end. Does it return at once when there's nothing left, and does each call get fewer things?"
        elif isinstance(err, IndexError):
            text = f"{where}{err}. That place doesn't exist in the list. Which number is too big, or below 0?"
        elif isinstance(err, ZeroDivisionError):
            text = f"{where}ZeroDivisionError: this divides by 0. {self.zero}"
        else:
            text = f"{where}{type(err).__name__}: {err}"
        pytest.fail(f"{self.doing}: {text}", pytrace=False)


def show(value) -> str:
    """Short, and floats without their long tails."""
    if isinstance(value, bool) or value is None:
        return str(value)
    if isinstance(value, float):
        return "0" if abs(value) < 1e-10 else f"{value:.4g}"
    if isinstance(value, (tuple, list)):
        inside = [show(v) for v in value[:14]] + (["..."] if len(value) > 14 else [])
        return ("({})" if isinstance(value, tuple) else "[{}]").format(", ".join(inside))
    text = repr(value)
    return text if len(text) < 200 else text[:200] + "..."


def close(got, expected, tolerance=1e-6) -> bool:
    if isinstance(expected, bool) or expected is None or isinstance(expected, (str, bytes)):
        return got == expected and (got is None) == (expected is None)
    if isinstance(expected, (int, float)):
        if not isinstance(got, (int, float)):
            return False
        return got == expected or (math.isfinite(got) and math.isfinite(expected) and abs(got - expected) <= tolerance * max(1, abs(expected)))
    if isinstance(expected, dict):
        return isinstance(got, dict) and got.keys() == expected.keys() and all(close(got[k], expected[k], tolerance) for k in expected)
    return isinstance(got, (tuple, list)) and len(got) == len(expected) and all(close(a, b, tolerance) for a, b in zip(got, expected))


def compare(rel, name, cases, tolerance=1e-6, mistakes=(), shown=None):
    """Call the function with each case. mistakes: (a wrong way to calculate it, what to say then)."""
    mine, ref = load_module(learner(rel)), load_module(reference(rel))
    with watch(rel) as w:
        for args in cases:
            w.doing = f"{name}({', '.join(map(shown or show, args))})"
            given = copy.deepcopy(args)
            got, expected = getattr(mine, name)(*given), getattr(ref, name)(*copy.deepcopy(args))
            if not close(got, expected, tolerance):
                if got is None and not hint(got, args, mistakes, tolerance):
                    raise AssertionError(f"should return {show(expected)}, but it returned None. Is there a return, and is it reached?")
                raise AssertionError(f"should be {show(expected)}, but it's {show(got)}" + hint(got, args, mistakes, tolerance))
            assert given == args, "the answer is right, but the function changed a list that it got. It should only look"
    return mine


def hint(got, args, mistakes, tolerance=1e-6):
    for wrong, advice in mistakes:
        try:
            if close(got, wrong(*args), tolerance):
                return f". {advice}"
        except Exception:  # noqa: BLE001 (a wrong way may crash on some inputs)
            continue
    return ""


def same_picture(got, expected, tolerance=0):
    assert isinstance(got, list) and got and all(isinstance(row, list) for row in got), f"should be a list of rows, and each row a list of colors. It is {show(got)}"
    assert len(got) == len(expected), f"should have {len(expected)} rows, it has {len(got)}. Is the height the number of rows?"
    for y, (a, b) in enumerate(zip(got, expected)):
        assert len(a) == len(b), f"row {y} should have {len(b)} pixels, it has {len(a)}"
        for x, (color, right) in enumerate(zip(a, b)):
            assert close(color, right, tolerance), f"the pixel in column {x} of row {y} should be {show(right)}, it's {show(color)}"


A, B, X = (10, 20, 30), (200, 100, 50), (255, 255, 255)


# ---------------- L8 pixels ----------------
@pytest.mark.item(C, "L8", "a new picture", files=[PIXELS])
def test_L8_new_frame():
    mine = load_module(learner(PIXELS))
    with watch(PIXELS) as w:
        for width, height in ((3, 2), (1, 1), (2, 5), (7, 1), (40, 25)):
            w.doing = f"new_frame({width}, {height}, {A})"
            frame = mine.new_frame(width, height, A)
            same_picture(frame, [[A] * width for _ in range(height)])
            if height > 1:
                frame[1][0] = X
                changed = sum(row[0] == X for row in frame)
                assert changed == 1, f"I changed one pixel in row 1, and it changed in {changed} rows. All rows are the same list: make a new one for each row, inside the loop"
            assert mine.new_frame(width, height, B)[0][0] == B, "the second picture has the wrong color. Don't keep the list from the first call"


@pytest.mark.item(C, "L8", "one pixel", files=[PIXELS])
def test_L8_set_pixel():
    mine = load_module(learner(PIXELS))
    with watch(PIXELS) as w:
        for x, y in ((1, 2), (0, 0), (4, 0), (0, 2), (4, 2), (3, 1)):
            w.doing = f"set_pixel({x}, {y}) in a picture that's 5 wide and 3 high"
            frame = [[A] * 5 for _ in range(3)]
            mine.set_pixel(frame, x, y, X)
            places = [(c, r) for r in range(3) for c in range(5) if frame[r][c] == X]
            assert places, "nothing changed"
            assert places == [(x, y)], f"column {places[0][0]} of row {places[0][1]} changed. The row comes first: frame[y][x]"
        for x, y in ((-1, 0), (5, 1), (0, -1), (2, 3), (4, 3), (-5, -3), (99, 99)):
            w.doing = f"set_pixel({x}, {y}), which is outside of a picture that's 5 wide and 3 high"
            frame = [[A] * 5 for _ in range(3)]
            mine.set_pixel(frame, x, y, X)
            places = [(c, r) for r in range(3) for c in range(5) if frame[r][c] != A]
            assert not places, f"column {places[0][0]} of row {places[0][1]} changed. In Python, index -1 is the last one. Check for numbers below 0, too"


@pytest.mark.item(C, "L8", "a line", files=[PIXELS])
def test_L8_draw_line():
    mine = load_module(learner(PIXELS))
    rng = random.Random(8)
    cases = [(1, 1, 8, 1), (3, 2, 3, 9), (8, 1, 1, 1), (3, 9, 3, 2), (0, 0, 9, 9), (9, 0, 0, 9), (1, 2, 9, 5), (2, 9, 5, 0), (4, 4, 4, 4), (0, 0, 1, 0)]
    cases += [tuple(rng.randrange(40) for _ in range(4)) for _ in range(60)]
    with watch(PIXELS) as w:
        for x0, y0, x1, y1 in cases:
            w.doing = f"draw_line from ({x0}, {y0}) to ({x1}, {y1})"
            frame = [[A] * 40 for _ in range(40)]
            mine.draw_line(frame, x0, y0, x1, y1, X)
            places = {(x, y) for y in range(40) for x in range(40) if frame[y][x] == X}
            steps = max(abs(x1 - x0), abs(y1 - y0))
            for end in ((x0, y0), (x1, y1)):
                why = "Both ends belong to the line: that's one pixel more than there are steps" if len(places) == steps else f"The line has {len(places)} pixels, and should have {steps + 1}. The number of steps is the longer way, in x or in y, without its sign"
                assert end in places, f"the pixel {end} is missing. {why}"
            for x, y in places:
                off = min(abs(x - x0 - (x1 - x0) * i / (steps or 1)) + abs(y - y0 - (y1 - y0) * i / (steps or 1)) for i in range(steps + 1))
                assert off <= 0.5 + 1e-6, f"the pixel ({x}, {y}) isn't on the line. Is it rounded with round()? int() only cuts off"
            assert len(places) == steps + 1, f"it has {len(places)} pixels, and should have {steps + 1}. The number of steps is the longer way: the one in x or the one in y"
        w.doing = "draw_line from (-5, 3) to (6, 3), which begins outside of a picture that's 5 wide"
        frame = [[A] * 5 for _ in range(5)]
        mine.draw_line(frame, -5, 3, 6, 3, X)
        assert frame[3] == [X] * 5 and sum(row.count(X) for row in frame) == 5, "row 3 should be painted from the left to the right edge, and nothing else"


@pytest.mark.item(C, "L8", "the pixels in a BMP file", files=[PIXELS])
def test_L8_bmp_pixels():
    mine, ref = load_module(learner(PIXELS)), load_module(reference(PIXELS))
    rng = random.Random(9)
    with watch(PIXELS) as w:
        for width, height in ((4, 1), (4, 2), (1, 1), (2, 3), (3, 2), (5, 4), (13, 7)):
            frame = [[tuple(rng.randrange(256) for _ in range(3)) for _ in range(width)] for _ in range(height)]
            w.doing = f"bmp_pixels({show(frame)})" if width * height <= 6 else f"bmp_pixels of a picture with {width} x {height} pixels"
            before = copy.deepcopy(frame)
            got, right = mine.bmp_pixels(frame), ref.bmp_pixels(frame)
            assert frame == before, "the picture itself changed. reversed(frame) only looks at the rows from the end; frame.reverse() turns the picture around"
            assert isinstance(got, (bytes, bytearray)), f"should return bytes, it returned a {type(got).__name__}. bytes(...) makes them from a list of numbers"
            got = bytes(got)
            if got != right:
                flat = [c for row in reversed(frame) for c in row]
                padding = -3 * width % 4
                top_first = b"".join(bytes(c for r, g, b in row for c in (b, g, r)) + bytes(padding) for row in frame)
                rgb = b"".join(bytes(c for color in row for c in color) + bytes(padding) for row in reversed(frame))
                assert got != top_first, "the rows are in the wrong order. The bottom row of the picture comes first"
                assert got != rgb, "red and blue have changed places. In the file, the order is blue, green, red"
                assert got != bytes(c for r, g, b in flat for c in (b, g, r)), f"the extra zeros are missing. One row has {3 * width} bytes, and that can't be divided by 4"
                assert len(got) == len(right), f"should be {len(right)} bytes, it's {len(got)}. Each row has {3 * width} bytes, and {padding} zeros after it"
                raise AssertionError(f"should be {list(right[:16])}..., it's {list(got[:16])}...")


# ---------------- L9 textures ----------------
def numbered(width, height):
    """A texture in which each pixel is different, so that a message can say which one it was."""
    return [[(x, y, 0) for x in range(width)] for y in range(height)]


@pytest.mark.item(C, "L9", "a checkerboard", files=[TEXTURES])
def test_L9_checkerboard():
    mine, ref = load_module(learner(TEXTURES)), load_module(reference(TEXTURES))
    with watch(TEXTURES) as w:
        for width, height, cell in ((4, 4, 1), (4, 4, 2), (6, 4, 2), (9, 6, 3), (10, 7, 4), (5, 12, 1), (3, 3, 8)):
            w.doing = f"checkerboard({width}, {height}, {cell}, A, B)"
            same_picture([[{A: "A", B: "B"}.get(c, c) for c in row] for row in mine.checkerboard(width, height, cell, A, B)],
                         [["A" if c == A else "B" for c in row] for row in ref.checkerboard(width, height, cell, A, B)])


@pytest.mark.item(C, "L9", "the right pixel", files=[TEXTURES])
def test_L9_pick():
    mine, ref = load_module(learner(TEXTURES)), load_module(reference(TEXTURES))
    rng = random.Random(10)
    cases = [(0.1, 0.1), (0.6, 0.1), (0.1, 0.6), (0, 0), (0.99, 0.99), (0.999, 0), (1.25, 0.1), (7.6, 3.3), (1.0, 1.0), (-0.75, 0.1), (0.1, -0.3), (-3.99, -5.01), (-1e-18, 0.5), (0.5, -1e-18)]
    cases += [(rng.uniform(-4, 4), rng.uniform(-4, 4)) for _ in range(200)]
    with watch(TEXTURES) as w:
        for texture in (numbered(4, 4), numbered(8, 2), numbered(3, 5), numbered(1, 1)):
            width, height = len(texture[0]), len(texture)
            for u, v in cases:
                w.doing = f"pick(a texture that's {width} wide and {height} high, u = {u:.4g}, v = {v:.4g})" + (". Here, % 1 gives exactly 1.0" if 1.0 in (u % 1, v % 1) else "")
                got, right = mine.pick(texture, u, v), ref.pick(texture, u, v)
                if got != right:
                    advice = ""
                    if got == texture[min(int(u % 1 * height), height - 1)][min(int(v % 1 * width), width - 1)] and width == height:
                        advice = ". u belongs to the column, v to the row: texture[y][x]"
                    elif got == texture[min(int(v % 1 * height), height - 1)][min(round(u % 1 * width), width - 1)] or got == texture[min(round(v % 1 * height), height - 1)][min(round(u % 1 * width), width - 1)]:
                        advice = ". Cut off with int(), don't round: 0.9 of the way through pixel 2 is still pixel 2"
                    elif not (0 <= u < 1 and 0 <= v < 1):
                        advice = ". What does % 1 do with this number?"
                    raise AssertionError(f"should be the pixel in column {right[0]} of row {right[1]}, but it's " + (f"column {got[0]} of row {got[1]}" if close(got, (0, 0, 0), 99) else show(got)) + advice)


@pytest.mark.item(C, "L9", "another size", files=[TEXTURES])
def test_L9_resize():
    mine, ref = load_module(learner(TEXTURES)), load_module(reference(TEXTURES))
    with watch(TEXTURES) as w:
        for (width, height), (new_width, new_height) in (((2, 2), (4, 4)), ((4, 2), (4, 2)), ((4, 4), (2, 2)), ((3, 2), (9, 4)), ((8, 8), (3, 5)), ((5, 3), (1, 1)), ((2, 2), (7, 5))):
            w.doing = f"resize(a texture that's {width} wide and {height} high, {new_width}, {new_height})"
            texture = numbered(width, height)
            got, right = mine.resize(texture, new_width, new_height), ref.resize(texture, new_width, new_height)
            if got != right and got == [[texture[int(y / new_height * height)][int(x / new_width * width)] for x in range(new_width)] for y in range(new_height)]:
                raise AssertionError("it takes the top left corner of each new pixel, and should take its middle: (x + 0.5) / width")
            same_picture(got, right)


@pytest.mark.item(C, "L9", "lighter and darker", files=[TEXTURES])
def test_L9_shade():
    mine, ref = load_module(learner(TEXTURES)), load_module(reference(TEXTURES))
    rng = random.Random(11)
    cases = [((200, 100, 50), 0.5), ((200, 100, 50), 2), ((9, 8, 7), 1), ((255, 255, 255), 0), ((0, 0, 0), 3), ((128, 0, 255), 1.5)]
    cases += [(tuple(rng.randrange(256) for _ in range(3)), round(rng.uniform(0, 3), 2)) for _ in range(100)]
    with watch(TEXTURES) as w:
        for color, brightness in cases:
            w.doing = f"shade({color}, {brightness})"
            got, right = mine.shade(color, brightness), ref.shade(color, brightness)
            assert isinstance(got, (tuple, list)) and len(got) == 3, f"should be a color with three numbers, it's {show(got)}"
            assert max(got) <= 255, f"it's {show(got)}, and no part of a color may be above 255"
            assert all(isinstance(part, int) for part in got), f"it's {show(got)}. A color has whole numbers: int(...)"
            assert all(abs(a - b) <= 1 for a, b in zip(got, right)), f"should be {right}, it's {show(got)}"  # cut off or rounded, both are fine


# ---------------- L10 a cube of lines ----------------
def points(rng, how_many, low=-5.0, high=5.0):
    return [tuple(round(rng.uniform(low, high), 2) for _ in range(3)) for _ in range(how_many)]


def flat(a, b, angle):
    s, c = math.sin(math.radians(angle)), math.cos(math.radians(angle))
    return a * c - b * s, a * s + b * c


@pytest.mark.item(C, "L10", "turn a flat point", files=[WIRE])
def test_L10_turn():
    rng = random.Random(12)
    cases = [(1, 0, 0), (1, 0, 90), (0, 1, 90), (3, 4, 180), (2, 1, 360), (1, 1, 45), (5, -2, -90), (0, 0, 77)]
    cases += [(round(rng.uniform(-9, 9), 1), round(rng.uniform(-9, 9), 1), rng.randrange(-360, 361)) for _ in range(100)]
    compare(WIRE, "turn", cases, mistakes=[
        (lambda a, b, angle: (a * math.cos(angle) - b * math.sin(angle), a * math.sin(angle) + b * math.cos(angle)), "math.cos and math.sin want radians: math.radians(angle)"),
        (lambda a, b, angle: flat(a, b, -angle), "It turns the other way round. Look at the two signs again"),
        (lambda a, b, angle: (flat(a, b, angle)[0], flat(flat(a, b, angle)[0], b, angle)[1]), "The second line uses the NEW a. Both lines need the old a and b: use other names for the new ones")])


@pytest.mark.item(C, "L10", "turn a point in space", files=[WIRE])
@pytest.mark.parametrize("function", ["turn_y", "turn_x"])
def test_L10_turn_in_space(function):
    rng = random.Random(13)
    cases = [((1, 2, 3), 0), ((1, 0, 0), 90), ((0, 0, 1), 90), ((0, 1, 0), 90), ((1, 2, 3), 180)] + [(p, rng.randrange(-180, 181)) for p in points(rng, 60)]

    def y(p, angle):
        x, z = flat(p[0], p[2], angle)
        return x, p[1], z

    def x(p, angle):
        return p[0], *flat(p[1], p[2], angle)

    def swapped(p, angle):
        if function == "turn_y":
            z, a = flat(p[2], p[0], angle)
            return a, p[1], z
        z, a = flat(p[2], p[1], angle)
        return p[0], a, z

    compare(WIRE, function, cases, mistakes=[(x if function == "turn_y" else y, "That's the other axis. Which of the three numbers has to stay?"),
                                             (swapped, "It turns the other way round. The order counts: " + ("turn(x, z, angle)" if function == "turn_y" else "turn(y, z, angle)"))])


@pytest.mark.item(C, "L10", "from space to the screen", files=[WIRE])
def test_L10_project():
    rng = random.Random(14)
    cases = [((0, 0, 5), 160, 100, 100), ((1, 0, 2), 160, 100, 100), ((0, 1, 2), 160, 100, 100), ((-1, -1, 4), 160, 100, 130), ((1, 1, -2), 160, 100, 100), ((1, 1, 0), 160, 100, 100), ((1, 1, 0.05), 160, 100, 100), ((1, 1, 0.1), 160, 100, 100)]
    cases += [(p, *rng.choice([(160, 100, 100), (320, 200, 250), (64, 64, 40)])) for p in points(rng, 80, -3, 8)]
    compare(WIRE, "project", cases, mistakes=[
        (lambda p, w, h, z: (w / 2 + z * p[0] / p[2], h / 2 + z * p[1] / p[2]), "It's upside down. On the screen, y grows downwards: height / 2 MINUS ..."),
        (lambda p, w, h, z: (w / 2 + z * p[0] / p[2], h / 2 - z * p[1] / p[2]), "This point is behind you, or in your eye: z is below 0.1"),
        (lambda p, w, h, z: (z * p[0] / p[2], -z * p[1] / p[2]), "The middle of the screen is at (width / 2, height / 2), and not at (0, 0)"),
        (lambda p, w, h, z: tuple(map(round, (w / 2 + z * p[0] / p[2], h / 2 - z * p[1] / p[2]))), "Don't round here"),
        (lambda p, w, h, z: tuple(map(int, (w / 2 + z * p[0] / p[2], h / 2 - z * p[1] / p[2]))), "Don't cut off the decimals here"),
        (lambda p, w, h, z: (w / 2 + z * p[0], h / 2 - z * p[1]), "What's far away has to look smaller: divide by z")])


@pytest.mark.item(C, "L10", "the edges of a box", files=[WIRE])
def test_L10_edges():
    cube = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    box = [(x, y, z) for z in (0, 2) for y in (1, 5) for x in (-3, 4)]
    mixed = random.Random(15).sample(box, 8)
    mine, ref = load_module(learner(WIRE)), load_module(reference(WIRE))
    with watch(WIRE) as w:
        for name, corners in (("two corners", [(0, 0, 0), (0, 0, 1)]), ("two corners that are not joined", [(0, 0, 0), (1, 0, 1)]), ("the cube", cube), ("a long box", box), ("the same box in another order", mixed), ("no corners at all", [])):
            w.doing = f"edges of {name}, {show(corners)}"
            got, right = mine.edges(corners), ref.edges(corners)
            assert isinstance(got, list), f"should be a list of pairs, it's {show(got)}"
            pairs = [tuple(pair) for pair in got]
            both = [p for p in pairs if (p[1], p[0]) in pairs]
            assert not both, f"{both[0]} is there twice, in both directions. Let j begin at i + 1" if both[0][0] != both[0][1] else f"{both[0]} joins a corner with itself. Let j begin at i + 1"
            extra = [p for p in pairs if p not in right]
            assert not extra, f"{extra[0]} isn't an edge: {corners[extra[0][0]]} and {corners[extra[0][1]]}. Exactly ONE number may be different" if extra[0][::-1] not in right else f"{extra[0]} should be {extra[0][::-1]}: the smaller place comes first"
            missing = [p for p in right if p not in pairs]
            assert not missing, f"{missing[0]} is missing: {corners[missing[0][0]]} and {corners[missing[0][1]]}. (It found {len(pairs)} of {len(right)} edges.)"
            assert len(pairs) == len(right), f"there are {len(right)} edges, and it returned {len(pairs)} pairs"


# ---------------- L11 triangles ----------------
def triangle_cases(seed, how_many):
    rng = random.Random(seed)

    def point():
        return round(rng.uniform(0, 30), 1), round(rng.uniform(0, 30), 1)
    return [(point(), point(), point()) for _ in range(how_many)]


@pytest.mark.item(C, "L11", "which side of the line?", files=[TRIANGLES])
def test_L11_edge():
    cases = [((0, 0), (10, 0), (5, 3)), ((0, 0), (10, 0), (5, -3)), ((0, 0), (10, 0), (5, 0)), ((2, 1), (2, 9), (6, 5))] + triangle_cases(16, 100)
    compare(TRIANGLES, "edge", cases, mistakes=[(lambda a, b, p: -((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])), "The size is right, but the sign isn't. Which of the two products comes first?")])


def corner_areas(a, b, c, p):
    def area(q, r, s):
        return (r[0] - q[0]) * (s[1] - q[1]) - (r[1] - q[1]) * (s[0] - q[0])
    return area(a, b, c), area(b, c, p), area(c, a, p), area(a, b, p)


@pytest.mark.item(C, "L11", "three weights", files=[TRIANGLES])
def test_L11_weights():
    rng = random.Random(17)
    big = ((0, 0), (10, 0), (0, 10))
    cases = [(*big, (2, 3)), (*big, (0, 0)), (*big, (10, 0)), (*big, (0, 10)), (*big, (5, 5)), (*big, (9, 9)), (*big, (-1, 5)), (*big, (5, -0.5)), ((0, 0), (0, 10), (10, 0), (2, 3)),
             ((1, 1), (2, 2), (3, 3), (2, 2)), ((4, 4), (4, 4), (4, 4), (4, 4)),
             ((0, 0), (0.1, 0), (0.1, 0.3), (0.05, 0.15 + 1e-12))]  # on the edge, apart from a rounding error
    for a, b, c in triangle_cases(18, 120):
        if abs(corner_areas(a, b, c, a)[0]) < 5:
            continue
        share = [rng.random() for _ in range(3)]
        cases.append((a, b, c, tuple(sum(s * corner[i] for s, corner in zip(share, (a, b, c))) / sum(share) for i in (0, 1))))
        cases.append((a, b, c, (round(rng.uniform(0, 30), 1), round(rng.uniform(0, 30), 1))))

    def no_check(a, b, c, p):
        whole, x, y, z = corner_areas(a, b, c, p)
        return x / whole, y / whole, z / whole

    def not_divided(a, b, c, p):
        return corner_areas(a, b, c, p)[1:]

    def next_corner(a, b, c, p):
        x, y, z = no_check(a, b, c, p)
        return z, x, y

    def one_direction(a, b, c, p):
        return None if min(corner_areas(a, b, c, p)[1:]) < 0 else no_check(a, b, c, p)

    def too_strict(a, b, c, p):
        return None if min(no_check(a, b, c, p)) <= 0 else no_check(a, b, c, p)

    def crack(a, b, c, p):
        return None if min(no_check(a, b, c, p)) < 0 else no_check(a, b, c, p)

    compare(TRIANGLES, "weights", cases, mistakes=[
        (no_check, "The point is outside: one of the weights is below 0, so return None"), (not_divided, "Divide each of them by the whole area, edge(a, b, c)"),
        (next_corner, "The weights are right, but they belong to other corners: the weight of a comes from edge(b, c, p)"),
        (crack, "This point is on the edge, and only a rounding error puts it outside. Compare with -TINY, or you'll get cracks between two triangles"),
        (too_strict, "This point is exactly on the edge, and that still belongs to the triangle"),
        (one_direction, "This triangle goes the other way round, so all its areas are below 0. Divide first, and look for the sign after that")])


@pytest.mark.item(C, "L11", "which sides look at you?", files=[TRIANGLES])
def test_L11_faces_you():
    cases = [((0, 0), (10, 0), (10, 10)), ((0, 0), (10, 10), (10, 0)), ((0, 0), (5, 5), (10, 10))] + triangle_cases(19, 60)
    compare(TRIANGLES, "faces_you", cases, mistakes=[(lambda a, b, c: corner_areas(a, b, c, a)[0] < 0, "It's the other way round. y grows down on the screen: draw the three points on paper"),
                                                     (lambda a, b, c: corner_areas(a, b, c, a)[0] >= 0, "You see this one exactly from the side: it has no area")])


def random_shares(rng):
    a, b = sorted((round(rng.random(), 2), round(rng.random(), 2)))
    return (a, round(b - a, 2), round(1 - b, 2))


@pytest.mark.item(C, "L11", "mix u and v", files=[TRIANGLES])
def test_L11_mix():
    rng = random.Random(20)
    corners = [(0, 0), (1, 0), (1, 1)]
    cases = [((1, 0, 0), corners), ((0, 1, 0), corners), ((0, 0, 1), corners), ((0.5, 0.25, 0.25), corners)]
    cases += [(random_shares(rng), [(rng.randrange(3), rng.randrange(3)) for _ in range(3)]) for _ in range(60)]
    compare(TRIANGLES, "mix", cases, mistakes=[(lambda s, uvs: tuple(sum(p * uv[i] for p, uv in zip(s, uvs)) for i in (1, 0)), "u and v have changed places")])


@pytest.mark.item(C, "L11", "mix with depth", files=[TRIANGLES])
def test_L11_mix_deep():
    rng = random.Random(21)
    corners = [(0, 0), (1, 0), (1, 1)]
    cases = [((0.5, 0.5, 0), corners, (2, 10, 5)), ((0.2, 0.3, 0.5), corners, (4, 4, 4)), ((1, 0, 0), corners, (2, 3, 4)), ((0, 0.5, 0.5), corners, (1, 1, 9))]
    cases += [(random_shares(rng), [(rng.randrange(3), rng.randrange(3)) for _ in range(3)], tuple(round(rng.uniform(1, 9), 1) for _ in range(3))) for _ in range(60)]

    def quick(shares, uvs, depths):
        return tuple(sum(s * uv[i] for s, uv in zip(shares, uvs)) for i in (0, 1))

    def not_one(shares, uvs, depths):
        return quick([s / d for s, d in zip(shares, depths)], uvs, depths)

    def times(shares, uvs, depths):
        parts = [s * d for s, d in zip(shares, depths)]
        return quick([p / sum(parts) for p in parts], uvs, depths)

    compare(TRIANGLES, "mix_deep", cases, mistakes=[(quick, "That's the same as in `mix`: the depths don't count yet"), (not_one, "The new weights don't make 1 together. Divide each of them by their sum"),
                                                    (times, "Far corners count MORE now. Divide by the depth, don't multiply")])


# ---------------- L12 a planet ----------------
def arrow(rng):
    while True:
        a = [rng.uniform(-1, 1) for _ in range(3)]
        length = math.hypot(*a)
        if 0.1 < length < 1:
            return tuple(part / length for part in a)


@pytest.mark.item(C, "L12", "the dot product", files=[PLANET])
def test_L12_dot():
    rng = random.Random(22)
    cases = [((1, 0, 0), (1, 0, 0)), ((1, 0, 0), (0, 1, 0)), ((1, 2, 3), (4, 5, 6)), ((1, 0, 0), (-1, 0, 0))] + list(zip(points(rng, 40), points(rng, 40)))
    compare(PLANET, "dot", cases)


@pytest.mark.item(C, "L12", "length 1", files=[PLANET])
def test_L12_unit():
    cases = [((0, 0, 5),), ((3, 4, 0),), ((0, -2, 0),), ((1, 2, 2),)] + [(p,) for p in points(random.Random(23), 60)]
    compare(PLANET, "unit", cases, mistakes=[(lambda a: tuple(p / sum(q * q for q in a) for p in a), "That's divided by the length squared. The length is math.sqrt of it"),
                                             (lambda a: tuple(p / sum(map(abs, a)) for p in a), "The length isn't x + y + z. It's the root of x * x + y * y + z * z")])


@pytest.mark.item(C, "L12", "does the ray hit the ball?", files=[PLANET])
def test_L12_hit_ball():
    rng = random.Random(24)
    cases = [((0, 0, 1), (0, 0, 5), 1), ((0, 0, 1), (0.5, 0, 5), 1), ((0, 0, 1), (3, 0, 5), 1), ((0, 0, 1), (0, 0, -5), 1), ((0, 0.6, 0.8), (0, 6, 8), 2)]
    for _ in range(120):
        direction, radius, away = arrow(rng), round(rng.uniform(0.5, 2), 1), rng.uniform(3, 9)
        cases.append((direction, tuple(round(p * away + rng.uniform(-1.5, 1.5), 2) for p in direction), radius))
        cases.append((direction, tuple(round(-p * away, 2) for p in direction), radius))

    def parts(d, c, r):
        along = sum(a * b for a, b in zip(d, c))
        return along, sum(p * p for p in c) - along * along

    compare(PLANET, "hit_ball", [c for c in cases if abs(parts(*c)[1] - c[2] ** 2) > 0.001 and math.hypot(*c[1]) > c[2] + 0.1], tolerance=1e-5, mistakes=[
        (lambda d, c, r: parts(d, c, r)[0] + math.sqrt(r * r - parts(d, c, r)[1]), "That's the far side of the ball, where the ray comes out again. The near side has a minus"),
        (lambda d, c, r: parts(d, c, r)[0], "That's the place nearest to the center. The ray meets the ball earlier: along MINUS the root"),
        (lambda d, c, r: parts(d, c, r)[0] - math.sqrt(r * r - parts(d, c, r)[1]), "This ball is behind you: along is below 0"),
        (lambda d, c, r: None if parts(d, c, r)[1] > r else parts(d, c, r)[0] - math.sqrt(r * r - parts(d, c, r)[1]), "`beside` is squared, so compare it with radius * radius")])


@pytest.mark.item(C, "L12", "the place on the map", files=[PLANET])
def test_L12_to_uv():
    rng = random.Random(25)
    cases = [((0, 0, -1),), ((1, 0, 0),), ((-1, 0, 0),), ((0, 1, 0),), ((0, -1, 0),), ((0, 1.0000000000000002, 0),), ((0, -1.0000000000000002, 0),)] + [(arrow(rng),) for _ in range(120)]
    mine, ref = load_module(learner(PLANET)), load_module(reference(PLANET))
    mistakes = [(lambda n: (1 - ref.to_uv(n)[0], ref.to_uv(n)[1]), "East and west have changed places, so the map would be mirrored. Is it math.atan2(x, -z)?"),
                (lambda n: (ref.to_uv(n)[0], 1 - ref.to_uv(n)[1]), "North and south have changed places. v is 0 at the top: 0.5 MINUS ..."),
                (lambda n: (0.5 + math.atan2(n[0], n[2]) / (2 * math.pi), ref.to_uv(n)[1]), "It's the back side that's in the middle of the map now. Is there a minus in front of z?"),
                (lambda n: (0.5 + math.atan2(n[0], -n[2]) / math.pi, ref.to_uv(n)[1]), "All the way around is 2 * math.pi. Look at the brackets, too")]
    with watch(PLANET) as w:
        for (normal,) in cases:
            w.doing = f"to_uv({show(normal)})"
            try:
                got = mine.to_uv(normal)
            except ValueError as err:
                raise AssertionError(f"ValueError: {err}. Rounding made y {normal[1]!r}, a tiny bit too big for math.asin. Use min and max to bring it back to -1 ... 1 first") from None
            right = ref.to_uv(normal)
            assert isinstance(got, (tuple, list)) and len(got) == 2, f"should be two numbers, u and v. It's {show(got)}"
            around = abs(got[0] - right[0]) % 1  # u = 0 and u = 1 are the same line on the map
            if min(around, 1 - around) > 1e-6 or abs(got[1] - right[1]) > 1e-6:
                raise AssertionError(f"should be {show(right)}, but it's {show(got)}" + hint(got, (normal,), mistakes))


@pytest.mark.item(C, "L12", "day and night", files=[PLANET])
def test_L12_light():
    rng = random.Random(26)
    cases = [((0, 1, 0), (0, 1, 0)), ((1, 0, 0), (0, 1, 0)), ((0, 1, 0), (0, -1, 0)), ((0.6, 0.8, 0), (1, 0, 0))] + [(arrow(rng), arrow(rng)) for _ in range(60)]
    compare(PLANET, "light", cases, mistakes=[(lambda n, s: sum(a * b for a, b in zip(n, s)), "It has to be at least 0.05, also at night"),
                                              (lambda n, s: max(sum(a * b for a, b in zip(n, s)), 0), "At night, it's 0.05 and not 0"),
                                              (lambda n, s: max(sum(a * b for a, b in zip(n, s)), 0) + 0.05, "0.05 is the smallest value. Don't add it to all of them")])


# ---------------- L13 rays ----------------
MAZES = [["#####", "#...#", "#.#.#", "#...#", "#####"],
         ["########", "#......#", "#..B...#", "#....#.#", "#.S....#", "########"],
         ["##########", "#........#", "##########"],
         ["#.#", "...", "#.#"]]


def random_maze(rng, width=12, height=9):
    return ["".join("#" if x in (0, width - 1) or y in (0, height - 1) or rng.random() < 0.25 else "." for x in range(width)) for y in range(height)]


def flights(seed, how_many):
    """(maze, x, y, dx, dy) from random free cells in random directions."""
    rng = random.Random(seed)
    for i in range(how_many):
        maze = MAZES[i % 4] if i % 3 == 0 else random_maze(rng)
        free = [(x, y) for y, row in enumerate(maze) for x, cell in enumerate(row) if cell == "."]
        column, row = rng.choice(free)
        angle = math.radians(rng.uniform(0, 360))
        yield maze, round(column + rng.uniform(0.1, 0.9), 2), round(row + rng.uniform(0.1, 0.9), 2), math.cos(angle), math.sin(angle)


@pytest.mark.item(C, "L13", "wall or floor?", files=[RAYS])
def test_L13_is_wall():
    maze = ["####", "#..#", "#.B#", "#..#", "####"]
    cases = [(maze, x + a, y + a) for y in range(-1, 6) for x in range(-1, 5) for a in (0, 0.5)] + [(maze, -0.5, 1.5), (maze, 1.5, -0.5), (["...", "..."], 1, 1), (["...", "..."], 2.9, 0.1), (["...", "..."], 3, 0), (["...", "..."], 0, 2), (["...", "..."], -1, 0), (["...", "..."], -0.1, 0)]
    compare(RAYS, "is_wall", cases, mistakes=[
        (lambda m, x, y: not (0 <= y < len(m) and 0 <= x < len(m[0])) or m[int(y)][int(x)] == "#", 'Everything that isn\'t "." is a wall, not only "#"'),
        (lambda m, x, y: True if int(y) < 0 or int(x) < 0 or int(y) >= len(m) or int(x) >= len(m[0]) else m[int(y)][int(x)] != ".", "int(-0.5) is 0, and math.floor(-0.5) is -1. This place is outside"),
        (lambda m, x, y: m[math.floor(y)][math.floor(x)] != ".", "This place is outside, and there's wall everywhere. In Python, index -1 is the last one"),
        (lambda m, x, y: m[int(x)][int(y)] != ".", "The row comes first, and that's y: maze[row][column]")])


@pytest.mark.item(C, "L13", "the way to the next line", files=[RAYS])
def test_L13_to_next_line():
    rng = random.Random(27)
    cases = [(2.25, 0.5), (2.25, -0.5), (2.25, 1), (3.0, 1), (3.0, -1), (0.1, -0.9), (5.5, 0)] + [(round(rng.uniform(0, 12), 2), round(rng.uniform(-1, 1), 2)) for _ in range(120)]
    compare(RAYS, "to_next_line", cases, mistakes=[
        (lambda p, d: (math.floor(p) + 1 - p) / abs(d), "The direction is below 0, so you fly to the left: the next line is floor(position)"),
        (lambda p, d: (p - math.floor(p)) / d, "You never fly backwards: the answer can't be below 0. Both the way and the direction are below 0 here"),
        (lambda p, d: math.floor(p) + 1 - p if d > 0 else p - math.floor(p), "That's the way in this one direction. Divide it by the direction"),
        (lambda p, d: (math.ceil(p) - p) / d, "You stand exactly on a line. The NEXT one is 1 away: floor(position) + 1")])


@pytest.mark.item(C, "L13", "fly to the wall", files=[RAYS])
def test_L13_cast():
    mine, ref = load_module(learner(RAYS)), load_module(reference(RAYS))
    straight = [(MAZES[0], 1.5, 1.5, 1, 0), (MAZES[0], 1.5, 1.5, 0, 1), (MAZES[0], 3.5, 3.5, -1, 0), (MAZES[0], 3.5, 3.5, 0, -1), (MAZES[2], 1.5, 1.5, 1, 0), (MAZES[3], 1.5, 1.5, 1, 0)]
    with watch(RAYS) as w:
        w.zero = "In this direction there's never another line, so its next one is math.inf away. Did you take the farther of the two?"
        for maze, x, y, dx, dy in straight + list(flights(28, 400)):
            w.doing = f"cast from ({x}, {y}) in the direction ({dx:.3f}, {dy:.3f}), in the maze {' '.join(maze) if len(maze) < 6 else 'with the rows ' + ' '.join(maze)}"
            got, right = mine.cast(maze, x, y, dx, dy), ref.cast(maze, x, y, dx, dy)
            assert isinstance(got, (tuple, list)) and len(got) == 2, f"should be two values, (distance, side). It's {show(got)}"
            assert isinstance(got[0], (int, float)), f"the distance should be a number, it's {show(got[0])}"
            if not close(got[0], right[0]):
                steps = "farther than the wall. Is each new cell checked, also the first one?" if got[0] > right[0] else "still on the floor there. After each line, column or row changes by 1 or -1, next_x or next_y grows, and the NEW cell is checked"
                raise AssertionError(f"the wall is {right[0]:.4g} away, but it says {got[0]:.4g}. That's {steps}")
            assert got[1] == right[1], f"the distance is right, but the side should be {right[1]!r}, and it's {got[1]!r}. An x line was crossed last: \"x\". A y line: \"y\""


@pytest.mark.item(C, "L13", "the height of a wall, and the fisheye", files=[RAYS])
def test_L13_height():
    rng = random.Random(29)
    compare(RAYS, "straighten", [(3, 0), (2, 60), (2, -60), (4, 33.5)] + [(round(rng.uniform(0.2, 9), 2), round(rng.uniform(-45, 45), 1)) for _ in range(60)], mistakes=[
        (lambda d, a: d * math.cos(a), "math.cos wants radians: math.radians(angle)"), (lambda d, a: d / math.cos(math.radians(a)), "The way ahead is SHORTER than the ray. Times the cosine, not divided by it"),
        (lambda d, a: d * math.sin(math.radians(a)), "The sine says how far the place is to the side. How far it is ahead: the cosine")])
    mine, ref = load_module(learner(RAYS)), load_module(reference(RAYS))
    with watch(RAYS) as w:
        for ahead, zoom in [(1, 100), (2, 100), (0.5, 100), (3, 110), (7, 110)] + [(round(rng.uniform(0.05, 12), 2), rng.choice([90, 110, 200])) for _ in range(60)]:
            w.doing = f"wall_height({ahead}, {zoom})"
            got, right = mine.wall_height(ahead, zoom), ref.wall_height(ahead, zoom)
            assert isinstance(got, (int, float)) and abs(got - right) <= 1, f"should be {right}, it's {show(got)}"
            assert isinstance(got, int), f"should be a whole number: round(...). It's {got!r}"


# ---------------- L14 textures, walking, crystals ----------------
@pytest.mark.item(C, "L14", "which part of the picture?", files=[WALLS])
def test_L14_wall_u():
    rng = random.Random(30)
    cases = [(3.0, 1.25, "x", 0.9, 0.1), (3.0, 1.25, "x", -0.9, 0.1), (1.25, 3.0, "y", 0.1, 0.9), (1.25, 3.0, "y", 0.1, -0.9), (3.0, 1.25, "x", 0.9, -0.1), (1.25, 3.0, "y", -0.1, -0.9)]
    for _ in range(100):
        a, line, side = round(rng.uniform(0, 9), 2) + 0.003, float(rng.randrange(1, 9)), rng.choice("xy")
        dx, dy = (round(rng.choice([-1, 1]) * rng.uniform(0.1, 0.9), 2) for _ in range(2))
        cases.append((line, a, side, dx, dy) if side == "x" else (a, line, side, dx, dy))

    def never(x, y, side, dx, dy):
        return y % 1 if side == "x" else x % 1

    compare(WALLS, "wall_u", cases, mistakes=[
        (lambda x, y, side, dx, dy: x % 1 if side == "x" else y % 1, 'Wrong direction: side "x" is a wall that stands along y, so its decimals of y count'),
        (never, "The picture would be mirrored on this side: take 1 minus that number"),
        (lambda *a: 1 - never(*a), "The picture would be mirrored on this side. When does the task say 1 minus the number, and when not?")])


@pytest.mark.item(C, "L14", "darker when it's far", files=[WALLS])
def test_L14_brightness():
    compare(WALLS, "brightness", [(d,) for d in (0, 0.5, 3, 6, 10, 10.2, 11, 12, 15, 40)], mistakes=[(lambda d: 1 - d / 12, "It never gets darker than 0.15"), (lambda d: min(1 - d / 12, 0.15), "The bigger of the two counts: max, not min")])


def has_room(maze, x, y, body=0.2):
    return all(maze[math.floor(b)][math.floor(a)] == "." for a in (x - body, x + body) for b in (y - body, y + body))


@pytest.mark.item(C, "L14", "slide along the walls", files=[WALLS])
def test_L14_slide():
    rng = random.Random(31)
    hall = ["#####", "#...#", "#...#", "#####"]
    corner = ["#####", "##..#", "#...#", "#####"]
    cases = [(hall, 1.5, 1.5, 0.3, 0.2), (hall, 3.7, 1.5, 0.3, 0.2), (hall, 1.5, 2.7, 0.3, 0.2), (hall, 3.7, 2.7, 0.3, 0.2), (hall, 1.3, 1.3, -0.3, -0.3), (corner, 1.75, 2.25, 0.1, -0.1), (MAZES[0], 1.75, 1.75, 0.1, 0.1)]
    for maze, x, y, dx, dy in flights(32, 300):
        if maze is not MAZES[3] and has_room(maze, x, y):  # (that one is open at its edges)
            cases.append((maze, x, y, round(dx * 0.3, 2), round(dy * 0.3, 2)))

    def all_or_nothing(m, x, y, a, b):
        return (x + a, y + b) if has_room(m, x + a, y + b) else (x, y)

    def old_x(m, x, y, a, b):
        return (x + a if has_room(m, x + a, y) else x, y + b if has_room(m, x, y + b) else y)

    def y_first(m, x, y, a, b):
        y = y + b if has_room(m, x, y + b) else y
        return x + a if has_room(m, x + a, y) else x, y

    compare(WALLS, "slide", cases, mistakes=[
        (all_or_nothing, "You're stuck at the wall. Test x alone, then y alone, so that one half of the step still counts"),
        (old_x, "You'd end up inside a wall. For the second test, use the new x"),
        (lambda m, x, y, a, b: (x + a, y + b), "You walk through walls. Ask `room` before each half of the step"),
        (y_first, "First x, then y")])


@pytest.mark.item(C, "L14", "where is the crystal, seen from you?", files=[WALLS])
def test_L14_place():
    rng = random.Random(33)
    cases = [(1, 1, 0, 4, 1), (1, 1, 0, 1, 3), (1, 1, 90, 1, 3), (1, 1, 180, 4, 1), (2, 2, 45, 3, 3)]
    cases += [(*(round(rng.uniform(0, 9), 1) for _ in range(2)), rng.randrange(-180, 540), *(round(rng.uniform(0, 9), 1) for _ in range(2))) for _ in range(100)]

    def right(x, y, view, a, b):
        c, s = math.cos(math.radians(view)), math.sin(math.radians(view))
        return (a - x) * c + (b - y) * s, (b - y) * c - (a - x) * s

    compare(WALLS, "place", cases, mistakes=[
        (lambda x, y, view, a, b: right(x, y, math.degrees(view), a, b), "math.cos and math.sin want radians: math.radians(view)"),
        (lambda *c: (right(*c)[0], -right(*c)[1]), "Left and right have changed places"), (lambda *c: tuple(-v for v in right(*c)), "The way goes from YOU to the thing: thing_x - x"),
        (lambda *c: right(*c)[::-1], "First ahead, then right"), (lambda x, y, view, a, b: right(0, 0, view, a, b), "Seen from (0, 0). Take the way from where you stand: thing_x - x")])


@pytest.mark.item(C, "L14", "in front of the wall or behind it?", files=[WALLS])
def test_L14_seen_columns():
    rng = random.Random(34)
    cases = [(2, 4, 3, [5] * 8), (2, 4, 6, [5] * 8), (2, 4, 3, [5, 5, 5, 2, 2, 2, 5, 5]), (-3, 2, 1, [5] * 8), (6, 11, 1, [5] * 8), (-9, 99, 1, [5] * 8), (2, 4, -1, [5] * 8), (2, 4, 0.05, [5] * 8), (-5, -2, 1, [5] * 8), (9, 12, 1, [5] * 8), (0, 7, 5, [5] * 8), (3, 3, 1, [5] * 8)]
    for _ in range(80):
        first = rng.randrange(-8, 18)
        cases.append((first, first + rng.randrange(0, 9), round(rng.uniform(-1, 7), 1), [round(rng.uniform(1, 8), 1) for _ in range(16)]))

    def columns(low, high, test):
        def wrong(first, last, ahead, walls):
            return [c for c in range(low(first), high(last, walls)) if test(ahead, walls, c)]
        return wrong

    start, end = (lambda f: max(f, 0)), (lambda last, walls: min(last, len(walls) - 1) + 1)
    compare(WALLS, "seen_columns", cases, mistakes=[
        (columns(start, lambda last, walls: min(last, len(walls)), lambda a, w, c: 0.1 <= a < w[c]), "The last column belongs to it, too: range stops one before its second number"),
        (columns(start, end, lambda a, w, c: a < w[c]), "It's behind you, so you don't see it at all"),
        (columns(start, end, lambda a, w, c: a >= 0.1), "Compare with the wall in this column: only what's nearer than the wall can be seen"),
        (columns(start, end, lambda a, w, c: a > w[c]), "The other way round: you see it where it's NEARER than the wall"),
        (columns(lambda f: f, end, lambda a, w, c: 0.1 <= a < w[c]), "There's no column below 0 on the screen")])


# ---------------- L15 what DOOM did ----------------
def random_walls(rng, how_many):
    def point():
        return rng.randrange(0, 13), rng.randrange(0, 10)
    out = []
    while len(out) < how_many:
        a, b = point(), point()
        if a != b:
            out.append((a, b, f"wall{len(out)}"))
    return out


SQUARE = [((0, 0), (4, 0), "north"), ((4, 0), (4, 4), "east"), ((4, 4), (0, 4), "south"), ((0, 4), (0, 0), "west")]


@pytest.mark.item(C, "L15", "in front of the wall or behind it?", files=[BSP])
def test_L15_side():
    rng = random.Random(35)
    lying = ((0, 0), (10, 0), "a")
    cases = [(lying, (5, 3)), (lying, (5, -3)), (lying, (5, 0)), (lying, (20, 0)), (((2, 9), (2, 1), "b"), (5, 5)), (lying, (5, 1e-9)), (lying, (5, -1e-9))]
    cases += [(wall, (rng.randrange(13), rng.randrange(10))) for wall in random_walls(rng, 80)]

    def exact(wall, p):
        (ax, ay), (bx, by), _ = wall
        return (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax)

    mine, ref = load_module(learner(BSP)), load_module(reference(BSP))
    with watch(BSP) as w:
        for wall, point in cases:
            w.doing = f"side({show(wall)}, {show(point)})"
            got, right = mine.side(wall, point), ref.side(wall, point)
            assert isinstance(got, (int, float)), f"should be a number, it's {show(got)}"
            if right == 0:
                assert got == 0, f"should be exactly 0, it's {got!r}. This is the rounding error that TINY is for: between -TINY and TINY, return 0"
            assert close(got, right), f"should be {show(right)}, it's {show(got)}" + hint(got, (wall, point), [(lambda *a: -exact(*a), "The size is right, but the sign isn't. Compare with `edge` in L11")])


@pytest.mark.item(C, "L15", "cut a wall", files=[BSP])
def test_L15_split():
    rng = random.Random(36)
    cutter = ((0, 5), (10, 5), "cutter")
    cases = [(((1, 6), (4, 8), "a"), cutter), (((1, 1), (4, 3), "b"), cutter), (((3, 3), (3, 9), "c"), cutter), (((3, 9), (3, 3), "d"), cutter), (((1, 5), (4, 9), "e"), cutter), (((1, 5), (4, 1), "f"), cutter), (((2, 5), (8, 5), "g"), cutter), (((12, 4), (12, 7), "h"), cutter)]
    walls = random_walls(rng, 160)
    cases += list(zip(walls[::2], walls[1::2]))
    mine, ref = load_module(learner(BSP)), load_module(reference(BSP))
    with watch(BSP) as w:
        for wall, by in cases:
            w.doing = f"split({show(wall)}, {show(by)})"
            got, right = mine.split(wall, by), ref.split(wall, by)
            assert isinstance(got, (tuple, list)) and len(got) == 2, f"should be two values, (in front, behind). It's {show(got)}"
            if close(got, right):
                continue
            s, e = ref.side(by, wall[0]), ref.side(by, wall[1])
            advice = f"The ends have the numbers {show(s)} and {show(e)}. "
            if close(got[::-1], right):
                advice += "Your two parts have changed places: the part in front comes first"
            elif None not in right and None in got:
                advice += "One is above 0 and one is below, so this wall has to be cut"
            elif None in right and None not in got:
                advice += "Nothing is on the other side, so don't cut. An end with the number 0 only touches the line"
            elif None not in right and all(isinstance(p, tuple) and len(p) == 3 for p in got) and any(p[2] != wall[2] for p in got):
                advice += "Both parts keep the picture of the wall that you cut"
            elif None not in right and all(close(sorted(g[:2]), sorted(r[:2])) for g, r in zip(got, right)):
                advice += "One part runs backwards now, so its front would look the other way: (start, cut) and (cut, end)"
            else:
                advice += "Is the cut at s / (s - e) of the way?"
            raise AssertionError(f"should be {show(right)}, but it's {show(got)}. {advice}")


def names(tree):
    if not isinstance(tree, dict):
        return repr(tree)
    return "{" + f"{tree['wall'][2]}, front: {names(tree['front'])}, back: {names(tree['back'])}" + "}"


@pytest.mark.item(C, "L15", "build the tree", files=[BSP])
def test_L15_build():
    rng = random.Random(37)
    cases = [[], SQUARE[:1], SQUARE, SQUARE[::-1], [((0, 5), (10, 5), "long"), ((3, 3), (3, 9), "cut"), ((5, 6), (7, 8), "front")], *(random_walls(rng, n) for n in (3, 5, 8, 12) for _ in range(8))]
    mine, ref = load_module(learner(BSP)), load_module(reference(BSP))
    with watch(BSP) as w:
        for walls in cases:
            w.doing = f"build({show(walls)})"
            given = list(walls)
            got, right = mine.build(given), ref.build(list(walls))
            assert given == walls, "the list of walls changed. Take walls[1:] for the others, and don't use pop on the list"
            if right is None:
                assert got is None, f"no walls, so no tree: None. It's {show(got)}"
                continue
            assert isinstance(got, dict) and set(got) == {"wall", "front", "back"}, f'should be a dictionary with the keys "wall", "front" and "back". It\'s {show(got)}'
            assert close(got["wall"], walls[0]), f"the first wall of the list is the cutter, {walls[0][2]!r}. In your tree, it's {show(got['wall'])}"
            check_tree(got, right, "at the top")


def check_tree(got, right, where):
    if right is None or got is None:
        assert got is right, f"{where}, there should be " + ("nothing (None)" if right is None else f"the wall {right['wall'][2]!r}") + f", but there's {'nothing' if got is None else show(got)}"
        return
    assert isinstance(got, dict) and set(got) == {"wall", "front", "back"}, f"{where}, there should be a tree again. It's {show(got)}. Call build for both lists"
    assert close(got["wall"], right["wall"]), (f"{where}, there should be {show(right['wall'])}, but there's {show(got['wall'])}. "
                                               "Is the part in front in the list for the front, the part behind in the other one, and does each list keep its order?")
    check_tree(got["front"], right["front"], f"in front of {right['wall'][2]!r}")
    check_tree(got["back"], right["back"], f"behind {right['wall'][2]!r}")


@pytest.mark.item(C, "L15", "from far to near", files=[BSP])
def test_L15_far_to_near():
    rng = random.Random(38)
    mine, ref = load_module(learner(BSP)), load_module(reference(BSP))
    cases = [([], (1, 1)), (SQUARE[:1], (1, 1)), (SQUARE[:1], (1, -3)), (SQUARE, (2, 2)), (SQUARE, (9, 9)), (SQUARE[:1], (9, 0))]
    cases += [(random_walls(rng, n), (rng.uniform(0, 12), rng.uniform(0, 9))) for n in (2, 3, 5, 9) for _ in range(12)]
    with watch(BSP) as w:
        for walls, eye in cases:
            tree = ref.build(walls)  # the learner's order is tested on a good tree, also if their build isn't right yet
            w.doing = f"far_to_near(the tree {names(tree)}, eye at {show(eye)})"
            got, right = mine.far_to_near(copy.deepcopy(tree), eye), ref.far_to_near(tree, eye)
            assert isinstance(got, list), f"should be a list of walls, it's {show(got)}"
            if close(got, right):
                continue
            a, b = [wall[2] if isinstance(wall, tuple) and len(wall) == 3 else show(wall) for wall in got], [wall[2] for wall in right]
            advice = ". That's from near to far: start with the side where you're NOT" if close(got[::-1], right) else ""
            if len(a) != len(b):
                advice = f". The number of walls in the tree is {len(b)}, and in your list it's {len(a)}"
            raise AssertionError(f"the order should be {show(b)}, but it's {show(a)}{advice}")
