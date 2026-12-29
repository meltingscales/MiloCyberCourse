"""trackL, L16 "MiloCraft": the given part of the game. It must start with any number of finished milestones, survive the learner's mistakes, and do what the page promises.

No window is opened, and tkinter isn't needed: the tests call the functions that the window would call.
"""
import importlib.util
import math
import random
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "grader"))
import helpers  # noqa: E402

REL = "courses/trackL-gamesAndGraphics/L16_milocraft"
LESSON = ROOT / REL
SOLVED = helpers.SOLUTIONS / REL if helpers.SOLUTIONS and (helpers.SOLUTIONS / REL / "play.py").is_file() else None
FILES = ["m1_world", "m2_look", "m3_move", "m4_dig", "m5_bag", "m6_craft", "m7_save", "m8_extras"]
GIVEN = ["play.py", "standins.py", "block_kinds.py", "demo.py"]
KEYS = ["f", "e", "1", "9", "0", "tab", "c", "1", "c", "m", "f", "e", "m", "k", "l", "x", "space"]
if SOLVED is None:
    pytest.skip("needs the solutions repo", allow_module_level=True)


def folder(tmp_path, finished=(), change=None):
    """A copy of the lesson: the files in `finished` are solved, the others are fresh skeletons."""
    track = tmp_path / "track"
    shutil.copytree(LESSON, track / "L16_milocraft", ignore=shutil.ignore_patterns("*.png", "my_world.txt", "__pycache__"))
    shutil.copy(LESSON.parent / "canvas.py", track)
    for file in FILES:
        text = (SOLVED / f"{file}.py").read_text(encoding="utf-8")
        if file not in finished:
            text = re.sub(r"^def .*?(?=^def |^# -----|\Z)", empty, text, flags=re.M | re.S)
        (track / "L16_milocraft" / f"{file}.py").write_text(text, encoding="utf-8")
    if change:
        file, right, wrong = change
        path = track / "L16_milocraft" / f"{file}.py"
        text = path.read_text(encoding="utf-8")
        assert right in text
        path.write_text(text.replace(right, wrong), encoding="utf-8")
    return track / "L16_milocraft"


def empty(match):
    """A function without its body, as in the learner's skeleton."""
    text = match.group()
    if '"""GIVEN' in text:
        return text
    end = text.index('"""', text.index('"""') + 3) + 3
    return text[:end] + '\n    raise NotImplementedError("FILLMEIN")\n\n\n'


def game(path, monkeypatch, *words):
    monkeypatch.setattr(sys, "argv", ["play.py", *words])
    monkeypatch.setattr(sys, "path", sys.path[:])
    for name in ("canvas", "block_kinds", "standins"):
        sys.modules.pop(name, None)
    spec = importlib.util.spec_from_file_location("milocraft_play", path / "play.py")
    play = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(play)
    return play, play.make()


def fine(frame, width=192, height=120):
    assert len(frame) == height and all(len(row) == width for row in frame)
    assert all(isinstance(part, int) and 0 <= part <= 255 for row in frame for color in row for part in color)


def play_a_bit(play, state, rng):
    for key in KEYS:
        play.press(state, key)
        held = set(rng.sample(["w", "a", "s", "d", "space", "left", "right", "up", "down"], 3))
        for _ in range(3):
            play.update(state, held, rng.choice((0.01, 0.033, 0.2)))
        fine(play.draw(state))
    play.mouse(state, 50, 50, True)
    play.mouse(state, 60, 40, False)
    fine(play.draw(state))


STAGES = [FILES[:n] for n in range(9)] + [[file] for file in FILES[1:]] + [[f for f in FILES if f != file] for file in FILES]


@pytest.mark.parametrize("finished", STAGES, ids=lambda files: "+".join(f[1] for f in files) or "nothing")
def test_the_game_runs_at_every_stage(tmp_path, monkeypatch, capsys, finished):
    play, state = game(folder(tmp_path, finished), monkeypatch)
    report = capsys.readouterr().out
    assert report.count(" runs") == len(finished), report
    assert report.count("not written yet") == len(set(FILES[:7]) - set(finished))
    play_a_bit(play, state, random.Random(1))


def test_every_single_function_may_be_missing(tmp_path, monkeypatch):
    path = folder(tmp_path, FILES)
    for file in FILES:
        text = (path / f"{file}.py").read_text(encoding="utf-8")
        for part in re.findall(r"^def .*?(?=^def |^# -----|\Z)", text, flags=re.M | re.S):
            if '"""GIVEN' in part:
                continue
            (path / f"{file}.py").write_text(text.replace(part, empty(re.match(".*", part, re.S))), encoding="utf-8")
            play, state = game(path, monkeypatch)
            assert play.problems[file], part[:40]
            for key in ("f", "e", "c", "c", "k", "l"):
                play.press(state, key)
                play.update(state, {"w", "space"}, 0.03)
            fine(play.draw(state))
        (path / f"{file}.py").write_text(text, encoding="utf-8")


def test_the_skeletons_are_the_solutions_without_bodies():
    """Same specs, same given parts: a repaired text must reach both repos."""
    for file in FILES:
        solved, skeleton = ((place / f"{file}.py").read_text(encoding="utf-8") for place in (SOLVED, LESSON))
        if "FILLMEIN" in skeleton:
            assert re.sub(r"\n+", "\n", re.sub(r"^def .*?(?=^def |^# -----|\Z)", empty, solved, flags=re.M | re.S)) == re.sub(r"\n+", "\n", skeleton), file
    for name in GIVEN:
        assert (SOLVED / name).read_text(encoding="utf-8") == (LESSON / name).read_text(encoding="utf-8"), name


@pytest.mark.parametrize("change, message", [
    (("m2_look", "    dx, dy, dz = way\n", "    dx, dy, dz = way\n    while dx < 9:\n        pass\n"), "doesn't end"),
    (("m2_look", "    if side == \"x\":\n        return z % 1, 1 - y % 1", "    if side == \"x\":\n        return z[3], 1"), None),
    (("m3_move", "    x, y, z = you\n    dx, dy, dz = way", "    x, y, z = you\n    dx, dy, dz = way, 1"), "m3_move.py, line"),
    (("m1_world", "    return rows", "    rows"), "no return"),
    (("m5_bag", "def take(bag: Bag, number: int) -> str | None:", "def take(bag: Bag, number: int) -> str | None"), "Python can't read this line"),
    (("m4_dig", "def dig(world: World,", "def digg(world: World,"), "no function with this name"),
    (("m7_save", "def changes(start: World,", "import nothing_like_this\ndef changes(start: World,"), "nothing_like_this"),
])
def test_a_mistake_never_stops_the_game(tmp_path, monkeypatch, capsys, change, message):
    play, state = game(folder(tmp_path, FILES, change), monkeypatch)
    play_a_bit(play, state, random.Random(2))
    out = capsys.readouterr().out
    assert play.problems[change[0]], "nobody noticed the mistake"
    assert message is None or message in out, out


def test_files_and_words(tmp_path):
    """As the learner starts it: without a window, in the lesson's folder."""
    path = folder(tmp_path)
    done = subprocess.run([sys.executable, "play.py", "--picture"], cwd=path, capture_output=True, encoding="utf-8", timeout=60)
    assert done.returncode == 0, done.stderr
    assert "not written yet (m1_world.py)" in done.stdout and (path / "picture.png").is_file()
    assert done.stdout.isascii()


# ---------------- the finished game ----------------
@pytest.fixture
def finished(tmp_path, monkeypatch):
    return game(folder(tmp_path, FILES[:7]), monkeypatch)


def flat(play, state):
    """An empty place with a floor of stone at height 5."""
    state["world"].clear()
    state["world"].update({(x, 4, z): "stone" for x in range(48) for z in range(48)})
    state.update(start=dict(state["world"]), x=20.5, y=5.0, z=20.5, speed=0.0, view=0.0, tilt=0.0, friend=(2, 5, 2))
    play.changed(state)


def test_walk_jump_and_walls(finished):
    play, state = finished
    flat(play, state)
    for _ in range(30):
        play.update(state, {"w"}, 1 / 30)
    assert abs(state["x"] - 24.7) < 0.05 and state["y"] == 5.0
    highest = 0
    play.update(state, {"space"}, 1 / 30)
    for _ in range(40):
        play.update(state, set(), 1 / 30)
        highest = max(highest, state["y"])
    assert 6.05 < highest < 6.5 and 5.0 <= state["y"] < 5.1        # high enough for one block, not for two
    state["world"][26, 5, 20] = "stone"
    play.changed(state)
    for _ in range(40):
        play.update(state, {"w"}, 0.2)                              # very slow PC: still not through the wall
    assert 25.5 < state["x"] <= 25.7


@pytest.mark.parametrize("seconds", (0.004, 1 / 30, 0.2))
def test_a_jump_works_on_fast_and_slow_computers(finished, seconds):
    play, state = finished
    flat(play, state)
    highest = 0
    for _ in range(round(0.6 / seconds)):
        play.update(state, {"space"} if highest < 5.1 else set(), seconds)
        highest = max(highest, state["y"])
    assert highest > 5.7


def test_dig_build_make_save_load(finished):
    play, state = finished
    flat(play, state)
    state["tilt"] = -60.0
    hit = play.aim(state)
    assert hit[0] == (21, 4, 20) and hit[1] == "y"
    play.press(state, "f")
    assert (21, 4, 20) not in state["world"] and state["bag"][0] == ["stone", 1]
    state["view"] = 180.0
    play.press(state, "e")
    assert state["world"][19, 5, 20] == "stone" and state["bag"][0] is None
    state["tilt"] = -89.0
    state["bag"][0] = ["stone", 5]
    play.press(state, "e")                                          # in your own feet
    assert state["bag"][0] == ["stone", 5] and (20, 5, 20) not in state["world"]
    play.press(state, "c")
    play.press(state, "3")
    assert state["bag"][:2] == [["stone", 1], ["tiles", 4]]
    play.press(state, "4")
    assert state["say"][0] == "something is missing"
    fine(play.draw(state))
    play.press(state, "c")


def test_save_and_load_bring_everything_back(finished, tmp_path):
    play, state = finished
    state["tilt"] = -80.0
    for _ in range(4):
        play.press(state, "f")
        for _ in range(20):
            play.update(state, set(), 1 / 30)
    assert play.mine.count(state["bag"], "earth") > 1
    play.press(state, "k")
    world, bag, place = dict(state["world"]), [slot and list(slot) for slot in state["bag"]], [state[part] for part in "xyz"]
    play.press(state, "f")
    state["x"] += 5
    play.press(state, "l")
    assert state["world"] == world and state["bag"] == bag and all(abs(state[part] - old) < 0.001 for part, old in zip("xyz", place))


@pytest.mark.parametrize("text", ["", "MiloCraft 1\n", "MiloCraft 1\nseed 7\n", "\0\xff\x01", "MiloCraft 1\nseed 3\nyou 5 5 5\n" + "bag stone 9999\n" * 8, "MiloCraft 1\nseed 3\nyou 5 5 5\n" + "bag stone 9\n" * 9,
                                  "MiloCraft 1\nseed 3\nseed 4\nyou 5 5 5\n" + "bag empty\n" * 8])
def test_a_broken_file_changes_nothing(finished, text):
    play, state = finished
    (play.HERE / play.FILE).write_bytes(text.encode("latin-1"))
    world, seed = dict(state["world"]), state["seed"]
    play.press(state, "l")
    assert state["world"] == world and state["seed"] == seed and "broken file" in state["say"][0], state["say"]
    fine(play.draw(state))


def test_a_place_inside_of_a_block_is_repaired(finished):
    play, state = finished
    (play.HERE / play.FILE).write_text("MiloCraft 1\nseed 3\nyou 20.5 2 20.5\n" + "bag empty\n" * 8, encoding="utf-8")
    play.press(state, "l")
    assert play.mine.is_free(state["world"], state["x"], state["y"], state["z"])


def test_the_picture_is_not_mirrored(finished):
    """You look along x. Then z grows to the right: a lamp there must be on the right half, and one that's higher in the upper half."""
    play, state = finished
    for place, right, upper in (((25, 6, 22), True, None), ((25, 6, 18), False, None), ((25, 8, 20), None, True), ((25, 5, 20), None, False)):
        flat(play, state)
        state["say"] = ("", 0)
        before = play.draw(state)
        state["world"][place] = "lamp"
        play.changed(state)
        spots = [(x, y) for y, (a, b) in enumerate(zip(before, play.draw(state))) for x in range(192) if a[x] != b[x] and y < 95]
        x, y = sum(x for x, _ in spots) / len(spots), sum(y for _, y in spots) / len(spots)
        assert right is None or (x > 96) == right, place
        assert upper is None or (y < 60) == upper, place


def test_each_ray_finds_the_nearest_block(finished):
    """The picture's rays against a much simpler way: the nearest of all blocks, as boxes."""
    play, state = finished
    rng = random.Random(5)
    world = {(rng.randrange(20), rng.randrange(20), rng.randrange(20)): "stone" for _ in range(500)}

    def box(place, eye, way):
        near, far = 0, math.inf
        for low, start, step in zip(place, eye, way):
            a, b = sorted(((low - start) / step, (low + 1 - start) / step))
            near, far = max(near, a), min(far, b)
        return near if near < far else math.inf

    for _ in range(200):
        eye, way = [rng.uniform(0, 20) for _ in range(3)], play.mine.direction(rng.uniform(0, 360), rng.uniform(-85, 85))
        here = tuple(map(math.floor, eye))
        nearest = min(box(place, eye, way) for place in world if place != here)
        hit = play.mine.cast({p: b for p, b in world.items() if p != here}, eye, way, 60)
        assert (hit is None and nearest == math.inf) or abs(hit[2] - nearest) < 1e-9


def test_extras(tmp_path, monkeypatch):
    play, state = game(folder(tmp_path, FILES), monkeypatch)
    flat(play, state)
    state["world"][30, 5, 30] = "water"
    play.changed(state)
    play.update(state, set(), 0.2)
    before = sum(name == "water" for name in state["world"].values())
    for _ in range(12):
        play.update(state, set(), 0.2)
    assert sum(name == "water" for name in state["world"].values()) > before >= 1
    state["time"] = 119.9
    play.update(state, set(), 0.1)
    assert state["day"] == 0.25
    fine(play.draw(state))
    for _ in range(200):
        play.update(state, set(), 0.2)
    assert abs(state["friend"][0] - state["x"]) + abs(state["friend"][2] - state["z"]) < 4


@pytest.mark.parametrize("word, width", (("small", 64), ("big", 192)))
def test_other_sizes_and_worlds(tmp_path, monkeypatch, word, width):
    play, state = game(folder(tmp_path, FILES[:7]), monkeypatch, word, "1234")
    assert state["seed"] == 1234 and play.WIDTH // state["pixels"] == width
    fine(play.draw(state))


def test_the_sizes_are_the_same_in_every_file():
    text = {file: (SOLVED / f"{file}.py").read_text(encoding="utf-8") for file in FILES}
    blocks = (SOLVED / "block_kinds.py").read_text(encoding="utf-8")
    assert "WIDE, TALL = 48, 24" in blocks and "SLOTS = 8" in blocks
    assert "WIDE = 48" in text["m1_world"] and "TALL = 24" in text["m1_world"] and "WIDE = 48" in text["m3_move"]
    assert "WIDE, TALL = 48, 24" in text["m4_dig"] and "WIDE, TALL = 48, 24" in text["m7_save"]
    assert "LIMIT = 25" in text["m5_bag"] and "LIMIT, SLOTS = 25, 8" in text["m7_save"]
    assert "HALF, HIGH = 0.3, 1.7" in text["m4_dig"] and "HALF = 0.3" in text["m3_move"] and "HIGH = 1.7" in text["m3_move"]


def test_the_pages_promises():
    page = (LESSON / "README.md").read_text(encoding="utf-8")
    demo = subprocess.run([sys.executable, "demo.py"], cwd=LESSON, capture_output=True, encoding="utf-8", timeout=60)
    assert demo.returncode == 0, demo.stderr
    section = page.split("\n## Demo", 1)[1].split("\n## ", 1)[0]
    assert demo.stdout.strip() in section, demo.stdout
    source = (SOLVED / "m7_save.py").read_text(encoding="utf-8")
    assert all(f"py check.py {word}" in page for word in ("L16",)) and "MiloCraft 1" in source and "Mojang" in page
