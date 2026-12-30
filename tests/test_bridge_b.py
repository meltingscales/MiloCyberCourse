"""trackL's L19 (backpack) and L20 (a saved game): the games with the reference rules and with nothing written, and what the pages promise. No window is opened."""
import random
import re
import shutil
import sys
import types
import xml.etree.ElementTree as ET

import pytest

from helpers import SOLUTIONS
from more_examples import without_more_examples
from test_arcade import TRACK, Widget, arcade, run_python

LESSONS = {"L19": "L19_backpack", "L20": "L20_save_file"}
RULES = {"L19": "backpack", "L20": "savefile"}
needs_solutions = pytest.mark.skipif(SOLUTIONS is None, reason="needs the solutions repo")


def machine(lesson, folder, rules):
    """The game. L20 reads and writes its files in `folder`, and never in the course."""
    module = arcade.load_game(TRACK / LESSONS[lesson], rules)
    if lesson == "L20":
        shutil.copy(TRACK / LESSONS[lesson] / "neighbor.txt", folder)
        game = module.Play(folder)
    else:
        game = module.Play()
    return module, arcade.Machine(game)


def solved(lesson, tmp_path):
    return machine(lesson, tmp_path, SOLUTIONS / "courses/trackL-gamesAndGraphics" / LESSONS[lesson])


def with_nothing_written(lesson, tmp_path):
    """In a learner's fork the file is filled in, so this empties every function that isn't given."""
    folder = tmp_path / "trackL-empty"
    folder.mkdir()
    text = (TRACK / LESSONS[lesson] / f"{RULES[lesson]}.py").read_text(encoding="utf-8")
    yours, line, given = text.partition("# ---------------- given")
    out, skip = [], False
    for row in yours.splitlines():
        if row and not row.startswith((" ", ")")):
            skip = False
        if row.startswith("def "):
            out += [row, '    raise NotImplementedError("not yet")', ""]
            skip = True
        elif not skip:
            out.append(row)
    (folder / f"{RULES[lesson]}.py").write_text("\n".join(out) + "\n\n" + line + given, encoding="utf-8")
    return machine(lesson, tmp_path, folder)


def press(m, *keys):
    for key in keys:
        m.key(key)
        m.picture()
        m.status()
        assert m.problem == "", key


# ---------------------------------------------------------------- with nothing written
def test_the_empty_market_names_the_missing_function(tmp_path):
    _, m = with_nothing_written("L19", tmp_path)
    assert m.picture().shapes and m.status() and m.problem == ""       # it runs from the first minute
    for key, name in (("space", "put_in"), ("1", "trade")):
        m.key(key)
        assert re.fullmatch(rf"Not written yet: {name}\(\) in backpack\.py, line \d+", m.problem)


def test_the_empty_garden_can_be_played_but_not_saved(tmp_path):
    _, m = with_nothing_written("L20", tmp_path)
    press(m, "1", "enter", "space", "l")
    assert m.game.garden["coins"] == 6 and "no my_garden.txt yet" in m.game.message
    m.key("k")
    assert re.fullmatch(r"Not written yet: save_text\(\) in savefile\.py, line \d+", m.problem)
    assert not (tmp_path / "my_garden.txt").exists()
    m.key("b")
    assert re.fullmatch(r"Not written yet: read_line\(\) in savefile\.py, line \d+", m.problem)


@needs_solutions
@pytest.mark.parametrize("lesson", LESSONS)
def test_playing_wildly_never_gives_an_error(lesson, tmp_path):
    _, m = solved(lesson, tmp_path)
    rng = random.Random(19)
    keys = ["left", "right", "up", "down", "space", "space", "enter", "1", "2", "3", "4", "5", "k", "l", "b", "x"]
    for _ in range(500):
        press(m, rng.choice(keys))
        m.click(rng.randrange(m.game.width), rng.randrange(m.game.height), "left")
        assert m.problem == ""


@needs_solutions
@pytest.mark.parametrize("lesson", LESSONS)
def test_the_window_shows_the_game(lesson, tmp_path, monkeypatch):
    fake = types.ModuleType("tkinter")
    fake.Tk = fake.Canvas = fake.Label = Widget
    fake.TclError = type("TclError", (Exception,), {})
    monkeypatch.setitem(sys.modules, "tkinter", fake)
    monkeypatch.setattr(Widget, "made", [])
    _, m = solved(lesson, tmp_path)
    arcade.run(m.game)
    assert [w.options.get("text", "") for w in Widget.made if w.options.get("fg") == "#b3400e"] == [""]


# ---------------------------------------------------------------- L19: the market
def fewest_moves(module):
    """Tries every way, move by move, and gives back the keys of a shortest one."""
    rules, start = module.backpack, [None] * module.SLOTS
    seen, level = {repr(start)}, [(start, "")]
    while level:
        after = []
        for pack, keys in level:
            shell = rules.real_copy(pack)
            choices = [(" ", shell if rules.put_in(shell, "shell") else None)]
            choices += [(str(number), rules.trade(pack, offer)) for number, offer in enumerate(module.OFFERS, start=1)]
            for key, new in choices:
                if new is None or repr(new) in seen:
                    continue
                if rules.how_many(new, module.is_food) >= module.FOOD_NEEDED and rules.how_many(new, module.is_raft):
                    return keys + key
                seen.add(repr(new))
                after.append((new, keys + key))
        level = after
    return None


@needs_solutions
def test_the_market_can_be_won_in_as_many_moves_as_the_page_says(tmp_path):
    module, m = solved("L19", tmp_path)
    keys = fewest_moves(module)
    press(m, *["space" if key == " " else key for key in keys])
    assert m.game.done and m.game.moves == len(keys)
    assert f"possible in {len(keys)}." in page("L19")
    assert any(shape[0] == "text" and "You sail away" in shape[3] for shape in m.picture().shapes)


@needs_solutions
def test_a_trade_that_fails_costs_nothing(tmp_path):
    _, m = solved("L19", tmp_path)
    press(m, *["space"] * 20)
    before = [list(slot) for slot in m.game.pack]
    press(m, "space")
    assert "No room" in m.game.message
    press(m, "1")
    assert m.game.pack == before and "there's no room for 1 bread" in m.game.message
    press(m, "4")
    assert m.game.pack == before and "you have 0 rope, and it costs 4" in m.game.message
    m.click(30, 300, "left")        # throw one away
    assert m.game.pack[0] == ["shell", 4] and m.game.moves == 21


# ---------------------------------------------------------------- L20: the garden
def go_to(m, place):
    while m.game.place[0] != place[0]:
        press(m, "right")
    while m.game.place[1] != place[1]:
        press(m, "down")


@needs_solutions
def test_the_garden_reaches_its_goal(tmp_path):
    module, m = solved("L20", tmp_path)
    while m.game.garden["coins"] < module.GOAL:
        assert m.game.garden["day"] < 60
        for place in sorted(module.savefile.PLACES):
            go_to(m, place)
            plant, age = m.game.garden["beds"].get(place, ("", 0))
            if plant and age >= module.KINDS[plant][1]:
                press(m, "space")
            press(m, "2")
        press(m, "enter")
    assert any(shape[0] == "text" and shape[3] == "Goal reached!" for shape in m.picture().shapes)


@needs_solutions
def test_save_change_and_load(tmp_path):
    _, m = solved("L20", tmp_path)
    press(m, "1", "right", "1", "k")
    saved = {**m.game.garden, "beds": dict(m.game.garden["beds"])}
    assert (tmp_path / "my_garden.txt").read_bytes() == b"Garden 1\nday 1\ncoins 3\nbed A1 radish 0\nbed B1 radish 0\n"
    press(m, "enter", "space", "right", "1", "l")
    assert m.game.garden == saved and m.game.message == "Loaded my_garden.txt.  new: B1  changed: A1  gone: C1"


@needs_solutions
@pytest.mark.parametrize("text, line", [("", 1), ("Garden 2\n", 1), ("Garden 1\nday 3\n", 2), ("Garden 1\nday 3\ncoins -1\n", 3), ("Garden 1\nday 3\nday 4\n", 3), ("Garden 1\nday 3\ncoins 5\nbed Z9 radish 1\n", 4),
                                        ("Garden 1\nday 3\ncoins 5\nbed A1 radish 1\nbed A1 radish 1\n", 5), ("Garden 1\nday 3\ncoins 5\n\n", 4), ("Garden 1\r\nday 3\r\nco", 3), ("\x00\xff" * 500, 1)])
def test_a_broken_file_gets_a_friendly_line_and_changes_nothing(tmp_path, text, line):
    _, m = solved("L20", tmp_path)
    press(m, "1")
    before = repr(m.game.garden)
    (tmp_path / "my_garden.txt").write_bytes(text.encode("latin-1"))
    press(m, "l")
    assert repr(m.game.garden) == before and m.game.message.startswith(f"my_garden.txt, line {line}: ") and len(m.game.message) <= 110


@needs_solutions
def test_a_file_from_the_windows_notepad_is_fine(tmp_path):
    _, m = solved("L20", tmp_path)
    (tmp_path / "my_garden.txt").write_bytes(b"\xef\xbb\xbfGarden 1\r\nday 9\r\ncoins 9000\r\n")
    press(m, "l")
    assert m.game.garden == {"day": 9, "coins": 9000, "beds": {}}       # and the lie gets through, as the page says


@needs_solutions
def test_the_file_of_the_neighbor_has_three_mistakes(tmp_path):
    _, m = solved("L20", tmp_path)
    file = tmp_path / "neighbor.txt"
    for number, (bad, good) in enumerate((("4o", "40"), ("pumpkni", "pumpkin"), ("C3 radish\n", "C3 radish 1\n"))):
        press(m, "b")
        assert re.match(rf"neighbor\.txt, line {(3, 6, 7)[number]}: ", m.game.message) and m.game.garden["day"] == 1
        text = file.read_text(encoding="utf-8")
        assert text.count(bad) == 1
        file.write_text(text.replace(bad, good), encoding="utf-8")
    press(m, "b")
    assert m.game.message.startswith("Loaded neighbor.txt.") and m.game.garden["day"] == 31


@needs_solutions
def test_what_the_game_makes_can_always_be_saved(tmp_path):
    module, m = solved("L20", tmp_path)
    m.game.garden = {"day": 998, "coins": 9990, "beds": {"A1": ("pumpkin", 99), "B1": ("lettuce", 99)}}
    press(m, "space", "enter", "enter", "k", "n", "l")
    assert m.game.garden == {"day": 999, "coins": 9999, "beds": {"B1": ("lettuce", 99)}}
    assert set(module.KINDS) == module.savefile.PLANTS
    assert {column + row for column in module.COLUMNS for row in module.ROWS} == module.savefile.PLACES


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
    """The blocks run one after the other, because a later one may use a function from an earlier one."""
    idea = page(lesson).split("\n## The idea\n")[1].split("\n## Demo\n")[0]
    code, expected = "", []
    for block, output in re.findall(r"```python\n(.*?)```(?:\n\n```text\n(.*?)```)?", idea, re.S):
        code += block + "\n"
        expected += output.splitlines()
    (tmp_path / "idea.py").write_text(code, encoding="utf-8")
    proc = run_python("idea.py", cwd=tmp_path)
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout.splitlines() == expected


@pytest.mark.parametrize("lesson", LESSONS)
def test_every_picture_is_on_the_page_and_explained(lesson):
    text, pictures = page(lesson), sorted(p.name for p in (TRACK / LESSONS[lesson]).glob("*.svg"))
    assert "finished.svg" in pictures and len(pictures) == 4
    for name in pictures:
        assert re.search(rf"!\[[^\]]{{20,}}\]\({name}\)\n\nIn words: ", text), name
        ET.parse(TRACK / LESSONS[lesson] / name)
