import csv
import random

import pytest

from helpers import both, learner, reference, run_py

C = "course4-pythonExcel"
P = "courses/course4-pythonExcel"
STATS = f"{P}/4a_apples/stats.py"
GRADES = f"{P}/4b_grades/grades.py"
GRADES_CSV = f"{P}/4b_grades/grades.csv"
APPLES_CSV = f"{P}/4a_apples/apples.csv"


@pytest.mark.item(C, "4a", "apple stats (freebie)", files=[STATS, APPLES_CSV])
def test_4a_stats():
    expected = run_py(reference(STATS)).stdout
    proc = run_py(learner(STATS))
    assert proc.returncode == 0, f"stats.py crashed: {proc.stderr.strip()[-200:]}"
    assert proc.stdout == expected, "output differs from the reference. Did you change the freebie or the CSV?"


def random_csv(path, seed):
    rng = random.Random(seed)
    names = rng.sample(["Ana", "Ben", "Cy", "Dee", "Eli", "Fay", "Gus", "Hal"], 6)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["student", "date", "assignment", "grade"])
        for week in range(8):
            for name in names:
                if rng.random() < 0.85:
                    w.writerow([name, f"2026-0{1 + week // 4}-{10 + week:02d}", f"a{week}", rng.choice([rng.randint(50, 100), round(rng.uniform(50, 100), 1)])])


@pytest.mark.item(C, "4b", "load_grades", files=[GRADES, GRADES_CSV])
def test_4b_load(tmp_path):
    mine, ref = both(GRADES)
    for path in (learner(GRADES_CSV), tmp_path / "r.csv"):
        if path.name == "r.csv":
            random_csv(path, 1)
        expected, got = ref.load_grades(path), mine.load_grades(path)
        assert isinstance(got, list) and len(got) == len(expected), f"expected {len(expected)} rows, got {len(got) if isinstance(got, list) else got!r}"
        assert got == expected, f"first row should be {expected[0]!r}, got {got[0]!r}"


@pytest.mark.item(C, "4b", "average + rank", files=[GRADES, GRADES_CSV])
@pytest.mark.parametrize("seed", [None, 1, 2, 3])
def test_4b_average_rank(tmp_path, seed):
    mine, ref = both(GRADES)
    path = learner(GRADES_CSV)
    if seed is not None:
        path = tmp_path / "r.csv"
        random_csv(path, seed)
    rows = ref.load_grades(path)
    averages = ref.average_by_student(rows)
    got_avg = mine.average_by_student(rows)
    assert got_avg == pytest.approx(averages), f"averages should be {averages}, got {got_avg}"
    tied = dict(averages, Zed=max(averages.values()), Aaron=max(averages.values()))
    for avgs in (averages, tied):
        expected, got = ref.rank_students(avgs), mine.rank_students(avgs)
        assert [tuple(p) for p in got] == expected, f"ranking should be {expected}, got {got}"


@pytest.mark.item(C, "4b", "grades.py output", files=[GRADES, GRADES_CSV])
def test_4b_main():
    expected = run_py(reference(GRADES)).stdout
    proc = run_py(learner(GRADES))
    assert proc.returncode == 0, f"grades.py crashed: {proc.stderr.strip()[-200:]}"
    assert proc.stdout == expected, f"expected:\n{expected}\ngot:\n{proc.stdout}"
