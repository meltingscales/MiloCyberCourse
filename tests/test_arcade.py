"""trackL's games (L1 to L7): the workbench arcade.py, each play.py with the reference rules and with the empty skeletons, and what the lessons promise."""
import _thread
import importlib.util
import os
import random
import re
import signal
import subprocess
import sys
import threading
import types
import xml.etree.ElementTree as ET
from collections import deque
from pathlib import Path

import pytest

from helpers import SOLUTIONS
from more_examples import without_more_examples

ROOT = Path(__file__).resolve().parents[1]
TRACK = ROOT / "courses/trackL-gamesAndGraphics"
LESSONS = {"L1": "L1_tic_tac_toe", "L2": "L2_never_loses", "L3": "L3_crates", "L4": "L4_mines", "L5": "L5_falling_blocks", "L6": "L6_bricks", "L7": "L7_life"}
RULES = {"L1": "tictactoe", "L2": "computer", "L3": "crates", "L4": "mines", "L5": "blocks", "L6": "bricks", "L7": "life"}
needs_solutions = pytest.mark.skipif(SOLUTIONS is None, reason="needs the solutions repo")


def load_arcade():
    spec = importlib.util.spec_from_file_location("arcade", TRACK / "arcade.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["arcade"] = module          # play.py imports the same one
    spec.loader.exec_module(module)
    return module


arcade = load_arcade()


def solved(lesson):
    return arcade.load_game(TRACK / LESSONS[lesson], SOLUTIONS / "courses/trackL-gamesAndGraphics" / LESSONS[lesson])


def skeleton(lesson, tmp_path):
    """The game with nothing filled in. In a learner's fork the files are filled in, so this empties every function that isn't given."""
    folder = tmp_path / "trackL-empty"
    folder.mkdir()
    for name in {RULES[lesson], "tictactoe" if lesson == "L2" else RULES[lesson]}:
        text = next(TRACK.glob(f"L*/{name}.py")).read_text(encoding="utf-8")
        out, skip = [], False
        for line in text.splitlines():
            if line and not line.startswith((" ", ")")):
                skip = False
            if line.startswith("def ") and not line.startswith("def other("):
                out += [line, '    raise NotImplementedError("not yet")', ""]
                skip = True
            elif not skip:
                out.append(line)
        (folder / f"{name}.py").write_text("\n".join(out) + "\n", encoding="utf-8")
    return arcade.load_game(TRACK / LESSONS[lesson], folder)


def machine(module, *values):
    m = arcade.Machine(module.Play(*values))
    m.picture()
    return m


# ---------------------------------------------------------------- the workbench
def test_a_picture_is_valid_svg_and_escapes_text():
    scene = arcade.Scene(100, 80)
    scene.rect(1, 2, 3, 4, "#ffffff")
    scene.circle(10, 10, 5, "#ffffff")
    scene.line(0, 0, 9, 9, "#ffffff")
    scene.text(50, 40, "a < b & c")
    scene.banner("Done")
    tree = ET.fromstring(scene.svg("a <title>"))
    texts = [e.text for e in tree.iter() if e.tag.endswith("text") or e.tag.endswith("title")]
    assert texts[0] == "a <title>" and "a < b & c" in texts and "Done" in texts


class Fails(arcade.Game):
    title, width, height, help = "x", 50, 50, ""

    def __init__(self, action):
        self.key = lambda name: action()

    def draw(self, scene):
        scene.rect(0, 0, 5, 5, "#ffffff")


def test_an_error_becomes_one_line_and_goes_away_again():
    answers = [ZeroDivisionError("division by zero"), None]

    def action():
        answer = answers.pop(0)
        if answer:
            raise answer
    m = arcade.Machine(Fails(action))
    m.key("a")
    assert "ZeroDivisionError: division by zero" in m.problem and "\n" not in m.problem
    m.key("a")
    assert m.problem == ""


@pytest.mark.parametrize("handler", [signal.default_int_handler, signal.SIG_IGN], ids=["normal", "in the background"])
def test_an_endless_loop_is_stopped(monkeypatch, request, handler):
    monkeypatch.setattr(arcade, "TOO_LONG", 0.3)
    request.addfinalizer(lambda old=signal.signal(signal.SIGINT, handler): signal.signal(signal.SIGINT, old))

    def forever():
        while True:
            pass
    m = arcade.Machine(Fails(forever))
    m.key("a")
    assert "Is there a loop that never ends?" in m.problem
    assert len(m.picture().shapes) == 1         # and the game goes on


def test_ctrl_c_still_stops_the_program():
    def pressed():
        threading.Timer(0.05, _thread.interrupt_main).start()
        while True:
            pass
    with pytest.raises(KeyboardInterrupt):
        arcade.Machine(Fails(pressed)).key("a")


def run_python(*args, cwd):
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"}
    return subprocess.run([sys.executable, *args], cwd=cwd, env=env, capture_output=True, encoding="utf-8", timeout=60)


def test_without_tkinter_there_is_a_friendly_line():
    code = "import sys; sys.modules['tkinter'] = None; sys.path.insert(0, '..'); import arcade; arcade.run(arcade.Game())"
    proc = run_python("-c", code, cwd=TRACK / LESSONS["L1"])
    assert proc.returncode != 0 and "This game needs tkinter" in proc.stderr and "Traceback" not in proc.stderr


def test_the_workbench_alone_says_how_to_play():
    assert "py play.py" in run_python("arcade.py", cwd=TRACK).stdout


# ---------------------------------------------------------------- the window, with a tkinter that only pretends
class Widget:
    made = []

    def __init__(self, *a, **options):
        self.options, self.bound, self.waiting, self.drawn = options, {}, [], 0
        Widget.made.append(self)

    def config(self, **options): self.options.update(options)
    def pack(self, **k): pass
    def title(self, text): self.name = text
    def resizable(self, *a): pass
    def bind(self, event, action): self.bound[event] = action
    def delete(self, what): self.drawn = 0
    def draw(self, *a, **k): self.drawn += 1
    create_rectangle = create_oval = create_line = create_text = draw

    def after(self, ms, action):
        self.waiting.append(action)
        return len(self.waiting) - 1

    def after_cancel(self, number): self.waiting[number] = None

    def mainloop(self):
        canvas = next(w for w in Widget.made if "<Button-1>" in w.bound)
        for x, y in ((60, 60), (170, 60), (60, 170)):
            canvas.bound["<Button-1>"](types.SimpleNamespace(x=x, y=y))
        canvas.bound["<Button-3>"](types.SimpleNamespace(x=300, y=300))
        for key in ("space", "Left", "Up", "Down", "n"):
            self.bound["<KeyPress>"](types.SimpleNamespace(keysym=key))
            self.bound["<KeyRelease>"](types.SimpleNamespace(keysym=key))
        for _ in range(20):
            actions, self.waiting = self.waiting, []
            for action in actions:
                if action:
                    action()
        assert canvas.drawn > 5


@needs_solutions
@pytest.mark.parametrize("lesson", LESSONS)
def test_the_window_shows_the_game(lesson, monkeypatch):
    fake = types.ModuleType("tkinter")
    fake.Tk = fake.Canvas = fake.Label = Widget
    fake.TclError = type("TclError", (Exception,), {})
    monkeypatch.setitem(sys.modules, "tkinter", fake)
    monkeypatch.setattr(Widget, "made", [])
    arcade.run(solved(lesson).Play())
    problem = [w for w in Widget.made if w.options.get("fg") == "#b3400e"]
    assert [w.options.get("text", "") for w in problem] == [""]


# ---------------------------------------------------------------- the games
@pytest.mark.parametrize("lesson", LESSONS)
def test_with_nothing_written_the_game_says_what_is_missing(lesson, tmp_path):
    m = machine(skeleton(lesson, tmp_path))
    said = {m.problem}
    for action, value in ((m.key, "space"), (m.key, "2"), (m.key, "right"), (m.key, "s"), (m.tick, 0.02), (lambda _: m.click(170, 170), None)):
        action(value)
        m.picture()
        said.add(m.problem)
    said.discard("")
    assert said and all(re.fullmatch(r"Not written yet: \w+\(\) in \w+\.py, line \d+", line) for line in said)


@needs_solutions
@pytest.mark.parametrize("lesson", LESSONS)
def test_playing_wildly_never_gives_an_error(lesson):
    m, rng = machine(solved(lesson)), random.Random(3)
    keys = ["left", "right", "up", "down", "space", "s", "p", "f", "u", "v", "1", "2", "3", "4", "r", "a", "d"]
    for _ in range(150):
        m.key(rng.choice(keys))
        m.key_up(rng.choice(keys))
        m.click(rng.randrange(m.game.width), rng.randrange(m.game.height), rng.choice(("left", "right")))
        m.tick(0.016)
        m.picture()
        m.status()
        assert m.problem == ""


@needs_solutions
def test_a_whole_game_of_tic_tac_toe():
    m = machine(solved("L1"))
    for x, y in ((0, 0), (1, 0), (0, 0), (0, 1), (1, 1), (0, 2)):       # the third click goes to a square that's taken
        m.click(x * 120 + 60, y * 120 + 60)
    assert m.status() == "X has won!"


@needs_solutions
def test_every_level_of_crates_can_be_solved():
    module = solved("L3")
    rules = module.crates
    for number, rows in enumerate(module.LEVELS, 1):
        level, first = module.read_level(rows)
        queue, seen, found = deque([first]), set(), False
        while queue and not found:
            state = queue.popleft()
            found = rules.is_solved(level, state)
            for direction in rules.DIRECTIONS:
                after = rules.move(level, state, direction)
                key = (after["player"], frozenset(after["crates"]))
                if key not in seen:
                    seen.add(key)
                    queue.append(after)
        assert found, f"level {number}"


@needs_solutions
def test_the_glider_gun_shoots_as_the_page_says():
    m = machine(solved("L7"))
    m.key("4")
    before = len(m.game.alive)
    for _ in range(30):
        m.key("s")
    assert before == 36 and len(m.game.alive) == before + 5             # 30 generations later: the same gun, and one glider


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
def test_the_code_in_the_idea_runs(lesson, tmp_path):
    """Pieces of code in "The idea" that belong together run one after the other. Where the page shows the output, it has to be this one."""
    idea = page(lesson).split("\n## The idea\n")[1].split("\n## Demo\n")[0]
    start = {"L2": 'board = ["X"] * 4 + [" "] * 5\nsquare = 4\nwinner = lambda board: None\n'}.get(lesson, "")
    code, expected = start, []
    for block, output in re.findall(r"```python\n(.*?)```(?:\n\n```text\n(.*?)```)?", idea, re.S):
        code += block + "\n"
        expected += output.splitlines()
    if code == start:
        return
    (tmp_path / "idea.py").write_text(code, encoding="utf-8")
    proc = run_python("idea.py", cwd=tmp_path)
    assert proc.returncode == 0, proc.stderr
    printed = proc.stdout.splitlines()
    assert [line for line in expected if line not in printed] == []


@pytest.mark.parametrize("lesson", LESSONS)
def test_every_picture_is_on_the_page_and_explained(lesson):
    text, pictures = page(lesson), sorted(p.name for p in (TRACK / LESSONS[lesson]).glob("*.svg"))
    assert "finished.svg" in pictures and len(pictures) >= 2
    for name in pictures:
        assert re.search(rf"!\[[^\]]{{20,}}\]\({name}\)\n\nIn words: ", text), name
        ET.parse(TRACK / LESSONS[lesson] / name)
