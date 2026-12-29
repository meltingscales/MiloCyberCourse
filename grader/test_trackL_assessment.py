"""trackL, L17: the assessment. Two small games that no lesson has shown, each with a file of rules and a file for the drawing, and the questions.

Version A (Bubbles) and version B (Trails) test the same: borders, an area found with a to-do list, new from old, and the end of a game;
then a mix of two values, and a place in a picture (A) or a ray (B). The answers are compared with the reference on many boards.
"""
import random

import pytest

import test_trackL_games as games
from helpers import check_assessment, either, has_fillmein
from test_trackL_games import call, load_both, same, same_cells, short, watch, wrong

C = "trackL-gamesAndGraphics"
L17 = f"{games.P}/L17_assessment"
A_RULES, A_PAINT, A_QUIZ = f"{L17}/a_bubbles/bubbles.py", f"{L17}/a_bubbles/paint.py", f"{L17}/quiz_a.txt"
B_RULES, B_PAINT, B_QUIZ = f"{L17}/b_trails/trails.py", f"{L17}/b_trails/paint.py", f"{L17}/quiz_b.txt"


def graded(note, lessons: dict, check_a, a, check_b, b):
    """either(), with the lessons to reread in front. `lessons` has them for each function, and the last call says which function it was."""
    def grade(rel):
        try:
            (check_a if rel == a else check_b)(rel)
        except (AssertionError, pytest.fail.Exception) as err:
            text = str(err)
            reread = next((ids for name, ids in lessons.items() if text.startswith(name + "(")), None)
            pytest.fail((f"Worth rereading: {reread}. " if reread and not has_fillmein(rel) else "") + text, pytrace=False)
    either(note, grade, a, b)


# ---------------- version A: Bubbles ----------------
def board_from(text):
    names = {"r": "red", "b": "blue", "y": "yellow", ".": ""}
    return [[names[letter] for letter in row] for row in text.split()]


def boards():
    """Small ones by hand first, because they make the shortest messages. Then many by chance, wide ones and high ones."""
    for text in ("rb rr", "r.. rb. rrb", "rbr brb rbr", "rrr rbr rrr", "... ...", "... b.. bb.", "bbbb rrrb bbrb brrb bbbb", "r", "yy", "y y",
                 "r.r bbb", ".r. .b. .r.", "ry ry by", "rb br"):
        yield board_from(text)
    rng = random.Random(17)
    for _ in range(120):
        width, height = rng.randint(1, 7), rng.randint(1, 6)
        holes = rng.choice([0, 0.2, 0.6])
        yield [["" if rng.random() < holes else rng.choice(["red", "blue", "yellow"]) for _ in range(width)] for _ in range(height)]


def places(board, outside=0):
    return [(x, y) for y in range(-outside, len(board) + outside) for x in range(-outside, len(board[0]) + outside)]


def fallen(ref, board):
    """The board as it is in a real game: nothing floats."""
    return ref.fall(board)


def rules_a(rel):
    mine, ref = load_both(rel)
    with watch(rel) as w:
        for board in boards():
            for x, y in places(board):
                if board[y][x]:
                    same_cells(w, ref.group(board, x, y), call(w, mine, "group", board, x, y), set)
        for board in boards():
            for x, y in places(board, outside=2):
                w.doing = f"can_pop({short(board)}, {x}, {y})"
                try:
                    got = call(w, mine, "can_pop", board, x, y)
                except IndexError:
                    raise AssertionError(f"{w.doing} should give False, but it stopped with an IndexError. Ask first if the place is on the board")
                tip = "" if (x, y) in places(board) else "This place isn't on the board. Remember what board[-1] is"
                same(w, ref.can_pop(board, x, y), got, tip)
        for board in boards():
            got = call(w, mine, "fall", board)
            same(w, ref.fall(board), got)
            assert len({id(row) for row in got}) == len(got), f"{w.doing}: two rows of the new board are the same list, so a change in one changes the other"
            assert not {id(row) for row in got} & {id(row) for row in board}, f"{w.doing}: the new board shares a row with the old one. Make new rows"
        for board in boards():
            board = fallen(ref, board)
            for x, y in [*places(board), (-1, 0), (0, len(board))]:
                same(w, ref.pop(board, x, y), call(w, mine, "pop", board, x, y))
        for board in [*boards(), *(fallen(ref, b) for b in boards())]:
            same(w, ref.is_over(board), call(w, mine, "is_over", board))


def near(w, expected, got, kind, tolerance, tip=""):
    """A tuple of numbers, nearly the same ones: another order of the same sum rounds differently."""
    fine = isinstance(got, tuple) and len(got) == len(expected) and all(isinstance(v, kind) and not isinstance(v, bool) for v in got)
    if isinstance(got, list):
        tip = "It has to be a tuple, with round brackets"
    elif fine or not isinstance(got, tuple):
        pass
    elif kind is int and any(isinstance(v, float) for v in got):
        tip = "Round each part to a whole number"
    assert fine and all(abs(a - b) <= tolerance for a, b in zip(expected, got)), wrong(w, expected, got, tip)


def paint_a(rel):
    mine, ref = load_both(rel)
    rng = random.Random(17)

    def color():
        return tuple(rng.randint(0, 255) for _ in range(3))
    with watch(rel) as w:
        cases = [((0, 100, 200), (100, 100, 0), part) for part in (0.25, 0, 1, 0.5)] + [((250, 10, 90), (50, 210, 90), 0.1)]
        for first, second, part in cases + [(color(), color(), round(rng.random(), 2)) for _ in range(60)]:
            tip = "At part 0 it's the first color, and at 1 the second one" if part in (0, 1) else ""
            exact = [abs((a + (b - a) * part) % 1 - 0.5) > 1e-6 for a, b in zip(first, second)]
            near(w, ref.mix(first, second, part), call(w, mine, "mix", first, second, part), int, 0 if all(exact) else 1, tip)
        for size, squares in (((2, 2), (6, 6)), ((3, 2), (4, 7)), ((5, 1), (3, 4)), ((1, 5), (4, 3)), ((7, 4), (10, 9)), ((8, 8), (3, 5)), ((4, 3), (4, 3))):
            letters = [[(x * 10, y * 10, 7) for x in range(size[0])] for y in range(size[1])]
            width, height = squares
            for y in range(height):
                for x in range(width):
                    if (2 * x + 1) * size[0] % (2 * width) == 0 or (2 * y + 1) * size[1] % (2 * height) == 0:
                        continue        # the middle is exactly between two pixels: rounding decides
                    label = f"behind(picture, {x}, {y}, {width}, {height}), with a picture that is {size[0]} wide and {size[1]} high,"
                    got = call(w, mine, "behind", letters, x, y, width, height, label=label)
                    right = ref.behind(letters, x, y, width, height)
                    if got != right and isinstance(got, tuple) and got in [c for row in letters for c in row]:
                        raise AssertionError(f"{label} should give the pixel in column {right[0] // 10} of row {right[1] // 10}, "
                                             f"but it gave the one in column {got[0] // 10} of row {got[1] // 10}")
                    same(w, right, got)


# ---------------- version B: Trails ----------------
def walks():
    """(trails, width, height) as they can come up in a game: small ones by hand first, then by chance."""
    yield {"you": [(0, 0), (1, 0)], "computer": [(2, 2), (1, 2)]}, 3, 3
    yield {"you": [(1, 0), (1, 1), (1, 2)], "computer": [(3, 0)]}, 5, 3
    yield {"you": [(0, 1), (1, 1), (1, 0)], "computer": [(3, 2), (2, 2)]}, 4, 3
    yield {"you": [(2, 1)], "computer": [(0, 0)]}, 5, 3
    yield {"you": [(0, 0)], "computer": [(1, 0)]}, 2, 1
    yield {"you": [(2, 0), (2, 1), (1, 1), (0, 1), (0, 0)], "computer": [(4, 1), (4, 0)]}, 5, 4        # shut in, with one free place
    yield {"you": [(1, 0), (0, 0)], "computer": [(1, 1), (0, 1)]}, 4, 2                                 # no way out for you
    rng = random.Random(17)
    for _ in range(60):
        width, height = rng.randint(3, 9), rng.randint(3, 7)
        trails = {"you": [(0, rng.randrange(height))], "computer": [(width - 1, rng.randrange(height))]}
        for _ in range(rng.randint(1, 12)):
            for trail in trails.values():
                used = trails["you"] + trails["computer"]
                x, y = trail[-1]
                ways = [(x + dx, y + dy) for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))
                        if 0 <= x + dx < width and 0 <= y + dy < height and (x + dx, y + dy) not in used]
                if ways:
                    trail.append(rng.choice(ways))
        yield trails, width, height


def rules_b(rel):
    mine, ref = load_both(rel)
    with watch(rel) as w:
        for trails, width, height in walks():
            for y in range(-1, height + 1):
                for x in range(-1, width + 1):
                    same(w, ref.is_free((x, y), trails, width, height), call(w, mine, "is_free", (x, y), trails, width, height))
        for trails, width, height in walks():
            for x in range(-1, width + 1):
                for y in range(-1, height + 1):
                    same(w, ref.room((x, y), trails, width, height), call(w, mine, "room", (x, y), trails, width, height))
        for trails, width, height in walks():
            for name in trails:
                same(w, ref.best_direction(name, trails, width, height), call(w, mine, "best_direction", name, trails, width, height))
        for trails, width, height in walks():
            for you in ref.DIRECTIONS:
                for computer in ref.DIRECTIONS:
                    directions = {"you": you, "computer": computer}
                    got, right = call(w, mine, "drive", trails, directions), ref.drive(trails, directions)
                    same(w, right, got)
                    assert all(got[n] is not trails[n] for n in trails), f"{w.doing}: the new dictionary has one of the old lists in it. Make two new lists"
        for trails, width, height in walks():
            for you in ref.DIRECTIONS:
                for computer in ref.DIRECTIONS:
                    after = ref.drive(trails, {"you": you, "computer": computer})
                    got, right = call(w, mine, "result", after, width, height), ref.result(after, width, height)
                    assert got is not None or right is None, f"{w.doing} should give {right!r}, but it gave None, as if the game went on"
                    same(w, right, got)


def paint_b(rel):
    mine, ref = load_both(rel)
    rng = random.Random(17)
    with watch(rel) as w:
        cases = [((2, 8), (6, 6), part) for part in (0.25, 0, 1, 0.5)] + [((5, 3), (4, 3), 0.1)]
        for start, end, part in cases + [((rng.randint(0, 20), rng.randint(0, 20)), (rng.randint(0, 20), rng.randint(0, 20)), round(rng.random(), 2)) for _ in range(60)]:
            tip = "At part 0 it's the start, and at 1 the end" if part in (0, 1) else ""
            near(w, ref.between(start, end, part), call(w, mine, "between", start, end, part), (int, float), 1e-6, tip)
        cases = [((1, 1), (1, 0), {(4, 1), (1, 1)}, 6, 3), ((1, 1), (1, 0), {(1, 1)}, 4, 3), ((1, 1), (0, 1), {(1, 2), (1, 1)}, 4, 4), ((0, 2), (-1, 0), {(0, 2)}, 4, 4),
                 ((3, 3), (0, -1), {(3, 3), (3, 0)}, 5, 4), ((3, 3), (0, -1), {(3, 3)}, 5, 4)]
        for _ in range(80):
            width, height = rng.randint(2, 9), rng.randint(2, 7)
            place = rng.randrange(width), rng.randrange(height)
            blocked = {place} | {(rng.randrange(width), rng.randrange(height)) for _ in range(rng.randint(0, 6))}
            cases.append((place, rng.choice([(1, 0), (-1, 0), (0, 1), (0, -1)]), blocked, width, height))
        for case in cases:
            same(w, ref.headlight(*case), call(w, mine, "headlight", *case))


# ---------------- the three parts ----------------
RULES = {"group": "L4", "can_pop": "L1, L4", "fall": "L5", "pop": "L3, L5", "is_over": "L1",
         "is_free": "L3, L4", "room": "L4", "best_direction": "L3, L4", "drive": "L3, L7", "result": "L1, L3"}
PAINT = {"mix": "L9, L11", "behind": "L9", "between": "L6, L11", "headlight": "L13"}


@pytest.mark.item(C, "L17", "assessment: the rules of a game", files=[A_RULES], retake=[B_RULES])
def test_L17_rules(note):
    graded(note, RULES, rules_a, A_RULES, rules_b, B_RULES)


@pytest.mark.item(C, "L17", "assessment: the drawing", files=[A_PAINT], retake=[B_PAINT])
def test_L17_paint(note):
    graded(note, PAINT, paint_a, A_PAINT, paint_b, B_PAINT)


@pytest.mark.item(C, "L17", "assessment: the questions", files=[A_QUIZ], retake=[B_QUIZ])
def test_L17_questions(note):
    either(note, check_assessment, A_QUIZ, B_QUIZ)
