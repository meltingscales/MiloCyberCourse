"""course3-securityFoundations: each lesson's answers.txt is compared with the reference (helpers.check_answers)."""
import pytest

from helpers import check_answers, check_assessment, either

C = "course3-securityFoundations"
P = f"courses/{C}"


@pytest.mark.item(C, "3a", "what security protects", files=[f"{P}/3a_what_we_protect/answers.txt"])
def test_3a_answers(note):
    note(f"{check_answers(f'{P}/3a_what_we_protect/answers.txt')} answers correct")


@pytest.mark.item(C, "3b", "threats and risk", files=[f"{P}/3b_risk/answers.txt"])
def test_3b_answers(note):
    note(f"{check_answers(f'{P}/3b_risk/answers.txt')} answers correct")


@pytest.mark.item(C, "3o", "who attacks, and why", files=[f"{P}/3o_who_attacks/answers.txt"])
def test_3o_answers(note):
    note(f"{check_answers(f'{P}/3o_who_attacks/answers.txt')} answers correct")


@pytest.mark.item(C, "3c", "controls, attack surface", files=[f"{P}/3c_controls/answers.txt"])
def test_3c_answers(note):
    note(f"{check_answers(f'{P}/3c_controls/answers.txt')} answers correct")


@pytest.mark.item(C, "3d", "least privilege, layers", files=[f"{P}/3d_layers/answers.txt"])
def test_3d_answers(note):
    note(f"{check_answers(f'{P}/3d_layers/answers.txt')} answers correct")


@pytest.mark.item(C, "3e", "authn and authz", files=[f"{P}/3e_who_are_you/answers.txt"])
def test_3e_answers(note):
    note(f"{check_answers(f'{P}/3e_who_are_you/answers.txt')} answers correct")


@pytest.mark.item(C, "3f", "encode, hash, encrypt", files=[f"{P}/3f_encode_hash_encrypt/answers.txt"])
def test_3f_answers(note):
    note(f"{check_answers(f'{P}/3f_encode_hash_encrypt/answers.txt')} answers correct")


@pytest.mark.item(C, "3g", "passwords and MFA", files=[f"{P}/3g_passwords/answers.txt"])
def test_3g_answers(note):
    note(f"{check_answers(f'{P}/3g_passwords/answers.txt')} answers correct")


@pytest.mark.item(C, "3h", "phishing", files=[f"{P}/3h_phishing/answers.txt"])
def test_3h_answers(note):
    note(f"{check_answers(f'{P}/3h_phishing/answers.txt')} answers correct")


@pytest.mark.item(C, "3i", "updates and backups", files=[f"{P}/3i_patches_and_backups/answers.txt"])
def test_3i_answers(note):
    note(f"{check_answers(f'{P}/3i_patches_and_backups/answers.txt')} answers correct")


@pytest.mark.item(C, "3j", "logs", files=[f"{P}/3j_logs/answers.txt"])
def test_3j_answers(note):
    note(f"{check_answers(f'{P}/3j_logs/answers.txt')} answers correct")


@pytest.mark.item(C, "3k", "incident response", files=[f"{P}/3k_incident_response/answers.txt"])
def test_3k_answers(note):
    note(f"{check_answers(f'{P}/3k_incident_response/answers.txt')} answers correct")


@pytest.mark.item(C, "3l", "the law and the rules", files=[f"{P}/3l_law_and_ethics/answers.txt"])
def test_3l_answers(note):
    note(f"{check_answers(f'{P}/3l_law_and_ethics/answers.txt')} answers correct")


@pytest.mark.item(C, "3m", "project: security review", files=[f"{P}/3m_security_review/answers.txt"])
def test_3m_answers(note):
    note(f"{check_answers(f'{P}/3m_security_review/answers.txt')} answers correct")


@pytest.mark.item(C, "3n", "assessment", files=[f"{P}/3n_assessment/quiz_a.txt"], retake=[f"{P}/3n_assessment/quiz_b.txt"])
def test_3n_quiz(note):
    either(note, check_assessment, f"{P}/3n_assessment/quiz_a.txt", f"{P}/3n_assessment/quiz_b.txt")


@pytest.mark.item(C, "3n", "assessment", files=[f"{P}/3n_assessment/case_a.txt"], retake=[f"{P}/3n_assessment/case_b.txt"])
def test_3n_case(note):
    either(note, check_assessment, f"{P}/3n_assessment/case_a.txt", f"{P}/3n_assessment/case_b.txt")
