"""course0-computerFoundations: each lesson's answers.txt is compared with the reference (helpers.check_answers)."""
import pytest

from helpers import check_answers

C = "course0-computerFoundations"
P = "courses/course0-computerFoundations"


@pytest.mark.item(C, "0a", "operating systems", files=[f"{P}/0a_operating_system/answers.txt"])
def test_0a_answers(note):
    note(f"{check_answers(f'{P}/0a_operating_system/answers.txt')} answers correct")


@pytest.mark.item(C, "0b", "files, folders and extensions", files=[f"{P}/0b_files_and_extensions/answers.txt"])
def test_0b_answers(note):
    note(f"{check_answers(f'{P}/0b_files_and_extensions/answers.txt')} answers correct")


@pytest.mark.item(C, "0c", "local and remote, downloading and installing", files=[f"{P}/0c_local_and_remote/answers.txt"])
def test_0c_answers(note):
    note(f"{check_answers(f'{P}/0c_local_and_remote/answers.txt')} answers correct")


@pytest.mark.item(C, "0d", "processes", files=[f"{P}/0d_processes/answers.txt"])
def test_0d_answers(note):
    note(f"{check_answers(f'{P}/0d_processes/answers.txt')} answers correct")


@pytest.mark.item(C, "0e", "users and administrators", files=[f"{P}/0e_users_and_admin/answers.txt"])
def test_0e_answers(note):
    note(f"{check_answers(f'{P}/0e_users_and_admin/answers.txt')} answers correct")


@pytest.mark.item(C, "0f", "reading error messages", files=[f"{P}/0f_reading_errors/answers.txt"])
def test_0f_answers(note):
    note(f"{check_answers(f'{P}/0f_reading_errors/answers.txt')} answers correct")
