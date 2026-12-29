"""course2-networks: each lesson's answers.txt is compared with the reference (helpers.check_answers)."""
import pytest

from helpers import check_answers, check_assessment, either

C = "course2-networks"
P = f"courses/{C}"


@pytest.mark.item(C, "2a", "what a network is", files=[f"{P}/2a_what_is_a_network/answers.txt"])
def test_2a_answers(note):
    note(f"{check_answers(f'{P}/2a_what_is_a_network/answers.txt')} answers correct")


@pytest.mark.item(C, "2b", "IP addresses", files=[f"{P}/2b_ip_addresses/answers.txt"])
def test_2b_answers(note):
    note(f"{check_answers(f'{P}/2b_ip_addresses/answers.txt')} answers correct")


@pytest.mark.item(C, "2c", "the same network or not", files=[f"{P}/2c_same_network/answers.txt"])
def test_2c_answers(note):
    note(f"{check_answers(f'{P}/2c_same_network/answers.txt')} answers correct")


@pytest.mark.item(C, "2d", "DNS", files=[f"{P}/2d_dns/answers.txt"])
def test_2d_answers(note):
    note(f"{check_answers(f'{P}/2d_dns/answers.txt')} answers correct")


@pytest.mark.item(C, "2e", "ports, TCP and UDP", files=[f"{P}/2e_ports/answers.txt"])
def test_2e_answers(note):
    note(f"{check_answers(f'{P}/2e_ports/answers.txt')} answers correct")


@pytest.mark.item(C, "2f", "HTTP", files=[f"{P}/2f_http/answers.txt"])
def test_2f_answers(note):
    note(f"{check_answers(f'{P}/2f_http/answers.txt')} answers correct")


@pytest.mark.item(C, "2g", "HTTPS and certificates", files=[f"{P}/2g_https/answers.txt"])
def test_2g_answers(note):
    note(f"{check_answers(f'{P}/2g_https/answers.txt')} answers correct")


@pytest.mark.item(C, "2h", "firewalls", files=[f"{P}/2h_firewalls/answers.txt"])
def test_2h_answers(note):
    note(f"{check_answers(f'{P}/2h_firewalls/answers.txt')} answers correct")


@pytest.mark.item(C, "2l", "Wi-Fi", files=[f"{P}/2l_wifi/answers.txt"])
def test_2l_answers(note):
    note(f"{check_answers(f'{P}/2l_wifi/answers.txt')} answers correct")


@pytest.mark.item(C, "2m", "cutting a network", files=[f"{P}/2m_subnets/answers.txt"])
def test_2m_answers(note):
    note(f"{check_answers(f'{P}/2m_subnets/answers.txt')} answers correct")


@pytest.mark.item(C, "2i", "opening a website", files=[f"{P}/2i_open_a_website/answers.txt"])
def test_2i_answers(note):
    note(f"{check_answers(f'{P}/2i_open_a_website/answers.txt')} answers correct")


@pytest.mark.item(C, "2j", "project: network diagnosis", files=[f"{P}/2j_diagnosis/answers.txt"])
def test_2j_answers(note):
    note(f"{check_answers(f'{P}/2j_diagnosis/answers.txt')} answers correct")


@pytest.mark.item(C, "2k", "assessment", files=[f"{P}/2k_assessment/quiz_a.txt"], retake=[f"{P}/2k_assessment/quiz_b.txt"])
def test_2k_quiz(note):
    either(note, check_assessment, f"{P}/2k_assessment/quiz_a.txt", f"{P}/2k_assessment/quiz_b.txt")


@pytest.mark.item(C, "2k", "assessment", files=[f"{P}/2k_assessment/case_a.txt"], retake=[f"{P}/2k_assessment/case_b.txt"])
def test_2k_case(note):
    either(note, check_assessment, f"{P}/2k_assessment/case_a.txt", f"{P}/2k_assessment/case_b.txt")
