"""A small lab for encoding, hashing, encryption and passwords (lessons 3f and 3g).

    py crypto_lab.py encode "hello"              write it another way (Base64)
    py crypto_lab.py decode aGVsbG8=             ... and back. No key needed!
    py crypto_lab.py hash "hello"                its fingerprint (SHA-256). There is no way back.
    py crypto_lab.py encrypt "hello" bluebird    scramble it with the key bluebird
    py crypto_lab.py decrypt 9a3f... bluebird    ... and back, with the same key
    py crypto_lab.py store "hello"               store a password the good way (salted and slow), twice
    py crypto_lab.py guess                       try common passwords on 3g's made-up list of stolen hashes

(On macOS / Linux, type python3 instead of py.) Use made-up texts here, never one of your real passwords.
The encryption in this lab is a toy, so you can see the idea. Never protect a real secret with it.
"""
import base64
import hashlib
import secrets
import sys
import time
from collections.abc import Callable
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROUNDS = 600_000  # how often a stored password is hashed: slow on purpose


class LabError(Exception):
    """Something the learner can fix. The message says how."""


def encode(text: str) -> str:
    return base64.b64encode(text.encode()).decode()


def decode(code: str) -> str:
    try:
        return base64.b64decode(code, validate=True).decode()
    except ValueError as err:
        raise LabError("That isn't Base64 text. Copy the whole code, including any = at the end.") from err


def fingerprint(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def _mix(data: bytes, key: str) -> bytes:
    """Combine the data with a stream of bytes that only this key gives. Doing it twice gives the data back."""
    stream = b"".join(hashlib.sha256(f"{key}:{n}".encode()).digest() for n in range(len(data) // 32 + 1))
    return bytes(a ^ b for a, b in zip(data, stream))


def _check(data: bytes, key: str) -> bytes:
    return hashlib.sha256(key.encode() + b"|" + data).digest()[:4]


def encrypt(text: str, key: str) -> str:
    data = text.encode()
    return (_check(data, key) + _mix(data, key)).hex()


def decrypt(code: str, key: str) -> str:
    try:
        raw = bytes.fromhex(code)
    except ValueError as err:
        raise LabError("That isn't something this lab encrypted: it should have only 0-9 and a-f. Copy the whole code.") from err
    data = _mix(raw[4:], key)
    if _check(data, key) != raw[:4]:
        raise LabError("Wrong key (or part of the code is missing). Without the right key, it stays scrambled.")
    return data.decode()


def store(password: str, salt: bytes) -> str:
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ROUNDS).hex()


def show_store(password: str) -> None:
    print("Two people pick the same password. This is what a careful website stores:\n")
    for name in ("person 1", "person 2"):
        salt = secrets.token_bytes(8)
        start = time.perf_counter()
        digest = store(password, salt)
        print(f"{name}:  salt {salt.hex()}  hash {digest[:32]}...   ({time.perf_counter() - start:.2f} seconds)")
    print(f"\nThe hashes differ, because the salts differ. And each guess costs an attacker {ROUNDS:,} rounds of hashing.")


def show_guess() -> None:
    folder = HERE / "3g_passwords"
    people = [line.split() for line in (folder / "stolen.txt").read_text(encoding="utf-8").splitlines() if line and not line.startswith("#")]
    words = [w for w in (folder / "common.txt").read_text(encoding="utf-8").split("\n") if w and not w.startswith("#")]
    start = time.perf_counter()
    known = {fingerprint(w): w for w in words}
    print(f"Hashed {len(words)} common passwords in {(time.perf_counter() - start) * 1000:.2f} milliseconds. Now compare:\n")
    for name, digest in people:
        print(f"  {name:<8}{digest[:16]}...   {'password: ' + known[digest] if digest in known else 'not found'}")


COMMANDS: dict[str, tuple[int, Callable]] = {
    "encode": (1, lambda text: print(encode(text))),
    "decode": (1, lambda code: print(decode(code))),
    "hash": (1, lambda text: print(fingerprint(text))),
    "encrypt": (2, lambda text, key: print(encrypt(text, key))),
    "decrypt": (2, lambda code, key: print(decrypt(code, key))),
    "store": (1, show_store),
    "guess": (0, show_guess),
}


def main() -> int:
    sys.stdout.reconfigure(errors="replace")  # an old Windows terminal can't show every character
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print(__doc__)
        return 0 if len(sys.argv) < 2 else 1
    count, run = COMMANDS[sys.argv[1]]
    values = sys.argv[2:]
    if len(values) != count:
        print(f'"{sys.argv[1]}" needs {count} value(s) after it, and got {len(values)}. Put "quotes" around a text with spaces.\n')
        print(__doc__)
        return 1
    try:
        run(*values)
    except LabError as err:
        print(err)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
