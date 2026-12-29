"""trackE's Python part: aes_block.py calculates real AES, toolbox.py is right, and the demos print what the lessons promise."""
import os
import random
import re
import subprocess
import sys
from pathlib import Path

import pytest

from more_examples import without_more_examples

TRACK = Path(__file__).resolve().parent.parent / "courses/trackE-crypto"
sys.path.insert(0, str(TRACK))
import aes_block  # noqa: E402
import toolbox  # noqa: E402

LESSONS = sorted(folder.name for folder in TRACK.iterdir() if (folder / "demo.py").exists())
h = bytes.fromhex


def demo(folder):
    proc = subprocess.run([sys.executable, "demo.py"], cwd=TRACK / folder, capture_output=True, text=True, encoding="utf-8", timeout=60,
                          env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    assert proc.returncode == 0, proc.stderr
    return proc.stdout.splitlines()


# ---------- AES, against the official examples ----------
KEY = h("2b7e151628aed2a6abf7158809cf4f3c")           # used in all three
PLAIN = h("6bc1bee22e409f96e93d7e117393172a" "ae2d8a571e03ac9c9eb76fac45af8e51" "30c81c46a35ce411e5fbc1191a0a52ef" "f69f2445df4f9b17ad2b417be66c3710")


def test_fips_197_appendix_b():
    block, encrypted = h("3243f6a8885a308d313198a2e0370734"), h("3925841d02dc09fbdc118597196a0b32")
    assert aes_block.encrypt_block(block, KEY) == encrypted
    assert aes_block.decrypt_block(encrypted, KEY) == block


def test_sp_800_38a_ecb():
    """NIST SP 800-38A, F.1.1 and F.1.2 (ECB-AES128)."""
    encrypted = h("3ad77bb40d7a3660a89ecaf32466ef97" "f5d3d58503b9699de785895a96fdbaaf" "43b1cd7f598ece23881b00e3ed030688" "7b0c785e27e8ad3f8223207104725dd4")
    assert toolbox.ecb_encrypt(PLAIN, KEY) == encrypted
    assert toolbox.ecb_decrypt(encrypted, KEY) == PLAIN


def test_sp_800_38a_cbc():
    """NIST SP 800-38A, F.2.1 (CBC-AES128). The standard's example has no padding, so ours has one block more."""
    encrypted = h("7649abac8119b246cee98e9b12e9197d" "5086cb9b507219ee95db113a917678b2" "73bed6b8e3c1743b7116e69e22229516" "3ff1caa1681fac09120eca307586e1a7")
    result = toolbox.cbc_encrypt(PLAIN, KEY, bytes(range(16)))
    assert result[:64] == encrypted and len(result) == 80
    assert toolbox.cbc_decrypt(result, KEY, bytes(range(16))) == PLAIN


def test_the_s_box_is_the_one_from_the_definition():
    """Each entry is the inverse of its number, and then a fixed mix of bits (FIPS 197, 5.1.1)."""
    for number in range(256):
        inverse = next((n for n in range(256) if aes_block.times(number, n) == 1), 0)
        mixed = 0x63
        for turn in range(5):
            mixed ^= (inverse << turn | inverse >> (8 - turn)) & 0xFF
        assert aes_block.SBOX[number] == mixed


def test_wrong_sizes_are_explained():
    with pytest.raises(ValueError, match="this one has 15"):
        aes_block.encrypt_block(b"a" * 15, KEY)
    with pytest.raises(ValueError, match="this key has 3 bytes"):
        aes_block.decrypt_block(b"a" * 16, b"abc")


# ---------- the toolbox ----------
def test_there_and_back():
    rng = random.Random(1)
    for size in range(50):
        data, key, start = rng.randbytes(size), rng.randbytes(16), rng.randbytes(16)
        assert toolbox.unpad(toolbox.pad(data)) == data
        assert toolbox.cbc_decrypt(toolbox.cbc_encrypt(data, key, start), key, start) == data
        assert toolbox.xor(toolbox.xor(data, key), key) == data


def test_wrong_padding():
    for data in (b"", b"abc", b"a" * 14 + b"\x03\x02", b"a" * 15 + b"\x00", b"a" * 14 + b"\x11\x11"):
        with pytest.raises(ValueError):
            toolbox.unpad(data)


def test_one_byte_key():
    text = b"Every page of this course is written for people who start from zero."
    assert toolbox.break_one_byte(toolbox.xor(text, b"\xc4")) == (0xC4, text)


# ---------- the pages ----------
@pytest.mark.parametrize("folder", LESSONS)
def test_the_page_shows_what_the_demo_prints(folder):
    """Every line in a ```text block is a line of the demo's output, except what the page says is different each time."""
    printed = [line.rstrip() for line in demo(folder)]
    page = without_more_examples((TRACK / folder / "README.md").read_text(encoding="utf-8"))
    promised = [line.rstrip() for block in re.findall(r"^```text\n(.*?)^```", page, re.S | re.M) for line in block.splitlines()]
    assert promised
    random_part = {"E18_ecb_byte_by_byte": r"first block: \w+", "E20_tls": r"cipher: \w+"}.get(folder)
    if random_part:
        printed, promised = ([re.sub(random_part, "?", line) for line in lines] for lines in (printed, promised))
    assert [line for line in promised if line not in printed] == []


def test_the_same_blocks_look_the_same_in_e18():
    blocks = {line.split()[0]: line.split()[-1] for line in demo("E18_ecb_byte_by_byte") if "first block" in line}
    assert blocks["A" * 15] == blocks["A" * 15 + "K"] and len(set(blocks.values())) == len(blocks) - 1


def test_the_tree_is_still_there_in_e16():
    lines = demo("E16_aes_blocks")
    assert "xxxxxxxooxxxxxxx" in lines and lines[-1] == "different blocks: 2"


def test_the_start_value_changes_everything_in_e17():
    first, second = demo("E17_padding_and_cbc")[-2:]
    assert first.split("first block")[1] != second.split("first block")[1]


def test_the_seal_changes_in_e19():
    first, second = demo("E19_flipping_bits")[-2:]
    assert first.split(":")[1] != second.split(":")[1]


def test_the_practice_certificates_say_that_they_are_public():
    files = list((TRACK / "E20_tls/certs").glob("*.pem"))
    assert len(files) == 6
    for file in files:
        assert "public ON PURPOSE" in file.read_text(encoding="utf-8"), file.name
