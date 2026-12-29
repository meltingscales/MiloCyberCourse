"""trackC's lessons promise what each demo.py prints: run them and compare with the page. Also the given tournament, and the programs to repair."""
import importlib.util
import os
import random
import re
import subprocess
import sys
from pathlib import Path

import pytest

from more_examples import without_more_examples

ROOT = Path(__file__).resolve().parents[1]
TRACK = ROOT / "courses/trackC-dataStructures"
LESSONS = sorted(p.parent.name for p in TRACK.glob("*/demo.py"))


def run(script, cwd=None):
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"}
    return subprocess.run([sys.executable, script], cwd=cwd or script.parent, env=env, capture_output=True, encoding="utf-8", timeout=60)


def test_every_lesson_has_a_demo():
    assert len(LESSONS) == 11


@pytest.mark.parametrize("lesson", LESSONS)
def test_the_page_shows_what_the_demo_prints(lesson):
    proc = run(TRACK / lesson / "demo.py")
    assert proc.returncode == 0, proc.stderr
    page = without_more_examples((TRACK / lesson / "README.md").read_text(encoding="utf-8")).split("\n## Demo\n")[1].split("\n## Your turn\n")[0]
    blocks = re.findall(r"```text\n(.*?)```", page, re.S)
    assert blocks, "the page shows no output"
    shown = [line.rstrip() for line in proc.stdout.splitlines()]
    for block in blocks:
        assert [line for line in block.splitlines() if line.rstrip() not in shown] == []


def test_the_table_of_copies_is_the_one_from_the_demo():
    shown = run(TRACK / "6a_dynamic_array/demo.py").stdout.split()
    page = (TRACK / "6a_dynamic_array/README.md").read_text(encoding="utf-8")
    for numbers in re.findall(r"^\| [12],000 \| (.*) \|$", page, re.M):
        assert all(n.replace(",", "") in shown for n in numbers.split(" | "))


def test_the_metro_error_that_the_page_asks_about(tmp_path):
    demo = tmp_path / "demo.py"
    text = (TRACK / "6d_doubly_linked/demo.py").read_text(encoding="utf-8")
    demo.write_text(text + "\nconnect(harbour.prev, harbour.next)\n", encoding="utf-8")
    assert "'NoneType' object has no attribute 'next'" in run(demo).stderr


def test_the_recursion_without_a_base_case(tmp_path):
    demo = tmp_path / "demo.py"
    text = (TRACK / "1c_recursion/demo.py").read_text(encoding="utf-8")
    assert "if n == 0" in text
    demo.write_text(text.replace("if n == 0", "if n == 10"), encoding="utf-8")
    assert "RecursionError" in run(demo).stderr


def test_the_forgotten_discard(tmp_path):
    demo = tmp_path / "demo.py"
    text = (TRACK / "6g_snake/demo.py").read_text(encoding="utf-8")
    assert "names.discard(left)" in text
    demo.write_text(text.replace("names.discard(left)", "# names.discard(left)"), encoding="utf-8")
    assert "is ada inside? True" in run(demo).stdout


@pytest.mark.parametrize("name", ["a2_fix_names", "b2_fix_ports"])
def test_the_programs_to_repair_look_fine(name):
    """The bugs are for the learner to find: what the example prints is what the comments promise."""
    script = TRACK / f"6i_assessment/{name}.py"
    promised = [line.split("# ")[1] for line in script.read_text(encoding="utf-8").splitlines() if line.startswith("    print(")]
    proc = run(script)
    assert proc.returncode == 0 and proc.stdout.splitlines() == promised


def load(path, name, monkeypatch):
    monkeypatch.syspath_prepend(str(path.parent))
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_tournament_has_the_bots_of_the_grader(monkeypatch):
    """The learner's own tournament and the grader must play the same opponents, and ask for the same score."""
    monkeypatch.delitem(sys.modules, "rps_bot", raising=False)
    given = load(TRACK / "6h_rps_bot/tournament.py", "tournament", monkeypatch)
    monkeypatch.delitem(sys.modules, "rps_bot", raising=False)
    monkeypatch.syspath_prepend(str(ROOT / "grader"))
    import test_trackC_data_structures as grader
    asked = next(m for m in grader.test_C6h_rps.pytestmark if m.name == "parametrize").args[1]
    assert [(name, need / 100) for name, _, need in given.HOUSE] == asked
    theirs = {"rock": grader.HouseRock(), "cycler": grader.HouseCycler(), "copycat": grader.HouseCopycat(), "beat_last": grader.HouseBeatLast(),
              "frequency": grader.HouseFrequency(), "pattern": grader.HousePattern(99)}
    dice = random.Random(5)
    mine, yours = dice.choices("RPS", k=200), dice.choices("RPS", k=200)
    for name, House, _ in given.HOUSE:
        bot = House()
        for n in range(200):
            assert bot.move(mine[:n], yours[:n]) == theirs[name].move(mine[:n], yours[:n]), name
