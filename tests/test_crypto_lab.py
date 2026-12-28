"""course3's crypto lab (lessons 3f and 3g) does what the lessons say."""
import hashlib
import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parent.parent / "courses/course3-securityFoundations"
spec = importlib.util.spec_from_file_location("crypto_lab", FOLDER / "crypto_lab.py")
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)


def run(*args, code=0):
    result = subprocess.run([sys.executable, FOLDER / "crypto_lab.py", *args], capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == code and not result.stderr, result.stdout + result.stderr
    return result.stdout


@pytest.mark.parametrize("text", ["hello", "", "héllo wörld ☂", "x" * 100])
def test_there_and_back(text):
    assert lab.decode(lab.encode(text)) == text
    assert lab.decrypt(lab.encrypt(text, "bluebird"), "bluebird") == text


def test_the_examples_in_the_lesson():
    page = (FOLDER / "3f_encode_hash_encrypt/README.md").read_text(encoding="utf-8")
    assert lab.encode("hello") in page and lab.fingerprint("hello")[:8] in page


def test_wrong_input_is_explained():
    code = lab.encrypt("hello", "bluebird")
    for wrong in (lambda: lab.decrypt(code, "redbird"), lambda: lab.decrypt(code[:-2], "bluebird"), lambda: lab.decrypt("PASTE", "x"), lambda: lab.decode("héé!")):
        with pytest.raises(lab.LabError):
            wrong()
    assert "Wrong key" in run("decrypt", code, "redbird", code=1)
    assert "needs 1 value(s)" in run("hash", "two", "words", code=1)


def test_same_password_different_salt():
    assert lab.store("football", b"salt one") != lab.store("football", b"salt two")
    assert "person 2" in run("store", "football")


def test_guess_finds_four_of_five():
    out = run("guess")
    assert out.count("password: ") == 4 and "not found" in out


def test_exactly_one_report_was_changed():
    """On the bytes, so this also fails if a checkout changes the line endings."""
    folder = FOLDER / "3f_encode_hash_encrypt"
    published = (folder / "published.txt").read_text(encoding="utf-8").lower()
    changed = [n for n in "abc" if hashlib.sha256((folder / f"report-{n}.txt").read_bytes()).hexdigest() not in published]
    assert changed == ["c"]
