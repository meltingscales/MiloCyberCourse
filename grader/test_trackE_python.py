"""trackE's Python part, E12 to E21. (The by-hand part is in test_trackE_crypto.py.)"""
import base64
import hashlib
import hmac
import random
import sys

import pytest

from helpers import check_answers, check_assessment, either, has_fillmein, learner, load_module, reference

C = "trackE-crypto"
P = "courses/trackE-crypto"
E12 = f"{P}/E12_bytes/exercise.py"
E13 = f"{P}/E13_xor_in_python/exercise.py"
E14 = f"{P}/E14_break_one_byte/exercise.py"
E15 = f"{P}/E15_break_repeating_key/exercise.py"
E16 = f"{P}/E16_aes_blocks/exercise.py"
E17 = f"{P}/E17_padding_and_cbc/exercise.py"
E18 = f"{P}/E18_ecb_byte_by_byte/exercise.py"
E19 = f"{P}/E19_flipping_bits/exercise.py"
E20 = f"{P}/E20_tls/exercise.py"
E21 = f"{P}/E21_assessment"

SHARED = ("aes_block", "toolbox", "badge", "door", "practice_tls")   # modules that the exercises import from their own folder, or the one above
TEXT = (b"The library opens at ten on weekdays. If the door is still closed, ring the bell twice and wait a moment. "
        b"Children may borrow six books, and grown-ups as many as they can carry home without a car. "
        b"The reading room on the second floor has the best light, but the chairs by the window are nearly always taken. ")


@pytest.fixture
def load():
    """load(path): import a program as Python does when you start it: its own folder comes first, and its modules are fresh."""
    path_before = list(sys.path)

    def forget():
        sys.path[:] = path_before
        for name in SHARED:
            sys.modules.pop(name, None)

    def load_one(path):
        forget()
        sys.path.insert(0, str(path.parent))
        return load_module(path)

    yield load_one
    forget()


@pytest.fixture
def toolbox(load):
    return load(reference(f"{P}/toolbox.py"))


def show(value, longest=90):
    text = repr(value)
    return text if len(text) <= longest else text[:longest] + "..."


def call(function, *args):
    """What the function gives back. An error becomes a message that names the call, except for a missing piece (that's TODO)."""
    shown = f"{function.__name__}({', '.join(show(a, 50) for a in args)})"
    try:
        return function(*args), shown
    except NotImplementedError:
        raise
    except Exception as error:  # noqa: BLE001 - any mistake of the learner's code
        raise AssertionError(f"{shown} stopped with {type(error).__name__}: {error}") from None


def same(function, expected, *args, hint=""):
    got, shown = call(function, *args)
    kind = f" (that's {type(got).__name__}, not {type(expected).__name__})" if type(got) is not type(expected) else ""
    assert got == expected and not kind, f"{shown} should give {show(expected)}, got {show(got)}{kind}" + (f". {hint}" if hint else "")


def raises(function, *args, why):
    shown = f"{function.__name__}({', '.join(show(a, 60) for a in args)})"
    try:
        got = function(*args)
    except NotImplementedError:
        raise
    except ValueError:
        return
    except Exception as error:  # noqa: BLE001
        raise AssertionError(f"{shown} should raise a ValueError ({why}), but it stopped with {type(error).__name__}: {error}") from None
    raise AssertionError(f"{shown} should raise a ValueError ({why}), but it gave back {show(got)}")


# ---------- quick quizzes ----------
LESSONS = ["E12_bytes", "E13_xor_in_python", "E14_break_one_byte", "E15_break_repeating_key", "E16_aes_blocks", "E17_padding_and_cbc",
           "E18_ecb_byte_by_byte", "E19_flipping_bits", "E20_tls"]


@pytest.mark.parametrize("rel", [
    pytest.param(f"{P}/{lesson}/quiz.txt", id=lesson[:3], marks=pytest.mark.item(C, f"{lesson[:3]}", "quick quiz", files=[f"{P}/{lesson}/quiz.txt"]))
    for lesson in LESSONS])
def test_quiz(note, rel):
    note(f"{check_answers(rel)} answers correct")


# ---------- E12 ----------
@pytest.mark.item(C, "E12", "bytes, hex, Base64", files=[E12])
def test_E12_bytes(load):
    ref, mine = load(reference(E12)), load(learner(E12))
    for text in ("Hi", "né", "", "Zürich 8001", "price: 5 €"):
        same(mine.numbers_of, ref.numbers_of(text), text, hint="Is it UTF-8, and one number for each byte?")
    for hex_text in ("486579", "48 65 79", "", "00ff10", "fbefbe", "c3a9"):
        same(mine.hex_to_base64, ref.hex_to_base64(hex_text), hex_text)
    for text in ("Hey", "", "a", "ab", "Grüße, 3 €", "two\nlines"):
        same(mine.open_base64, text, base64.b64encode(text.encode("utf-8")).decode("ascii"))


# ---------- E13 ----------
@pytest.mark.item(C, "E13", "XOR, repeating key, find the key", files=[E13])
def test_E13_xor(load):
    ref, mine = load(reference(E13)), load(learner(E13))
    for a, b in ((b"cat", b"dog"), (b"", b""), (b"\x00\xff\x0f", b"\xff\xff\x01"), (b"same", b"same")):
        same(mine.xor_bytes, ref.xor_bytes(a, b), a, b)
    for data, key in ((b"HELLO", b"ab"), (b"HELLO", b"a"), (b"Hi", b"a longer key"), (b"", b"key"), (TEXT, b"\x01\x80\xfe"), (b"abcabc", b"abc")):
        same(mine.repeat_key, ref.repeat_key(data, key), data, key)
    for key, start in ((b"ab", b"HELL"), (b"tractor", b"The library"), (b"z", b"The"), (b"exactly", TEXT[:7])):
        data = ref.repeat_key(TEXT if TEXT.startswith(start) else start + TEXT, key)
        same(mine.find_key, key, data, start, len(key), hint="The key has key_length bytes, no more and no less.")


# ---------- E14 ----------
@pytest.mark.item(C, "E14", "score, all 256 keys, the one message", files=[E14])
def test_E14_one_byte(load):
    ref, mine = load(reference(E14)), load(learner(E14))
    for data in (b"hi there", b"HI!", bytes([110, 111, 0, 255]), b"", b"two\nlines", bytes([31, 32, 126, 127]), b"KQZ 7,.", b"\r\t"):
        same(mine.score, ref.score(data), data, hint="Go through the table once more: below 32 or above 126, but not 10.")
    for data, key in ((TEXT[:60], 7), (TEXT[60:110], 200), (b"nobody waters the plants on monday", 0), (TEXT[100:150], 255), (b"\xff\xfe\xfd", 0)):
        secret = ref.xor_one(data, key)
        same(mine.break_one_byte, ref.break_one_byte(secret), secret, hint="Two values: the key (a number), and the text (bytes).")
    rng = random.Random(14)
    for place in (0, 6, 11):
        lines = [rng.randbytes(40) for _ in range(12)]
        lines[place] = ref.xor_one(TEXT[place:place + 40], 90 + place)
        got, _ = call(mine.find_message, lines)
        assert got == (place + 1, TEXT[place:place + 40]), \
            f"find_message, with the message in line {place + 1} of 12: expected {show((place + 1, TEXT[place:place + 40]))}, got {show(got)}"


# ---------- E15 ----------
@pytest.mark.item(C, "E15", "break a repeating key", files=[E15])
def test_E15_repeating_key(load, toolbox):
    xor = toolbox.xor
    ref, mine = load(reference(E15)), load(learner(E15))
    for a, b in ((b"banana", b"bandit"), (b"cat", b"dog"), (b"", b""), (b"same", b"same"), (b"abab", b"baba")):
        same(mine.count_equal, ref.count_equal(a, b), a, b)
    few = b"abcdxbqda"             # moved by 4: 2 of 5 are equal, moved by 8: 1 of 1
    same(mine.guess_length, ref.guess_length(few, 8), few, 8, hint="Compare the share of equal places (1 of 1 is more than 2 of 5), not the number.")
    for key, longest in ((b"orange7", 12), (b"Quiet-Hill", 12), (b"mug", 5), (b"cat-and-dog9", 12)):
        data = xor(TEXT, key)
        assert ref.guess_length(data, longest) == len(key)
        same(mine.guess_length, len(key), data, longest, hint="Compare the share of equal places, not the number, and don't forget the last length.")
        got, _ = call(mine.break_repeating_key, data, longest)
        assert got == (key, TEXT), f"break_repeating_key, for a text with the key {key}: expected the key and the text (both bytes), got {show(got)}"


# ---------- E16 ----------
@pytest.mark.item(C, "E16", "ECB: decrypt it, spot it", files=[E16])
def test_E16_ecb(load, toolbox):
    rng = random.Random(16)
    ref, mine = load(reference(E16)), load(learner(E16))
    for size in (16, 0, 48, 160):
        key, text = rng.randbytes(16), (TEXT * 2)[:size]
        same(mine.ecb_decrypt, text, toolbox.ecb_encrypt(text, key), key)
    a, b, c = (rng.randbytes(16) for _ in range(3))
    for data in (a + b + a + c + a, a + b + c, a, b"", a * 4, a + a[1:] + a[:1], a + b + b + a, b"x" * 8 + a + a):
        same(mine.count_repeats, ref.count_repeats(data), data, hint="Only whole blocks count: bytes 0 to 15, 16 to 31, and so on.")
    for messages in ([a + b, a + c, b + c + b, a + a], [a + a, b], [a, b, c], []):
        same(mine.find_ecb, ref.find_ecb(messages), messages, hint="The first message is number 1, and None means that there is none.")


# ---------- E17 ----------
@pytest.mark.item(C, "E17", "padding, CBC", files=[E17])
def test_E17_cbc(load, toolbox):
    rng = random.Random(17)
    load(reference(E17))
    mine = load(learner(E17))
    for size in (11, 16, 0, 1, 15, 17, 32):
        same(mine.pad, toolbox.pad(TEXT[:size]), TEXT[:size], hint="Every message gets padding, also when it has 16 bytes.")
        same(mine.unpad, TEXT[:size], toolbox.pad(TEXT[:size]))
    same(mine.unpad, b"\x05" * 11, b"\x05" * 16)
    word = b"fourteen bytes"
    for data, why in ((b"", "the length is 0"), (b"abc\x01", "the length is no multiple of 16"), (word + b"\x03\x02", "the last byte says 2, but the byte before it isn't 2"),
                      (word + b"\x02\x00", "the last byte is 0"), (word + b"\x11\x11", "the last byte is more than 16"), (b"\x20" * 32, "the last byte is more than 16")):
        raises(mine.unpad, data, why=why)
    for size in (0, 5, 16, 40, 100):
        key, start, text = rng.randbytes(16), rng.randbytes(16), TEXT[:size]
        same(mine.cbc_decrypt, text, toolbox.cbc_encrypt(text, key, start), key, start,
             hint="The first block is mixed with the start value, and each other block with the encrypted block before it.")


# ---------- E18 ----------
def make_printer(toolbox, secret, seed):
    """A badge printer with another secret. It counts the questions, so that a loop without an end is noticed."""
    key, asked = random.Random(seed).randbytes(16), [0]

    def make_badge(name):
        asked[0] += 1
        assert asked[0] < 30_000, "that's more than 30,000 questions for the printer. Is there a loop that never stops?"
        return toolbox.ecb_encrypt(toolbox.pad(name + secret), key)

    return make_badge


@pytest.mark.item(C, "E18", "ECB, byte by byte", files=[E18])
def test_E18_byte_by_byte(load, toolbox):
    ref, mine = load(reference(E18)), load(learner(E18))
    for size in (0, 3, 15, 16, 20, 31, 32):
        same(mine.filler, ref.filler(b"k" * size), b"k" * size, hint="The filler starts again at 15 when a block is full.")
    secret = b"Tea & biscuits: shelf 12, left ~"
    printer = make_printer(toolbox, secret, 1)
    for size in (0, 1, 15, 16, 31, 32):
        got, _ = call(mine.next_byte, printer, secret[:size])
        assert got == secret[size:size + 1], f"next_byte, when the first {size} bytes are known: expected {show(secret[size:size + 1])}, got {show(got)}"
    for number, text in enumerate((secret, b"x", b"exactly sixteen!", b"", b"AAAAAAAAAAAAAAAAAAAB")):
        got, _ = call(mine.find_secret, make_printer(toolbox, text, number))
        assert got == text, f"find_secret, for a printer with the secret {text}: got {show(got)}"


# ---------- E19 ----------
@pytest.mark.item(C, "E19", "flip bits, add a seal", files=[E19])
def test_E19_flipping(load, toolbox):
    rng = random.Random(19)
    ref, mine = load(reference(E19)), load(learner(E19))
    key, start = rng.randbytes(16), rng.randbytes(16)
    text = b"pay=0050;to=kim;ref=chairs for room 4;date=friday"
    message = start + toolbox.cbc_encrypt(text, key, start)
    for place, old, new in ((4, b"0050", b"9950"), (0, b"p", b"d"), (34, b"m 4", b"m 7"), (15, b";", b"!")):
        same(mine.change, ref.change(message, place, old, new), message, place, old, new,
             hint=f"Place {place} of the text belongs to byte {place} of the message, and only {len(old)} byte(s) change")
    door = load(reference(f"{P}/E19_flipping_bits/door.py"))
    for name in ("Milo", "a very long name, longer than a block"):
        card, _ = call(mine.upgrade, door.make_card(name))
        try:
            level = door.level_on(card)
        except ValueError as error:
            raise AssertionError(f"upgrade: the door can't read the changed card of {name} any more ({error}). Was the place counted from 0?") from None
        assert level == "admin", f"upgrade: on the changed card of {name}, the door reads the level {show(level)}, and it should be 'admin'"
    for data, seal_key in ((message, b"seal key"), (b"", b"k")):
        sealed = ref.seal(data, seal_key)
        same(mine.seal, sealed, data, seal_key, hint="First the message, then the 32 bytes of the HMAC.")
        same(mine.open_sealed, data, sealed, seal_key)
    sealed = ref.seal(message, b"seal key")
    for bad, why in ((ref.change(sealed, 4, b"0", b"9"), "the message was changed"), (sealed[:-1] + bytes([sealed[-1] ^ 1]), "the seal was changed"),
                     (message + hashlib.sha256(message).digest(), "the seal was made without the key"), (sealed[:-1], "a byte is missing"), (b"short", "it's too short for a seal"),
                     (message + hmac.new(b"other", message, hashlib.sha256).digest(), "the seal was made with another key")):
        raises(mine.open_sealed, bad, b"seal key", why=why)


# ---------- E20 ----------
@pytest.mark.item(C, "E20", "visit five websites over TLS", files=[E20])
def test_E20_tls(load, note):
    ref, mine = load(reference(E20)), load(learner(E20))
    sites = load(reference(f"{P}/E20_tls/practice_tls.py"))

    class Refused(Exception):
        verify_code = 0

    for code in (10, 18, 20, 62, 7):
        error = Refused()
        error.verify_code = code
        got, _ = call(mine.reason, error)
        assert got == ref.reason(error), f"reason, for an error with the number {code}: expected {ref.reason(error)!r}, got {got!r}"
    ports = sites.start_sites()
    ports["other-shop.example"] = sites.start_site("other-shop.example", "stranger.pem")
    for name, port in ports.items():
        expected = ref.visit(name, port, sites.TRUSTED)
        got, _ = call(mine.visit, name, port, sites.TRUSTED)
        assert got == expected, f"visit({name!r}, ...) should give {expected}, got {show(got)}"
    trusted = str(reference(f"{P}/E20_tls/certs/self-signed.pem"))
    got, _ = call(mine.visit, "shop.example", ports["shop.example"], trusted)
    assert got == ("unknown issuer", ""), f"visit has to use the file in `trusted`. With a file that doesn't know the practice authority, shop.example is 'unknown issuer', but you got {show(got)}"
    note("1 website is fine, 4 are refused")


# ---------- E21: the assessment ----------
def grade(note, load, lessons, check_a, check_b, a, b):
    def run(check, rel):
        try:
            check(load(reference(rel)), load(learner(rel)))
        except (AssertionError, pytest.fail.Exception) as err:
            pytest.fail(("" if has_fillmein(rel) else f"Worth rereading: {lessons}. ") + str(err), pytrace=False)

    either(note, lambda rel: run(check_a if rel == a else check_b, rel), a, b)


@pytest.mark.item(C, "E21", "assessment: put it together", files=[f"{E21}/a1_open_letter.py"], retake=[f"{E21}/b1_lock_letter.py"])
def test_E21_letter(note, load, toolbox):
    lock = load(reference(f"{E21}/b1_lock_letter.py")).lock_letter
    rng = random.Random(21)
    cases = [(text, rng.randbytes(16), rng.randbytes(20), rng.randbytes(16)) for text in ("The van leaves at 6:15.", "", "exactly 16 bytes", "Grüße aus Köln, 3 €", TEXT.decode())]

    def check_a(ref, mine):
        for text, key, seal_key, start in cases:
            letter = lock(text, key, seal_key, start)
            same(mine.open_letter, text, letter, key, seal_key)
            data = bytearray(base64.b64decode(letter))
            for place in (0, 16, len(data) - 1):
                changed = bytearray(data)
                changed[place] ^= 1
                same(mine.open_letter, None, base64.b64encode(changed).decode("ascii"), key, seal_key, hint=f"Byte {place} of this letter was changed, so its seal is wrong.")
            same(mine.open_letter, None, letter, key, b"another seal key", hint="With another seal key, the seal is wrong.")

    def check_b(ref, mine):
        for case in cases:
            same(mine.lock_letter, ref.lock_letter(*case), *case)

    grade(note, load, "E12, E17, E19", check_a, check_b, f"{E21}/a1_open_letter.py", f"{E21}/b1_lock_letter.py")


@pytest.mark.item(C, "E21", "assessment: find the weak spot", files=[f"{E21}/a2_judge.py"], retake=[f"{E21}/b2_known_start.py"])
def test_E21_weak_spot(note, load, toolbox):
    rng = random.Random(22)
    key, start = rng.randbytes(16), rng.randbytes(16)
    row = b"sixteen letters!"
    messages = [toolbox.ecb_encrypt(row + TEXT[:16] + row, key), toolbox.xor(TEXT[:70], b"\x9c"), toolbox.cbc_encrypt(TEXT, key, start), toolbox.ecb_encrypt(TEXT[:160], key),
                toolbox.xor(row * 3, b"\x11"), toolbox.xor(TEXT[:90], b"two words"), row[8:] + row + row, b"XQJZ", toolbox.xor(b"on", b"\x05"), toolbox.xor(b"aeZZ", b"\x07")]

    def check_a(ref, mine):
        for data in messages:
            same(mine.judge, ref.judge(data), data)

    def check_b(ref, mine):
        for secret, known in ((b"mint", b"The library "), (b"k", b"The l"), (b"twelve chars", b"The library opens"), (b"aab", b"The library"), (b"The li", b"The library")):
            data = toolbox.xor(TEXT, secret)
            same(mine.read_with_start, ref.read_with_start(data, known), data, known)

    grade(note, load, "E13, E14, E16", check_a, check_b, f"{E21}/a2_judge.py", f"{E21}/b2_known_start.py")


@pytest.mark.item(C, "E21", "assessment: questions", files=[f"{E21}/quiz_a.txt"], retake=[f"{E21}/quiz_b.txt"])
def test_E21_quiz(note):
    either(note, check_assessment, f"{E21}/quiz_a.txt", f"{E21}/quiz_b.txt")
