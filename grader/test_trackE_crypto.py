"""trackE-crypto, the by-hand part: each lesson's answers are compared with the reference (helpers.check_answers)."""
import pytest

from helpers import check_answers, check_assessment, either

C = "trackE-crypto"
P = f"courses/{C}"


@pytest.mark.item(C, "E1", "clocks and powers", files=[f"{P}/E1_clock/answers.txt"])
def test_E1_answers(note):
    note(f"{check_answers(f'{P}/E1_clock/answers.txt')} answers correct")


@pytest.mark.item(C, "E2", "Caesar, and breaking it", files=[f"{P}/E2_caesar/answers.txt"])
def test_E2_answers(note):
    note(f"{check_answers(f'{P}/E2_caesar/answers.txt')} answers correct")


@pytest.mark.item(C, "E3", "bits and XOR", files=[f"{P}/E3_xor/answers.txt"])
def test_E3_answers(note):
    note(f"{check_answers(f'{P}/E3_xor/answers.txt')} answers correct")


@pytest.mark.item(C, "E4", "Diffie-Hellman", files=[f"{P}/E4_diffie_hellman/answers.txt"])
def test_E4_answers(note):
    note(f"{check_answers(f'{P}/E4_diffie_hellman/answers.txt')} answers correct")


@pytest.mark.item(C, "E5", "RSA: make keys", files=[f"{P}/E5_rsa_keys/answers.txt"])
def test_E5_answers(note):
    note(f"{check_answers(f'{P}/E5_rsa_keys/answers.txt')} answers correct")


@pytest.mark.item(C, "E6", "RSA: use and break", files=[f"{P}/E6_rsa_use_and_break/answers.txt"])
def test_E6_answers(note):
    note(f"{check_answers(f'{P}/E6_rsa_use_and_break/answers.txt')} answers correct")


@pytest.mark.item(C, "E7", "shuffles, round keys", files=[f"{P}/E7_shuffles_and_keys/answers.txt"])
def test_E7_answers(note):
    note(f"{check_answers(f'{P}/E7_shuffles_and_keys/answers.txt')} answers correct")


@pytest.mark.item(C, "E8", "two rounds by hand", files=[f"{P}/E8_two_rounds/worksheet.txt"])
def test_E8_worksheet(note):
    note(f"{check_answers(f'{P}/E8_two_rounds/worksheet.txt')} answers correct")


@pytest.mark.item(C, "E9", "why DES died", files=[f"{P}/E9_why_des_died/answers.txt"])
def test_E9_answers(note):
    note(f"{check_answers(f'{P}/E9_why_des_died/answers.txt')} answers correct")


@pytest.mark.item(C, "E10", "blocks and patterns", files=[f"{P}/E10_blocks_and_patterns/answers.txt"])
def test_E10_answers(note):
    note(f"{check_answers(f'{P}/E10_blocks_and_patterns/answers.txt')} answers correct")


@pytest.mark.item(C, "E11", "assessment", files=[f"{P}/E11_assessment/calc_a.txt"], retake=[f"{P}/E11_assessment/calc_b.txt"])
def test_E11_calc(note):
    either(note, check_assessment, f"{P}/E11_assessment/calc_a.txt", f"{P}/E11_assessment/calc_b.txt")


@pytest.mark.item(C, "E11", "assessment", files=[f"{P}/E11_assessment/quiz_a.txt"], retake=[f"{P}/E11_assessment/quiz_b.txt"])
def test_E11_quiz(note):
    either(note, check_assessment, f"{P}/E11_assessment/quiz_a.txt", f"{P}/E11_assessment/quiz_b.txt")
