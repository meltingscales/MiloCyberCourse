"""course1-terminal: answers.txt files (helpers.check_answers), plus 1d's folder-building task."""
import pytest

from helpers import check_answers, check_assessment, either, learner, read_text_any, reference

C = "course1-terminal"
P = "courses/course1-terminal"


@pytest.mark.item(C, "1a", "meet the terminal", files=[f"{P}/1a_meet_the_terminal/answers.txt"])
def test_1a_answers(note):
    note(f"{check_answers(f'{P}/1a_meet_the_terminal/answers.txt')} answers correct")


@pytest.mark.item(C, "1b", "looking around: pwd, ls, cd", files=[f"{P}/1b_look_around/answers.txt"])
def test_1b_answers(note):
    note(f"{check_answers(f'{P}/1b_look_around/answers.txt')} answers correct")


@pytest.mark.item(C, "1c", "absolute and relative paths", files=[f"{P}/1c_paths/answers.txt"])
def test_1c_answers(note):
    note(f"{check_answers(f'{P}/1c_paths/answers.txt')} answers correct")


@pytest.mark.item(C, "1d", "mkdir, cp, mv: quiz", files=[f"{P}/1d_build/answers.txt"])
def test_1d_answers(note):
    note(f"{check_answers(f'{P}/1d_build/answers.txt')} answers correct")


@pytest.mark.item(C, "1d", "mkdir, cp, mv: quick quiz", files=[f"{P}/1d_build/quiz.txt"])
def test_1d_quiz(note):
    note(f"{check_answers(f'{P}/1d_build/quiz.txt')} answers correct")


@pytest.mark.item(C, "1e", "running programs", files=[f"{P}/1e_run_programs/answers.txt"])
def test_1e_answers(note):
    note(f"{check_answers(f'{P}/1e_run_programs/answers.txt')} answers correct")


@pytest.mark.item(C, "1f", 'PATH and "not recognized"', files=[f"{P}/1f_path/answers.txt"])
def test_1f_answers(note):
    note(f"{check_answers(f'{P}/1f_path/answers.txt')} answers correct")


@pytest.mark.item(C, "1g", "different shells", files=[f"{P}/1g_shells/answers.txt"])
def test_1g_answers(note):
    note(f"{check_answers(f'{P}/1g_shells/answers.txt')} answers correct")


BUILD = f"{P}/1d_build"


@pytest.mark.item(C, "1d", "mkdir, cp, mv: the my_project folder", files=[f"{BUILD}/answers.txt"])
def test_1d_built_tree():
    base = learner(BUILD)
    moved = {"my_project/docs/report.txt": "inbox/report.txt", "my_project/images/photo.jpg": "inbox/photo.jpg"}
    for rel in ("my_project/docs/report.txt", "my_project/docs/todo.txt", "my_project/images/photo.jpg", "my_project/notes.txt"):
        assert (base / rel).is_file(), f"1d_build/{rel} is missing (check with: ls 1d_build/{rel.rsplit('/', 1)[0]})"
    for rel in ("my_project/docs/report.txt", "my_project/docs/todo.txt", "my_project/images/photo.jpg"):
        expected = read_text_any(reference(f"{BUILD}/{rel}")).strip()
        assert read_text_any(base / rel).strip() == expected, f"1d_build/{rel} doesn't have the original file's contents"
    assert "hello" in read_text_any(base / "my_project/notes.txt").lower(), \
        "my_project/notes.txt should contain hello  (echo hello > my_project\\notes.txt)"
    for new, old in moved.items():
        assert not (base / old).exists(), f"1d_build/{old} is still there: MOVE it with mv (cp leaves the original behind)"
    assert (base / "inbox/todo.txt").is_file(), "1d_build/inbox/todo.txt is gone: COPY it with cp (mv takes the original away)"


@pytest.mark.item(C, "1h", "assessment", files=[f"{P}/1h_assessment/quiz_a.txt"], retake=[f"{P}/1h_assessment/quiz_b.txt"])
def test_1h_quiz(note):
    either(note, check_assessment, f"{P}/1h_assessment/quiz_a.txt", f"{P}/1h_assessment/quiz_b.txt")


@pytest.mark.item(C, "1h", "assessment", files=[f"{P}/1h_assessment/case_a.txt"], retake=[f"{P}/1h_assessment/case_b.txt"])
def test_1h_case(note):
    either(note, check_assessment, f"{P}/1h_assessment/case_a.txt", f"{P}/1h_assessment/case_b.txt")
