# MiloCyberCourse: notes for AI agents

`AGENTS.md` is a symlink to this file. Edit `CLAUDE.md` only.

## What this is
A hands-on, auto-graded course (bachelor's → master's level cyber knowledge) for a learner who forks this repo.
Two repos work as a pair:

* `~/Git/MiloCyberCourse` (this repo, public): skeletons with `FILLMEIN` markers, READMEs, and the grader (`grader/`).
* `~/Git/MiloCyberCourse-solutions` (public): the SAME `courses/...` paths, fully solved, with no `FILLMEIN` anywhere.

## Grader
* pytest. `pytest.ini` puts `grader/` on the path. `grader/helpers.py` resolves the learner root (`MILO_ROOT`, default this repo)
  and the solutions root (`MILO_SOLUTIONS`, else `./.solutions`, else `../MiloCyberCourse-solutions`).
* Tests compare the learner's results with the reference solution's results on the same inputs
  (results over implementation). Use `both(rel)`, `run_py`, `compile_c`, `run_bin`, `check_quiz`.
* Every test needs `@pytest.mark.item(course, id, title, files=[...])`. `conftest.py` builds the summary table
  (terminal + `$GITHUB_STEP_SUMMARY`). A failing test whose `files` still contain `FILLMEIN` is reported as
  TODO and turned into a skip, so learners' CI stays green while they work. `MILO_STRICT=1` disables that.
* CI: `.github/workflows/autograder.yml` checks the solutions out into `.solutions/` and runs under `xvfb-run` (tkinter) with gcc.
  The solutions repo's own CI runs this grader against itself in strict mode, which proves every test is passable.

## Adding a course item
1. Skeleton in `courses/courseN-name/<id>_<slug>/` with a docstring/comment spec, light hints, and `FILLMEIN`.
2. The solved file at the same path in the solutions repo.
3. Tests in `grader/test_courseN_*.py` with the `item` marker; write a clear assertion message, because it becomes the hint.
4. Update the course README table. Push both repos and check that the solutions CI is green.

## Conventions
* Python 3.12, stdlib only inside course items unless the item is *about* a library.
* C: `-std=c11 -Wall`; Linux/WSL assumed. The grader uses AddressSanitizer where leaks or overflows matter.
* Output specs must be exact and stated in the skeleton, because tests compare output to the reference.
* The README's course list is the roadmap; course2 (LC-3) and course5/6/8 are TBD.
