"""course8-linux: answers.txt files.

The exercises happen in the learner's Linux, so the grader can't see them: the course's linux_lab.py checks them there and gives a
code for answers.txt. tests/test_linux_lab.py checks that program.
"""
import pytest

from helpers import check_answers, check_assessment, either

C = "course8-linux"
P = f"courses/{C}"


@pytest.mark.item(C, "8a", "Linux on your PC", files=[f"{P}/8a_first_steps/answers.txt"])
def test_8a_answers(note):
    note(f"{check_answers(f'{P}/8a_first_steps/answers.txt')} answers correct")


@pytest.mark.item(C, "8b", "finding your way", files=[f"{P}/8b_file_system/answers.txt"])
def test_8b_answers(note):
    note(f"{check_answers(f'{P}/8b_file_system/answers.txt')} answers correct")


@pytest.mark.item(C, "8c", "pipes", files=[f"{P}/8c_pipes/answers.txt"])
def test_8c_answers(note):
    note(f"{check_answers(f'{P}/8c_pipes/answers.txt')} answers correct")


@pytest.mark.item(C, "8d", "permissions", files=[f"{P}/8d_permissions/answers.txt"])
def test_8d_answers(note):
    note(f"{check_answers(f'{P}/8d_permissions/answers.txt')} answers correct")


@pytest.mark.item(C, "8e", "users, groups and sudo", files=[f"{P}/8e_users_and_sudo/answers.txt"])
def test_8e_answers(note):
    note(f"{check_answers(f'{P}/8e_users_and_sudo/answers.txt')} answers correct")


@pytest.mark.item(C, "8f", "installing programs", files=[f"{P}/8f_packages/answers.txt"])
def test_8f_answers(note):
    note(f"{check_answers(f'{P}/8f_packages/answers.txt')} answers correct")


@pytest.mark.item(C, "8g", "processes", files=[f"{P}/8g_processes/answers.txt"])
def test_8g_answers(note):
    note(f"{check_answers(f'{P}/8g_processes/answers.txt')} answers correct")


@pytest.mark.item(C, "8h", "variables and a script", files=[f"{P}/8h_variables_and_scripts/answers.txt"])
def test_8h_answers(note):
    note(f"{check_answers(f'{P}/8h_variables_and_scripts/answers.txt')} answers correct")


@pytest.mark.item(C, "8i", "services and ports", files=[f"{P}/8i_services/answers.txt"])
def test_8i_answers(note):
    note(f"{check_answers(f'{P}/8i_services/answers.txt')} answers correct")


@pytest.mark.item(C, "8j", "scheduled tasks", files=[f"{P}/8j_scheduled_tasks/answers.txt"])
def test_8j_answers(note):
    note(f"{check_answers(f'{P}/8j_scheduled_tasks/answers.txt')} answers correct")


@pytest.mark.item(C, "8k", "reading a server's logs", files=[f"{P}/8k_logs/answers.txt"])
def test_8k_answers(note):
    note(f"{check_answers(f'{P}/8k_logs/answers.txt')} answers correct")


@pytest.mark.item(C, "8l", "your own SSH server", files=[f"{P}/8l_ssh_server/answers.txt"])
def test_8l_answers(note):
    note(f"{check_answers(f'{P}/8l_ssh_server/answers.txt')} answers correct")


@pytest.mark.item(C, "8m", "making a server safer", files=[f"{P}/8m_hardening/answers.txt"])
def test_8m_answers(note):
    note(f"{check_answers(f'{P}/8m_hardening/answers.txt')} answers correct")


@pytest.mark.item(C, "8n", "project: a break-in", files=[f"{P}/8n_project/answers.txt"])
def test_8n_answers(note):
    note(f"{check_answers(f'{P}/8n_project/answers.txt')} answers correct")


@pytest.mark.item(C, "8o", "assessment", files=[f"{P}/8o_assessment/quiz_a.txt"], retake=[f"{P}/8o_assessment/quiz_b.txt"])
def test_8o_quiz(note):
    either(note, check_assessment, f"{P}/8o_assessment/quiz_a.txt", f"{P}/8o_assessment/quiz_b.txt")


@pytest.mark.item(C, "8o", "assessment", files=[f"{P}/8o_assessment/case_a.txt"], retake=[f"{P}/8o_assessment/case_b.txt"])
def test_8o_case(note):
    either(note, check_assessment, f"{P}/8o_assessment/case_a.txt", f"{P}/8o_assessment/case_b.txt")
