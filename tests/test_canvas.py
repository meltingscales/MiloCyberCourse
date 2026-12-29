"""trackL, L8 to L15: the workbench canvas.py, the demos, and the scenes.

Nothing here opens a window, and tkinter isn't needed: a stand-in plays its part.
The scenes are drawn with the reference solutions, if they're there, and compared with slower and simpler ways to calculate the same picture.
"""
import importlib.util
import math
import os
import re
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path
from types import SimpleNamespace

import pytest

from more_examples import without_more_examples

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "grader"))
import helpers  # noqa: E402

REL = "courses/trackL-gamesAndGraphics"
TRACK = ROOT / REL
LESSONS = sorted((p.name for p in TRACK.glob("L*_*") if 8 <= int(p.name[1:].split("_")[0]) <= 15), key=lambda name: int(name[1:].split("_")[0]))
SOLVED = helpers.SOLUTIONS / REL if helpers.SOLUTIONS and (helpers.SOLUTIONS / REL / "canvas.py").is_file() else None
needs_solutions = pytest.mark.skipif(SOLVED is None, reason="needs the solutions repo")


def module(path: Path):
    spec = importlib.util.spec_from_file_location("trackL_" + path.parent.name + "_" + path.stem, path)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


canvas = module(TRACK / "canvas.py")


def solved(rel):
    if str(SOLVED) not in sys.path:
        sys.path.insert(0, str(SOLVED))
    return module(SOLVED / rel)


def run(script, *args, cwd=None):
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"}
    return subprocess.run([sys.executable, str(script), *args], cwd=cwd or Path(script).parent, env=env, capture_output=True, encoding="utf-8", timeout=90)


# ---------------- pictures as files ----------------
FRAME = [[(255, 0, 0), (0, 255, 0), (0, 0, 255)], [(1, 2, 3), (4, 5, 6), (7, 8, 9)]]


def read_png(data):
    """A PNG reader for the kind that canvas writes: 8 bits, RGB, no filters."""
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    at, packed, size = 8, b"", None
    while at < len(data):
        length, name = struct.unpack(">I4s", data[at:at + 8])
        body = data[at + 8:at + 8 + length]
        assert struct.unpack(">I", data[at + 8 + length:at + 12 + length])[0] == zlib.crc32(name + body)
        if name == b"IHDR":
            size = struct.unpack(">II", body[:8])
        elif name == b"IDAT":
            packed += body
        at += 12 + length
    raw, (width, height) = zlib.decompress(packed), size
    rows = [raw[y * (width * 3 + 1):(y + 1) * (width * 3 + 1)] for y in range(height)]
    assert all(row[0] == 0 for row in rows)
    return [[tuple(row[1 + 3 * x:4 + 3 * x]) for x in range(width)] for row in rows]


def test_ppm_and_png():
    assert canvas.to_ppm(FRAME) == b"P6 3 2 255\n" + bytes([255, 0, 0, 0, 255, 0, 0, 0, 255, 1, 2, 3, 4, 5, 6, 7, 8, 9])
    assert read_png(canvas.to_png(FRAME)) == FRAME
    big = read_png(canvas.to_png(FRAME, 3))
    assert (len(big[0]), len(big)) == (9, 6) and big[5][8] == (7, 8, 9) and big[0][3] == (0, 255, 0)


def bmp(frame, bits=24, top_first=False):
    step, width, height = bits // 8, len(frame[0]), len(frame)
    rows = []
    for row in frame if top_first else frame[::-1]:
        line = b"".join(bytes((b, g, r) + (0,) * (step - 3)) for r, g, b in row)
        rows.append(line + bytes(-len(line) % 4))
    data = b"".join(rows)
    return b"BM" + struct.pack("<IIIIiiHHIIiiII", 54 + len(data), 0, 54, 40, width, -height if top_first else height, 1, bits, 0, len(data), 0, 0, 0, 0) + data


@pytest.mark.parametrize("bits", (24, 32))
@pytest.mark.parametrize("top_first", (False, True))
def test_load_reads_what_paint_writes(tmp_path, bits, top_first):
    (tmp_path / "a.bmp").write_bytes(bmp(FRAME, bits, top_first))
    assert canvas.load(tmp_path / "a.bmp") == FRAME


@pytest.mark.parametrize("data, message", [
    (b"\x89PNG" + bytes(60), "isn't a BMP picture inside"),
    (bmp(FRAME, 32).replace(struct.pack("<HH", 1, 32), struct.pack("<HH", 1, 8)), "8 bits per pixel"),
    (bmp(FRAME)[:-9], "cut off"),
    (b"BM123", "not even its header"),
    (bmp(FRAME).replace(struct.pack("<ii", 3, 2), struct.pack("<ii", -3, 2)), "That can't be"),
])
def test_load_explains_a_bad_file(tmp_path, data, message):
    (tmp_path / "bad.bmp").write_bytes(data)
    with pytest.raises(canvas.Stop, match=message):
        canvas.load(tmp_path / "bad.bmp")
    with pytest.raises(canvas.Stop, match="There is no picture"):
        canvas.load("nowhere.bmp")


def test_all_textures_can_be_loaded():
    names = sorted(p.name for p in (TRACK / "textures").glob("*.bmp"))
    assert len(names) == 9
    for name in names:
        picture = canvas.load(name)
        assert len({len(row) for row in picture}) == 1, name


# ---------------- messages ----------------
def lesson_copy(tmp_path):
    folder = tmp_path / "track"
    shutil.copytree(TRACK, folder)
    return folder


@pytest.mark.parametrize("lesson", LESSONS)
def test_an_unfinished_lesson_says_what_is_missing_in_one_line(lesson, tmp_path):
    """With the skeletons as they are shipped. (A learner who runs these tests may have solved some: then there's a picture.)"""
    done = run(lesson_copy(tmp_path) / lesson / "play.py", "--picture")
    assert not done.stderr
    if done.returncode == 0:
        assert "Saved picture.png" in done.stdout
    else:
        assert re.search(r"^Not written yet: the function \w+ \(L\d+_\w+/\w+\.py, line \d+\)", done.stdout, re.M), done.stdout


@pytest.mark.parametrize("broken, message", [
    ("def new_frame(width, height, color)\n    return []\n", r"pixels\.py, line 1: Python can't read this line"),
    ("def new_frame(width, height, color):\n    return 1 / 0\n", r"L8_pixels/pixels\.py, line 2, in new_frame: ZeroDivisionError"),
    (None, r"needs the file L8_pixels/pixels\.py"),
])
def test_a_mistake_is_one_line_and_no_traceback(tmp_path, broken, message):
    folder = lesson_copy(tmp_path)
    if broken is None:
        (folder / "L8_pixels/pixels.py").unlink()
    else:
        (folder / "L8_pixels/pixels.py").write_text(broken, encoding="utf-8")
    done = run(folder / "L8_pixels/play.py", "--picture")
    assert done.returncode == 1 and not done.stderr and re.search(message, done.stdout), done.stdout


def test_without_tkinter_there_is_one_line(monkeypatch, capsys):
    monkeypatch.setitem(sys.modules, "tkinter", None)
    monkeypatch.setattr(sys, "argv", ["play.py"])
    with pytest.raises(SystemExit):
        canvas.run("x", dict, lambda state: FRAME)
    assert "no tkinter" in capsys.readouterr().out


# ---------------- the window, with a stand-in for tkinter ----------------
class FakeTk:
    """Only what canvas.Window uses. after() keeps its jobs, and pass_time() runs them."""
    TclError = RuntimeError

    def __init__(self):
        self.jobs, self.now, self.number, self.bound, self.open, self.shown, self.name = {}, 0, 0, {}, True, 0, ""
        self.tk = SimpleNamespace(call=lambda *args: self.count())

    def count(self):
        self.shown += 1

    def after(self, wait, job, *values):
        self.number += 1
        self.jobs[self.number] = (self.now + wait, job, values)
        return self.number

    def after_cancel(self, number):
        self.jobs.pop(number, None)

    def pass_time(self, wait):
        end = self.now + wait
        while self.open and (ready := sorted((when, number) for number, (when, _, _) in self.jobs.items() if when <= end)):
            self.now, number = ready[0]
            _, job, values = self.jobs.pop(number)
            job(*values)
        self.now = end

    def bind(self, name, job):
        self.bound[name] = job

    def destroy(self):
        self.open = False

    def title(self, text):
        self.name = text

    def PhotoImage(self, **_):  # noqa: N802
        return SimpleNamespace(configure=lambda **_: None)

    def Label(self, *_, **__):  # noqa: N802
        return SimpleNamespace(pack=lambda: None, bind=self.bind)

    def resizable(self, *_):
        pass

    focus_force = resizable


def window(**functions):
    root = FakeTk()
    given = {"update": None, "press": None, "mouse": None, "draw": lambda state: FRAME, **functions}
    return root, canvas.Window(root, root, "a title", {}, FRAME, **given)


def key(name):
    return SimpleNamespace(keysym=name)


def test_a_held_key_counts_once_although_linux_repeats_it():
    pressed, held = [], []
    root, _ = window(press=lambda state, name: pressed.append(name), update=lambda state, keys, seconds: held.append(set(keys)))
    root.bound["<KeyPress>"](key("Left"))
    for _ in range(5):  # what X11 sends while a key is held down
        root.pass_time(30)
        root.bound["<KeyRelease>"](key("Left"))
        root.bound["<KeyPress>"](key("Left"))
    root.pass_time(100)
    assert pressed == ["left"] and held[-1] == {"left"}
    root.bound["<KeyRelease>"](key("Left"))
    root.pass_time(100)
    assert held[-1] == set()
    root.bound["<KeyPress>"](key("Left"))
    assert pressed == ["left", "left"]


def test_the_window_forgets_keys_when_it_loses_the_focus_and_esc_closes_it():
    root, shown = window()
    root.bound["<KeyPress>"](key("a"))
    root.bound["<FocusOut>"](None)
    assert shown.held == set()
    root.bound["<KeyPress>"](key("Escape"))
    assert not root.open


def test_p_saves_the_picture(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    root, _ = window()
    root.bound["<KeyPress>"](key("P"))
    assert read_png((tmp_path / "picture.png").read_bytes())[0][0] == (255, 0, 0)


def test_the_mouse_arrives_as_a_pixel():
    seen = []
    root, _ = window(mouse=lambda state, x, y, first: seen.append((x, y, first)))
    root.bound["<Button-1>"](SimpleNamespace(x=9, y=4))
    root.bound["<B1-Motion>"](SimpleNamespace(x=-1, y=11))
    assert seen == [(2, 1, True), (-1, 2, False)]


@pytest.mark.parametrize("where", ("draw", "update", "press"))
def test_a_mistake_while_it_runs_closes_the_window(where):
    armed = []

    def fails(*_):
        if armed:
            raise ZeroDivisionError("division by zero")
        return FRAME

    root, _ = window(**{where: fails})
    root.pass_time(50)
    assert root.open and root.shown > 1
    armed.append(True)
    if where == "press":
        root.bound["<KeyPress>"](key("a"))
    root.pass_time(100)
    assert not root.open and isinstance(root.problem, ZeroDivisionError)


# ---------------- the pages ----------------
def test_every_lesson_is_complete():
    assert [name.split("_")[0] for name in LESSONS] == [f"L{n}" for n in range(8, 16)]
    for lesson in LESSONS:
        for name in ("README.md", "demo.py", "play.py", "quiz.txt", "scene.png"):
            assert (TRACK / lesson / name).is_file(), f"{lesson}/{name}"
        for picture in (TRACK / lesson).glob("*.png"):
            if picture.name != "picture.png":
                assert picture.stat().st_size < 60_000, picture


@pytest.mark.parametrize("lesson", LESSONS)
def test_the_page_shows_what_the_demo_prints(lesson):
    done = run(TRACK / lesson / "demo.py")
    assert done.returncode == 0, done.stderr
    page = without_more_examples((TRACK / lesson / "README.md").read_text(encoding="utf-8")).split("\n## Demo\n")[1].split("\n## Your turn\n")[0]
    block = re.findall(r"```text\n(.*?)```", page, re.S)[0]
    assert [line.rstrip() for line in block.rstrip().splitlines()] == [line.rstrip() for line in done.stdout.rstrip().splitlines()]


@pytest.mark.parametrize("lesson", LESSONS)
def test_the_hints_of_the_quiz_name_parts_that_the_page_has(lesson):
    if SOLVED is None:
        pytest.skip("needs the solutions repo")
    idea = (TRACK / lesson / "README.md").read_text(encoding="utf-8").split("\n## The idea\n")[1].split("\n## Demo\n")[0]
    parts = [int(n) for n in re.findall(r"^\*\*(\d+)\. ", idea, re.M)]
    assert parts == list(range(1, len(parts) + 1))
    for part in re.findall(r"^#hint \w+: The idea, part (\d+)", (SOLVED / lesson / "quiz.txt").read_text(encoding="utf-8"), re.M):
        assert int(part) in parts


# ---------------- the scenes ----------------
@needs_solutions
@pytest.mark.parametrize("lesson", LESSONS)
def test_the_solved_lesson_draws_the_picture_and_reacts(lesson):
    """One picture of each lesson, one step with keys held down, and each key that its page mentions."""
    play = solved(f"{lesson}/play.py")
    state = play.make()
    first = play.draw(state)
    assert (len(first[0]), len(first)) == (160, 100)
    assert all(len(color) == 3 and all(isinstance(part, int) and 0 <= part <= 255 for part in color) for row in first for color in row)
    assert len({color for row in first for color in row}) > 3
    if hasattr(play, "update"):
        for keys in ({"up", "left"}, {"down", "right"}, {"a", "plus"}, {"d", "minus"}, set()):
            play.update(state, keys, 0.1)
            play.draw(state)
    if hasattr(play, "press"):
        for name in ("space", "m", "f", "o", "d", "s", "r", "c", "1", "7", "x"):
            play.press(state, name)
            play.draw(state)


@needs_solutions
def test_the_cube_has_no_holes():
    """A cube has no gaps, so in each row of the screen, its pixels stand next to each other. At many angles, also exactly from the side."""
    play = solved("L11_textured_cube/play.py")
    state = play.make()
    for left in range(0, 360, 30):
        for up in (-90, -50, -25, 0, 10, 45):
            seen = 0
            for row in play.draw(state | {"left": left, "up": up}):
                filled = [x for x, color in enumerate(row) if color != play.NIGHT]
                if filled:
                    seen += 1
                    assert filled == list(range(filled[0], filled[-1] + 1)), f"a hole at left {left}, up {up}"
            assert seen > 40


@needs_solutions
def test_pictures_are_not_mirrored():
    """From left to right on the screen, u grows: on each of the six faces of the cube, on the planet, and on all four sides of a block."""
    play, tri = solved("L11_textured_cube/play.py"), solved("L11_textured_cube/triangles.py")
    assert play.UVS == [(0, 0), (1, 0), (1, 1), (0, 1)]  # top left, top right, bottom right, bottom left: like the corners of each face
    for face in play.FACES:
        normal = [sum(play.CORNERS[i][k] for i in face) / 4 for k in range(3)]  # the middle of the face is also the direction where it looks
        left = 0 if normal[1] else math.degrees(math.atan2(normal[0], -normal[2]))
        for angle in (left, -left):
            placed = [play.wire.turn_x(play.wire.turn_y(play.CORNERS[i], angle), -90 * normal[1]) for i in face]
            if all(z < -0.99 for _, _, z in placed):  # turned so that this face looks at you
                break
        else:
            placed = [play.wire.turn_x(play.CORNERS[i], 90 * normal[1]) for i in face]
        assert all(z < -0.99 for _, _, z in placed), face
        screen = [play.wire.project((x, y, z + 5), 160, 100, 100) for x, y, z in placed]
        assert tri.faces_you(*screen[:3])
        assert screen[0][0] < screen[1][0] and abs(screen[0][1] - screen[1][1]) < 1e-6 and screen[0][1] < screen[3][1]  # top left, top right, below

    planet = solved("L12_planet/play.py").make()["seen"]
    middle = [(x, u) for x, y, _, (u, _) in planet if y == 50]
    assert len(middle) > 60 and [u for _, u in middle] == sorted(u for _, u in middle)
    column = [(y, v) for x, y, _, (_, v) in planet if x == 80]
    assert [v for _, v in column] == sorted(v for _, v in column)

    rays, walls = solved("L13_maze_rays/rays.py"), solved("L14_maze_textures/walls.py")
    maze = [".....", ".....", "..#..", ".....", "....."]
    for view, x, y in ((0, 0.5, 2.5), (90, 2.5, 0.5), (180, 4.5, 2.5), (270, 2.5, 4.5)):
        found = []
        for aside in range(-12, 13, 2):
            dx, dy = math.cos(math.radians(view + aside)), math.sin(math.radians(view + aside))
            distance, side = rays.cast(maze, x, y, dx, dy)
            found.append(walls.wall_u(x + dx * distance, y + dy * distance, side, dx, dy))
        assert found == sorted(found) and found[-1] - found[0] > 0.5, view


@needs_solutions
def test_the_walls_of_the_maze_are_as_far_as_tiny_steps_say():
    play = solved("L13_maze_rays/play.py")
    for x, y in ((1.6, 3.3), (3.5, 1.5), (12.4, 6.2)):
        for degrees in range(1, 360, 7):
            dx, dy = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
            distance, _ = play.rays.cast(play.MAZE, x, y, dx, dy)
            steps = 0
            while play.MAZE[int(y + dy * steps * 0.01)][int(x + dx * steps * 0.01)] == ".":
                steps += 1
            assert (steps - 1) * 0.01 - 1e-6 <= distance <= steps * 0.01 + 0.05, (x, y, degrees)


@needs_solutions
def test_the_tree_paints_the_nearest_wall_last():
    """From many places and in many directions: of all the walls that a ray meets, the nearest one comes last in the list of far_to_near."""
    play = solved("L15_doom/play.py")
    tree = play.make()["tree"]
    checked = 0
    for x10 in range(10, 130, 7):
        for y10 in range(10, 85, 7):
            x, y = x10 / 10 + 0.013, y10 / 10 + 0.017
            order = play.bsp.far_to_near(tree, (x, y))
            assert len(order) >= len(play.WALLS)
            for degrees in range(3, 360, 11):
                dx, dy = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
                met = [far for wall in order if (far := meets(x, y, dx, dy, wall)) is not None]
                if met:
                    checked += 1
                    assert met[-1] <= min(met) + 1e-6, (x, y, degrees)
    assert checked > 4000


def meets(x, y, dx, dy, wall):
    """How far along the ray is the wall? None if the ray misses it."""
    (ax, ay), (bx, by), _ = wall
    ex, ey = bx - ax, by - ay
    below = dx * ey - dy * ex
    if abs(below) < 1e-9:
        return None
    far = ((ax - x) * ey - (ay - y) * ex) / below
    part = ((ax - x) * dy - (ay - y) * dx) / below
    return far if far > 0 and 0 <= part <= 1 else None
