"""E15: break a key that repeats, without knowing anything about the message.

Three functions. Run the file to try them:  py exercise.py
"""
import base64
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py is in the folder above this one

from toolbox import break_one_byte, xor


def count_equal(a: bytes, b: bytes) -> int:
    """a and b are bytes with the same length. At how many places do they have the same byte?

        count_equal(b"banana", b"bandit")   ->  3
        count_equal(b"cat", b"dog")         ->  0
    """
    raise NotImplementedError("FILLMEIN")


def guess_length(data: bytes, longest: int) -> int:
    """How long is the key? Try each length from 2 to longest: lay data over itself, moved by that many places,
    and calculate the share of places that are equal (equal places / compared places).
    Give back the length with the biggest share (the smaller length, if two are equal).

    data is longer than longest.
    """
    # FILLMEIN hint: for a length of 3, compare data[3:] with the part of data that has a partner: data[:len(data) - 3]
    raise NotImplementedError("FILLMEIN")


def break_repeating_key(data: bytes, longest: int) -> tuple[bytes, bytes]:
    """Give back two values: the key and the text (both bytes)."""
    # FILLMEIN hint: 1. guess the length   2. for each place of the key: take its column, data[place::length],
    # and break it as in E14   3. the numbers that you found are the key
    raise NotImplementedError("FILLMEIN")


def main() -> None:
    print(count_equal(b"banana", b"bandit"))
    with open("secret.txt", encoding="utf-8") as file:
        data = base64.b64decode(file.read())
    print("length of the key:", guess_length(data, 12))
    key, text = break_repeating_key(data, 12)
    print("the key:", key)
    print(text.decode("utf-8"))


if __name__ == "__main__":
    main()
