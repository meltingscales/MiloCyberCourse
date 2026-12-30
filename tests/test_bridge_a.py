"""trackL's L18 (jump), L21 (hills) and L22 (digger): each game is played from start to end with the reference rules, it starts with empty files, and the pages are right."""
import random
import re
import sys
import types
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from helpers import SOLUTIONS
from more_examples import without_more_examples
from test_arcade import Widget, arcade, run_python

ROOT = Path(__file__).resolve().parents[1]
TRACK = ROOT / "courses/trackL-gamesAndGraphics"
LESSONS = {"L18": "L18_jump", "L21": "L21_hills", "L22": "L22_digger"}
RULES = {"L18": "jump", "L21": "hills", "L22": "digger"}
needs_solutions = pytest.mark.skipif(SOLUTIONS is None, reason="needs the solutions repo")


def solved(lesson):
    return arcade.load_game(TRACK / LESSONS[lesson], SOLUTIONS / "courses/trackL-gamesAndGraphics" / LESSONS[lesson])


def with_only(lesson, tmp_path, written=()):
    """The game, with every function empty except the ones in `written` and the given ones. (A learner's own file may be filled in, so this starts from the reference.)"""
    folder = tmp_path / "trackL-empty"
    folder.mkdir()
    text = (SOLUTIONS / "courses/trackL-gamesAndGraphics" / LESSONS[lesson] / f"{RULES[lesson]}.py").read_text(encoding="utf-8")
    head, *functions = re.split(r"^(?=def )", text, flags=re.M)
    for function in functions:
        first = function.splitlines()[0]
        head += function if first.split("(")[0][4:] in written or '"""GIVEN' in function else f'{first}\n    raise NotImplementedError("not yet")\n\n\n'
    (folder / f"{RULES[lesson]}.py").write_text(head, encoding="utf-8")
    return arcade.load_game(TRACK / LESSONS[lesson], folder)


def machine(module, *values):
    m = arcade.Machine(module.Play(*values))
    m.picture()
    return m


# ---------------------------------------------------------------- all three games
@needs_solutions
@pytest.mark.parametrize("lesson", LESSONS)
def test_with_nothing_written_the_game_says_what_is_missing(lesson, tmp_path):
    m = machine(with_only(lesson, tmp_path))
    assert len(m.last_scene.shapes) > 0
    said = {m.problem}
    for action, value in ((m.key, "space"), (m.key, "right"), (m.key, "f"), (m.key, "e"), (m.key, "c"), (m.tick, 0.02), (lambda _: m.click(170, 170), None)):
        action(value)
        m.picture()
        said.add(m.problem)
    said.discard("")
    assert said and all(re.fullmatch(r"Not written yet: \w+\(\) in \w+\.py, line \d+", line) for line in said)


@needs_solutions
@pytest.mark.parametrize("lesson", LESSONS)
def test_playing_wildly_never_gives_an_error(lesson):
    m, rng = machine(solved(lesson)), random.Random(3)
    keys = ["left", "right", "up", "down", "space", "a", "d", "w", "f", "e", "c", "b", "r", "n"]
    for _ in range(300):
        m.key(rng.choice(keys))
        m.key_up(rng.choice(keys))
        m.click(rng.randrange(m.game.width), rng.randrange(m.game.height), rng.choice(("left", "right")))
        m.tick(rng.choice((0.016, 0.1)))
        m.picture()
        m.status()
        assert m.problem == ""


@needs_solutions
@pytest.mark.parametrize("lesson", LESSONS)
def test_the_window_shows_the_game(lesson, monkeypatch):
    fake = types.ModuleType("tkinter")
    fake.Tk = fake.Canvas = fake.Label = Widget
    fake.TclError = type("TclError", (Exception,), {})
    monkeypatch.setitem(sys.modules, "tkinter", fake)
    monkeypatch.setattr(Widget, "made", [])
    arcade.run(solved(lesson).Play())
    assert [w.options.get("text", "") for w in Widget.made if w.options.get("fg") == "#b3400e"] == [""]


# ---------------------------------------------------------------- L18
# How to finish each level: R and L run, - waits, J jumps first. The number says how many times 4 pictures. Found by a search with the reference rules.
PLANS = {1: "R6 RJ1 L7 R18 LJ1 R2 L5 -1 RJ1 R6 RJ1 R8 RJ1 R19 RJ1 L14 R11 RJ1 R7 L1 RJ1 R5 -1 LJ1 L7 R3 RJ1 R13 RJ1 R9 RJ1 R9",
         2: "R7 RJ1 R12 LJ1 L6 LJ1 L6 R23 RJ1 R2 RJ1 R9 RJ1 R12 L1 LJ1 L4 RJ1 R4 L1 -1 LJ1 L9 LJ1 L10 LJ1 L12 LJ1 L10 LJ1"}


@needs_solutions
@pytest.mark.parametrize("level", PLANS)
def test_every_level_of_jump_can_be_finished(level):
    m = machine(solved("L18"), level)
    assert len(solved("L18").LEVELS) == len(PLANS) and len(m.game.coins) == 6
    for way, jump, many in re.findall(r"([RL-])(J?)(\d+)", PLANS[level]):
        m.game.held = {"R": {"right"}, "L": {"left"}, "-": set()}[way]
        if jump:
            m.key("space")
        for _ in range(4 * int(many)):
            m.tick(0.02)
    assert m.problem == "" and m.game.coins == set() and m.game.won
    assert any("made it" in str(shape) for shape in m.picture().shapes)


@needs_solutions
def test_bad_steps_fall_through_the_floor_and_good_ones_never_do():
    module = solved("L18")

    def lowest(bad):
        game = module.Play(1)
        game.x, game.y = 13.1, 0.5          # above the island in row 7. Below it is the bottom, in row 11
        game.bad = bad
        way = [game.y]
        for _ in range(100):
            game.tick(0.02)
            way.append(game.y)
        return max(way)
    assert 6 < lowest(False) < 6.1 and lowest(True) > 7


@needs_solutions
def test_the_table_of_L18_is_true(tmp_path):
    m = machine(with_only("L18", tmp_path, ("fall", "cells", "has_room", "step")))
    m.key("right")
    for _ in range(20):
        m.tick(0.02)
    assert m.problem == "" and m.game.x > 2         # runs without on_ground
    m.key("space")
    assert "on_ground" in m.problem


# ---------------------------------------------------------------- L21
@needs_solutions
def test_the_hills_depend_on_the_seed_and_can_be_changed(tmp_path):
    module = solved("L21")
    m = machine(module)
    first = dict(m.game.world)
    m.key("right")
    m.picture()
    second = dict(m.game.world)
    m.key("left")
    m.picture()
    assert first != second and m.game.world == first
    high = max(y for x, y in first if x == 10)
    x, y = 10 * module.SIZE + 3, (module.ROWS - 1 - high) * module.SIZE + 3
    m.click(x, y)
    assert (10, high) not in m.game.world and "was grass" in m.status() + "was snow" * (first[10, high] == "snow")
    m.click(x, y)
    assert "was air" in m.status() and len(m.game.world) == len(first) - 1
    m.click(x, y, "right")
    assert m.game.world[10, high] == "brick" and m.problem == ""
    for key in ("up",) * 9 + ("down",) * 9:
        m.key(key)
        m.picture()
        assert m.problem == ""


@needs_solutions
def test_no_hill_is_higher_than_the_picture():
    module = solved("L21")
    for seed in range(300):
        m = machine(module, seed)
        assert max(y for _, y in m.game.world) < module.ROWS


@needs_solutions
def test_the_table_of_L21_is_true(tmp_path):
    m = machine(with_only("L21", tmp_path, ("posts", "mix", "hill", "layers")))
    assert m.game.world and "map_height" in m.problem and len(m.last_scene.shapes) > 50


# ---------------------------------------------------------------- L22
def win(module, m):
    """Dig a shaft to each gem, build a tower back up, and then a higher one to the gem in the sky. Only with the keys and the mouse."""
    game, size, rows = m.game, module.SIZE, module.digger.ROWS

    def click(x, y, button="left"):
        m.click(int((x + 0.5) * size), int((rows - y - 0.5) * size), button)

    def wait(many=30):
        for _ in range(many):
            m.tick(0.02)

    def go(column):
        for _ in range(2000):
            off = column + 0.15 - game.x
            if abs(off) < 0.06:
                break
            key, old = "d" if off > 0 else "a", game.x
            m.key(key)
            m.tick(min(0.02, abs(off) / 5))
            m.key_up(key)
            if game.x == old:
                m.key("space")
        wait()

    def up(column):
        floor = round(game.y)
        m.key("space")
        while game.y < floor + 1.02:
            m.tick(0.02)
        click(column, floor, "right")
        wait()
        assert round(game.y) == floor + 1, game.said

    wait(60)
    *deep, sky = sorted((p for p, name in game.world.items() if name == "gem"), key=lambda p: (p[1] == 17, p))
    for column, row in deep:
        go(column)
        top = round(game.y)
        while game.world.get((column, row)) == "gem":
            click(column, round(game.y) - 1)
            wait(25)
        for side in (-1, 1):
            click(column + side, round(game.y))
        while round(game.y) < top:
            up(column)
    go(sky[0])
    for _ in range(12):
        click(*sky)
        if sky not in game.world:
            break
        up(sky[0])


@needs_solutions
@pytest.mark.parametrize("seed", range(1, 9))
def test_all_gems_of_digger_can_be_reached(seed):
    module = solved("L22")
    m = machine(module, seed)
    win(module, m)
    assert m.problem == "" and m.game.gems == 5
    assert any("all five gems" in str(shape) for shape in m.picture().shapes)


@needs_solutions
def test_you_cannot_dig_the_base_or_build_into_yourself():
    module = solved("L22")
    m = machine(module)
    game = m.game
    game.world = {(x, 0): "base" for x in range(32)}
    game.x, game.y = 5.1, 1.02
    m.click(int(5.45 * module.SIZE), int((20 - 0.5) * module.SIZE))
    assert (5, 0) in game.world and "Nobody" in game.said
    m.click(int(5.45 * module.SIZE), int((20 - 0.5) * module.SIZE), "right")
    assert len(game.world) == 32 and "can't build" in game.said
    m.click(int(7.5 * module.SIZE), int((20 - 0.9) * module.SIZE), "right")
    assert game.world.get((7, 1)) == "brick"


@needs_solutions
def test_the_table_of_L22_is_true(tmp_path):
    for number, (written, missing) in enumerate(((("aim",), "look"), (("aim", "look"), "in_front"), (("aim", "look", "in_front"), "may_build"))):
        (tmp_path / str(number)).mkdir()
        m = machine(with_only("L22", tmp_path / str(number), written))
        for _ in range(80):
            m.tick(0.025)
        m.game.angle = -80
        before = len(m.game.world)
        m.key("f")
        m.picture()
        assert missing in m.problem and len(m.game.world) == before - (len(written) > 1)


# ---------------------------------------------------------------- the pages
def page(lesson):
    return (TRACK / LESSONS[lesson] / "README.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("lesson", LESSONS)
def test_the_page_shows_what_the_demo_prints(lesson):
    proc = run_python("demo.py", cwd=TRACK / LESSONS[lesson])
    assert proc.returncode == 0, proc.stderr
    shown = without_more_examples(page(lesson)).split("\n## Demo\n")[1].split("```text\n")[1].split("```")[0]
    assert [line.rstrip() for line in shown.splitlines()] == [line.rstrip() for line in proc.stdout.splitlines()]


@pytest.mark.parametrize("lesson", LESSONS)
def test_the_code_in_the_idea_prints_what_the_page_shows(lesson, tmp_path):
    idea = page(lesson).split("\n## The idea\n")[1].split("\n## Demo\n")[0]
    blocks = re.findall(r"```python\n(.*?)```\n\n```text\n(.*?)```", idea, re.S)
    assert blocks and len(blocks) == idea.count("```python")
    for number, (code, output) in enumerate(blocks):
        (tmp_path / f"idea{number}.py").write_text(code, encoding="utf-8")
        proc = run_python(f"idea{number}.py", cwd=tmp_path)
        assert proc.returncode == 0, proc.stderr
        assert proc.stdout.splitlines() == output.splitlines()


@pytest.mark.parametrize("lesson", LESSONS)
def test_every_picture_is_on_the_page_and_explained(lesson):
    text, pictures = page(lesson), sorted(p.name for p in (TRACK / LESSONS[lesson]).glob("*.svg"))
    assert "finished.svg" in pictures and len(pictures) >= 2
    for name in pictures:
        assert re.search(rf"!\[[^\]]{{20,}}\]\({name}\)\n\nIn words: ", text), name
        ET.parse(TRACK / LESSONS[lesson] / name)


@needs_solutions
@pytest.mark.parametrize("lesson", LESSONS)
def test_the_page_does_not_give_the_solution_away(lesson):
    """No line with a calculation from the reference stands on the page or in the demo as it is."""
    text = page(lesson) + (TRACK / LESSONS[lesson] / "demo.py").read_text(encoding="utf-8")
    solution = (SOLUTIONS / "courses/trackL-gamesAndGraphics" / LESSONS[lesson] / f"{RULES[lesson]}.py").read_text(encoding="utf-8").split("# ---------------- given")[0]
    lines = {line.strip() for line in solution.splitlines() if re.match(r"\s+(return|if|for) .{25,}", line)}
    skeleton = (TRACK / LESSONS[lesson] / f"{RULES[lesson]}.py").read_text(encoding="utf-8")
    assert [line for line in lines if line in text and line not in skeleton] == []
