"""course7-practicalSecurity: each lesson's answers.txt is compared with the reference (helpers.check_answers)."""
import pytest

from helpers import check_answers, check_assessment, either

C = "course7-practicalSecurity"
P = f"courses/{C}"


@pytest.mark.item(C, "7a", "suspicious links", files=[f"{P}/7a_links/answers.txt"])
def test_7a_answers(note):
    note(f"{check_answers(f'{P}/7a_links/answers.txt')} answers correct")


@pytest.mark.item(C, "7b", "email headers", files=[f"{P}/7b_email_headers/answers.txt"])
def test_7b_answers(note):
    note(f"{check_answers(f'{P}/7b_email_headers/answers.txt')} answers correct")


@pytest.mark.item(C, "7c", "password strength", files=[f"{P}/7c_passwords/answers.txt"])
def test_7c_answers(note):
    note(f"{check_answers(f'{P}/7c_passwords/answers.txt')} answers correct")


@pytest.mark.item(C, "7d", "certificates", files=[f"{P}/7d_certificates/answers.txt"])
def test_7d_answers(note):
    note(f"{check_answers(f'{P}/7d_certificates/answers.txt')} answers correct")


@pytest.mark.item(C, "7e", "file changes, hashes", files=[f"{P}/7e_did_it_change/answers.txt"])
def test_7e_answers(note):
    note(f"{check_answers(f'{P}/7e_did_it_change/answers.txt')} answers correct")


@pytest.mark.item(C, "7f", "permissions", files=[f"{P}/7f_permissions/answers.txt"])
def test_7f_answers(note):
    note(f"{check_answers(f'{P}/7f_permissions/answers.txt')} answers correct")


@pytest.mark.item(C, "7g", "a week of logins", files=[f"{P}/7g_login_log/answers.txt"])
def test_7g_answers(note):
    note(f"{check_answers(f'{P}/7g_login_log/answers.txt')} answers correct")


@pytest.mark.item(C, "7h", "DNS and HTTP", files=[f"{P}/7h_dns_and_http/answers.txt"])
def test_7h_answers(note):
    note(f"{check_answers(f'{P}/7h_dns_and_http/answers.txt')} answers correct")


@pytest.mark.item(C, "7i", "updates, CVE", files=[f"{P}/7i_updates/answers.txt"])
def test_7i_answers(note):
    note(f"{check_answers(f'{P}/7i_updates/answers.txt')} answers correct")


@pytest.mark.item(C, "7j", "one timeline", files=[f"{P}/7j_timeline/answers.txt"])
def test_7j_answers(note):
    note(f"{check_answers(f'{P}/7j_timeline/answers.txt')} answers correct")


@pytest.mark.item(C, "7k", "project: a whole case", files=[f"{P}/7k_project/answers.txt"])
def test_7k_answers(note):
    note(f"{check_answers(f'{P}/7k_project/answers.txt')} answers correct")


@pytest.mark.item(C, "7l", "assessment", files=[f"{P}/7l_assessment/case_a.txt"], retake=[f"{P}/7l_assessment/case_b.txt"])
def test_7l_case(note):
    either(note, check_assessment, f"{P}/7l_assessment/case_a.txt", f"{P}/7l_assessment/case_b.txt")


@pytest.mark.item(C, "7l", "assessment", files=[f"{P}/7l_assessment/quiz_a.txt"], retake=[f"{P}/7l_assessment/quiz_b.txt"])
def test_7l_quiz(note):
    either(note, check_assessment, f"{P}/7l_assessment/quiz_a.txt", f"{P}/7l_assessment/quiz_b.txt")
