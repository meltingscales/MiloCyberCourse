"""E14: break a key of one byte. The program tries all 256 keys, and judges the results by itself.

Three functions, and each one uses the one before it. Run the file to try them:  py exercise.py
"""

COMMON = b" etaoinshrdlu"     # the space and the twelve most common letters


def xor_one(data: bytes, key: int) -> bytes:
    """XOR every byte of data with the same key, a number from 0 to 255. (Finished: it's E13 with one byte.)"""
    result = []
    for byte in data:
        result.append(byte ^ key)
    return bytes(result)


def score(data: bytes) -> int:
    """How much does it look like English? Add up the points of all bytes:

        +1    the byte is in COMMON
        -10   the byte is below 32 or above 126, and isn't 10 (10 is the new line)
         0    everything else

        score(b"hi there")      ->  8
        score(b"HI!")           ->  0
        score(bytes([110, 111, 0, 255]))   ->  -18     (n and o give 1 each, the others -10 each)
    """
    raise NotImplementedError("FILLMEIN")


def break_one_byte(data: bytes) -> tuple[int, bytes]:
    """Try all keys from 0 to 255. Give back two values: the key with the highest score (a number), and the text (bytes).

    If two keys have the same score, take the smaller one.
    """
    # FILLMEIN hint: remember the best key and its score, and replace them only when a key is better
    raise NotImplementedError("FILLMEIN")


def find_message(lines: list[bytes]) -> tuple[int, bytes]:
    """lines is a list of bytes. One of them is an English text with a key of one byte. The others are random.

    Give back two values: the number of that line (the first line is 1), and its text (bytes).
    """
    # FILLMEIN hint: break every line, and keep the one whose text has the highest score
    raise NotImplementedError("FILLMEIN")


def main() -> None:
    print("points:", score(b"hi there"), score(b"HI!"))
    print(break_one_byte(bytes.fromhex("404343470c4e49444542480c5844490c4340480c41454040")))
    lines = []
    with open("lines.txt", encoding="utf-8") as file:
        for line in file:
            lines.append(bytes.fromhex(line))
    print(find_message(lines))


if __name__ == "__main__":
    main()
