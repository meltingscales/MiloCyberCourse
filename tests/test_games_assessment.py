"""trackL's assessment L17: both games are played with the reference and with empty files, an assessment part passes with version A or B, and the page is right."""
import random
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

import helpers
import test_trackL_assessment as grader     # the one in grader/
from test_arcade import arcade

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "courses/trackL-gamesAndGraphics/L17_assessment"
GAMES = {"a": ("a_bubbles", "bubbles"), "b": ("b_trails", "trails")}
pytestmark = pytest.mark.skipif(helpers.SOLUTIONS is None, reason="needs the solutions repo")


def play(version, rules=None):
    folder = GAMES[version][0]
    return arcade.load_game(FOLDER / folder, rules or helpers.SOLUTIONS / FOLDER.relative_to(ROOT) / folder)


def emptied(version, tmp_path, solved=()):
    """The game's files, with every function empty except the ones in `solved` (a learner's own files may be filled in)."""
    folder = tmp_path / "trackL-empty"
    folder.mkdir()
    for name in (GAMES[version][1], "paint"):
        text = (helpers.SOLUTIONS / FOLDER.relative_to(ROOT) / GAMES[version][0] / f"{name}.py").read_text(encoding="utf-8")
        head, *functions = re.split(r"^(?=def )", text, flags=re.M)
        for function in functions:
            first = function.splitlines()[0]
            head += function if first.split("(")[0][4:] in solved else f'{first}\n    raise NotImplementedError("not yet")\n\n\n'
        (folder / f"{name}.py").write_text(head, encoding="utf-8")
    return play(version, folder)


def machine(game):
    m = arcade.Machine(game)
    m.picture()
    m.status()
    return m


# ---------------------------------------------------------------- Bubbles
def test_bubbles_can_be_played_to_the_end():
    rng = random.Random(4)
    for seed in range(5):
        module = play("a")
        m = machine(module.Play(seed))
        for _ in range(3000):
            before = m.game.left()
            m.click(rng.randrange(m.game.width), rng.randrange(m.game.height))      # the bar at the bottom isn't a bubble, either
            assert m.problem == "" and m.game.left() in range(before - 1) or m.game.left() == before
        assert "nothing can pop any more" in m.status() or "All gone" in m.status()
        assert m.picture().shapes and m.problem == ""
        m.key("r")
        assert m.game.left() == 108 and m.game.clicks == 0


def test_the_picture_behind_the_bubbles_fits():
    module = play("a")
    assert len({len(row) for row in module.PICTURE}) == 1
    wide, high = module.COLUMNS * module.SIZE / module.SMALL, module.ROWS * module.SIZE / module.SMALL
    for squares, pixels in ((wide, len(module.PICTURE[0])), (high, len(module.PICTURE))):
        assert squares == int(squares)
        assert all((2 * n + 1) * pixels % (2 * squares) for n in range(int(squares)))       # no middle lies exactly between two pixels


# ---------------------------------------------------------------- Trails
def steps(m, number):
    for _ in range(number * 3):
        m.tick(0.05)


def test_trails_waits_for_a_key_and_then_drives():
    m = machine(play("b").Play())
    steps(m, 5)
    assert m.game.trails["you"] == [(7, 10)]
    m.key("left")               # nobody can turn around on the spot: it starts, and goes on to the right
    steps(m, 2)
    assert m.game.trails["you"] == [(7, 10), (8, 10), (9, 10)] and len(m.game.trails["computer"]) == 3
    m.key("down")
    steps(m, 1)
    assert m.game.trails["you"][-1] == (9, 11) and m.problem == ""


def test_trails_ends_and_counts():
    m = machine(play("b").Play())
    m.key("up")
    steps(m, 40)                # straight on until the edge
    assert m.game.winner == "computer" and m.game.points == {"you": 0, "computer": 1}
    assert "The computer wins." in m.status() and any("The computer wins." in str(shape) for shape in m.picture().shapes)
    m.key("r")
    assert m.game.winner is None and len(m.game.trails["you"]) == 1 and m.game.points["computer"] == 1
    assert m.problem == ""


def test_you_can_win_trails():
    """The computer isn't perfect: somebody who only looks one step ahead, by chance, beats it now and then. And nobody wins always."""
    module, rng, winners = play("b"), random.Random(6), set()
    rules = module.trails
    for _ in range(30):
        m = machine(module.Play())
        m.key("right")
        while m.game.winner is None:
            trails = m.game.trails
            x, y = trails["you"][-1]
            ways = [d for d, (dx, dy) in rules.DIRECTIONS.items() if rules.is_free((x + dx, y + dy), trails, module.COLUMNS, module.ROWS)]
            sizes = {d: rules.room((x + rules.DIRECTIONS[d][0], y + rules.DIRECTIONS[d][1]), trails, module.COLUMNS, module.ROWS) for d in ways}
            best = [d for d in ways if sizes[d] == max(sizes.values())]
            if best and (m.game.wanted not in best or rng.random() < 0.15):
                m.key(rng.choice(best))
            steps(m, 1)
        assert m.problem == ""
        winners.add(m.game.winner)
    assert {"you", "computer"} <= winners


# ---------------------------------------------------------------- not finished yet
@pytest.mark.parametrize("version", GAMES)
def test_an_empty_game_opens_and_names_a_function(version, tmp_path):
    m = machine(emptied(version, tmp_path).Play())
    assert m.last_scene.shapes and "Not written yet: " in m.problem and "in paint.py" in m.problem
    if version == "a":
        m.click(30, 30)
    else:
        m.key("up")
        steps(m, 1)
        assert len(m.game.trails["you"]) == 1
    m.picture()
    m.status()
    assert m.problem.startswith("Not written yet: pop() in bubbles.py" if version == "a" else "Not written yet: best_direction() in trails.py")


@pytest.mark.parametrize("version, solved", [("a", ["group", "can_pop", "fall", "pop", "is_over"]), ("b", ["is_free", "room", "best_direction", "drive", "result"])])
def test_the_game_works_without_the_drawing(version, solved, tmp_path):
    m = machine(emptied(version, tmp_path, solved).Play())
    if version == "a":
        for x in range(12):
            m.click(x * 48 + 5, 400)
        m.picture()
        assert m.game.clicks > 0
    else:
        m.key("up")
        steps(m, 5)
        m.picture()
        assert len(m.game.trails["you"]) == 6
    assert "in paint.py" in m.problem


def test_a_loop_without_an_end_stops_trails(monkeypatch, tmp_path):
    monkeypatch.setattr(arcade, "TOO_LONG", 0.3)
    module = play("b")

    def forever(*values):
        while True:
            pass
    monkeypatch.setattr(module.trails, "best_direction", forever)
    m = machine(module.Play())
    m.key("up")
    steps(m, 1)
    assert "never ended" in m.status()
    before = len(m.problems)
    steps(m, 3)                 # and it isn't called again
    assert len(m.problems) <= before


# ---------------------------------------------------------------- the grader and the page
def test_a_part_passes_with_version_b(monkeypatch, tmp_path):
    monkeypatch.setattr(helpers, "ROOT", tmp_path)
    monkeypatch.setattr(helpers, "STRICT", False)
    for rel in (grader.A_RULES, grader.B_RULES):
        (tmp_path / rel).parent.mkdir(parents=True)
    notes, broken = [], (helpers.SOLUTIONS / grader.A_RULES).read_text(encoding="utf-8").replace(">= 2", ">= 3")
    (tmp_path / grader.A_RULES).write_text(broken, encoding="utf-8")
    with pytest.raises(pytest.fail.Exception, match=r"Worth rereading: L1, L4\. can_pop\("):
        grader.test_L17_rules(notes.append)
    (tmp_path / grader.B_RULES).write_bytes((helpers.SOLUTIONS / grader.B_RULES).read_bytes())
    grader.test_L17_rules(notes.append)
    assert notes == ["version B is right"]


def test_both_versions_ask_about_the_same_lessons():
    asked = {}
    for version in "ab":
        text = (helpers.SOLUTIONS / f"{grader.L17}/quiz_{version}.txt").read_text(encoding="utf-8")
        asked[version] = re.findall(r"^#hint q\d+: (L\d+): ", text, re.M)
    assert asked["a"] == asked["b"] and len(asked["a"]) == 18 and set(asked["a"]) == {f"L{n}" for n in range(1, 16)} - {"L2"}


def test_the_pictures_are_on_the_page():
    text = (FOLDER / "README.md").read_text(encoding="utf-8")
    for version in "ab":
        name = f"finished_{version}.svg"
        assert re.search(rf"!\[[^\]]{{20,}}\]\({name}\)\n\nIn words: ", text), name
        ET.parse(FOLDER / name)
