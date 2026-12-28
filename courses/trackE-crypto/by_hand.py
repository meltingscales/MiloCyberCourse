"""The workbench for trackE: it shows every step of the calculations you do by hand.

    py by_hand.py clock 17 5                         the remainder of 17 on a clock with 5 hours
    py by_hand.py power 5 7 23                       5 to the power 7, on a clock with 23 hours, step by step
    py by_hand.py shift "hello" 3                    move every letter 3 places (Caesar). -3 moves back
    py by_hand.py shifts "khoor"                     all 25 ways to move back
    py by_hand.py count message.txt                  count the letters in a file
    py by_hand.py xor 1100 1010                      combine two rows of bits
    py by_hand.py rsa 3 11 3                         make an RSA key pair from two primes and e
    py by_hand.py factor 3233                        look for two numbers that give 3233, and count the tries
    py by_hand.py sdes encrypt 10010111 1010000010   simplified DES with every step. Also: sdes decrypt
    py by_hand.py sdes-break 10010111 00111000       try all 1024 keys on a known pair
    py by_hand.py picture                            a picture, encrypted in two ways
    py by_hand.py practice rsa                       a new question each time: clock, power, shift, xor, dh, rsa or sdes

(On macOS / Linux, type python3 instead of py.) Do the exercise on paper first, and use this to find the step that went wrong.
Everything here is far too small to be safe. Never protect a real secret with it.
"""
import random
import sys
import time
from pathlib import Path

LETTERS = "abcdefghijklmnopqrstuvwxyz"


class LabError(Exception):
    """Something the learner can fix. The message says how."""


# ---------- clocks and powers ----------
def power_steps(base: int, exponent: int, clock: int) -> list[tuple[int, int, int]]:
    """[(exponent, before taking the remainder, remainder)], by multiplying with the base again and again."""
    steps, value = [], 1
    for n in range(1, exponent + 1):
        raw = value * base
        value = raw % clock
        steps.append((n, raw, value))
    return steps


def show_clock(number: int, clock: int) -> None:
    print(f"{number} = {number // clock} x {clock} + {number % clock}")
    print(f"remainder: {number % clock}")


def show_power(base: int, exponent: int, clock: int) -> None:
    if not 1 <= exponent <= 200:
        raise LabError("The power must be from 1 to 200, so that the steps fit on your screen.")
    before = 1
    for n, raw, value in power_steps(base, exponent, clock):
        print(f"{base}^{n:<4} {before} x {base} = {raw:<8} remainder {value}")
        before = value
    print(f"\n{base}^{exponent} on a clock with {clock} hours: {before}")


# ---------- letters ----------
def shift(text: str, places: int) -> str:
    def move(c: str) -> str:
        if c.lower() not in LETTERS:
            return c
        moved = LETTERS[(LETTERS.index(c.lower()) + places) % 26]
        return moved.upper() if c.isupper() else moved
    return "".join(move(c) for c in text)


def show_shifts(text: str) -> None:
    for places in range(1, 26):
        print(f"back {places:>2}: {shift(text, -places)}")


def letter_counts(text: str) -> dict[str, int]:
    return {c: text.lower().count(c) for c in LETTERS}


def show_count(name: str) -> None:
    try:
        text = Path(name).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as err:
        raise LabError(f"I can't read the file {name}. Is your terminal in the right folder (1b)?") from err
    text = "\n".join(line for line in text.splitlines() if not line.startswith("#"))
    counts = letter_counts(text)
    for c, n in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])):
        if n:
            print(f"{c} {n:>4}  {'#' * n}")


# ---------- bits ----------
def bits(text: str, length: int | None = None) -> str:
    clean = text.replace(" ", "")
    if not clean or set(clean) - {"0", "1"}:
        raise LabError(f'"{text}" isn\'t a row of bits: use only 0 and 1.')
    if length and len(clean) != length:
        raise LabError(f'"{text}" has {len(clean)} bits, and this needs {length}.')
    return clean


def xor(a: str, b: str) -> str:
    return "".join("0" if x == y else "1" for x, y in zip(a, b, strict=True))


def show_xor(a: str, b: str) -> None:
    a = bits(a)
    b = bits(b, len(a))
    print(f"  {a}\n  {b}\n  {'-' * len(a)}\n  {xor(a, b)}   (1 where they differ)")


# ---------- RSA ----------
def smallest_factor(n: int) -> tuple[int, int]:
    """(the smallest number above 1 that divides n, how many numbers were tried)."""
    tries, candidate = 0, 2
    while candidate * candidate <= n:
        tries += 1
        if n % candidate == 0:
            return candidate, tries
        candidate += 1
    return n, tries


def private_key(e: int, phi: int) -> tuple[int, int]:
    """(d, k) with e x d = k x phi + 1, found the way the lesson does it: try k = 1, 2, 3, ..."""
    for k in range(1, e + 1):
        if (k * phi + 1) % e == 0:
            return (k * phi + 1) // e, k
    raise LabError(f"e = {e} doesn't work with {phi}: some number above 1 divides both. Pick another e.")


def show_rsa(p: int, q: int, e: int) -> None:
    for n in (p, q):
        if n < 2 or n > 10**6 or smallest_factor(n)[0] != n:
            raise LabError(f"{n} isn't a prime number between 2 and a million.")
    if p == q:
        raise LabError("Take two different primes.")
    phi = (p - 1) * (q - 1)
    if not 1 < e < phi:
        raise LabError(f"e must be between 1 and {phi}.")
    d, k = private_key(e, phi)
    print(f"n   = {p} x {q} = {p * q}")
    print(f"phi = {p - 1} x {q - 1} = {phi}")
    print(f"d   = {d}, because {e} x {d} = {e * d} = {k} x {phi} + 1")
    print(f"\npublic key:  e = {e}, n = {p * q}   (everybody may know it)")
    print(f"private key: d = {d}, n = {p * q}   (keep d, p, q and phi secret)")


def show_factor(n: int) -> None:
    if not 4 <= n <= 10**15:
        raise LabError("Give me a number from 4 to 1000000000000000 (16 digits).")
    start = time.perf_counter()
    factor, tries = smallest_factor(n)
    seconds = time.perf_counter() - start
    print(f"{n} is a prime number." if factor == n else f"{n} = {factor} x {n // factor}")
    print(f"{tries:,} tries, {seconds:.3f} seconds")


# ---------- simplified DES: 8-bit blocks, a 10-bit key, two rounds ----------
P10 = (3, 5, 2, 7, 4, 10, 1, 9, 8, 6)
P8 = (6, 3, 7, 4, 8, 5, 10, 9)
IP = (2, 6, 3, 1, 4, 8, 5, 7)
IP_BACK = (4, 1, 3, 5, 7, 2, 8, 6)
EP = (4, 1, 2, 3, 2, 3, 4, 1)
P4 = (2, 4, 3, 1)
S0 = ((1, 0, 3, 2), (3, 2, 1, 0), (0, 2, 1, 3), (3, 1, 3, 2))
S1 = ((0, 1, 2, 3), (2, 0, 1, 3), (3, 0, 1, 0), (2, 1, 0, 3))


def pick(row: str, table: tuple[int, ...]) -> str:
    """A shuffle: the new row takes the bits at these places (counted from 1)."""
    return "".join(row[place - 1] for place in table)


def rotate(row: str, places: int) -> str:
    return row[places:] + row[:places]


def round_keys(key: str) -> dict[str, str]:
    p10 = pick(key, P10)
    left, right = p10[:5], p10[5:]
    one = rotate(left, 1) + rotate(right, 1)
    two = rotate(left, 3) + rotate(right, 3)  # 2 more places after the first 1
    return {"p10": p10, "turn1": one, "k1": pick(one, P8), "turn2": two, "k2": pick(two, P8)}


def look_up(box: tuple[tuple[int, ...], ...], four: str) -> str:
    return f"{box[int(four[0] + four[3], 2)][int(four[1] + four[2], 2)]:02b}"


def one_round(left: str, right: str, key: str) -> dict[str, str]:
    """The steps of one round. `new` is what happens to the left half; the right half stays as it is."""
    ep = pick(right, EP)
    mixed = xor(ep, key)
    s0, s1 = look_up(S0, mixed[:4]), look_up(S1, mixed[4:])
    p4 = pick(s0 + s1, P4)
    return {"ep": ep, "mixed": mixed, "s0": s0, "s1": s1, "p4": p4, "new": xor(left, p4)}


def sdes_steps(block: str, key: str, decrypt: bool = False) -> dict:
    keys = round_keys(key)
    first, second = (keys["k2"], keys["k1"]) if decrypt else (keys["k1"], keys["k2"])
    ip = pick(block, IP)
    one = one_round(ip[:4], ip[4:], first)
    left, right = ip[4:], one["new"]  # the halves trade places
    two = one_round(left, right, second)
    return {"keys": keys, "ip": ip, "round1": one, "swapped": left + right, "round2": two, "out": pick(two["new"] + right, IP_BACK)}


def sdes(block: str, key: str, decrypt: bool = False) -> str:
    return sdes_steps(block, key, decrypt)["out"]


def show_sdes(what: str, block: str, key: str) -> None:
    if what not in ("encrypt", "decrypt"):
        raise LabError("Write encrypt or decrypt after sdes.")
    block, key = bits(block, 8), bits(key, 10)
    steps = sdes_steps(block, key, what == "decrypt")
    keys = steps["keys"]
    print(f"key {key}: after P10 {keys['p10']}")
    print(f"  turn 1 place   {keys['turn1']}   K1 = {keys['k1']}")
    print(f"  turn 2 more    {keys['turn2']}   K2 = {keys['k2']}")
    print(f"\nblock {block}: after IP {steps['ip']}")
    halves = steps["ip"]
    for n, name in ((1, "round1"), (2, "round2")):
        r = steps[name]
        left, right = halves[:4], halves[4:]
        used = ("K1", "K2")[(n == 2) != (what == "decrypt")]
        print(f"\nround {n}, with {used}: left {left}, right {right}")
        print(f"  right after EP      {r['ep']}")
        print(f"  XOR {used}              {r['mixed']}")
        print(f"  S0 and S1           {r['s0']} {r['s1']}")
        print(f"  after P4            {r['p4']}")
        print(f"  left XOR that       {r['new']}")
        halves = steps["swapped"]
    print(f"\nafter the last shuffle: {steps['out']}")


def keys_that_fit(plain: str, cipher: str) -> list[str]:
    return [key for key in (f"{n:010b}" for n in range(1024)) if sdes(plain, key) == cipher]


def show_break(plain: str, cipher: str) -> None:
    plain, cipher = bits(plain, 8), bits(cipher, 8)
    start = time.perf_counter()
    found = keys_that_fit(plain, cipher)
    print(f"Tried all 1024 keys in {time.perf_counter() - start:.3f} seconds. Keys that turn {plain} into {cipher}: {len(found)}")
    print("\n".join(found))


# ---------- a picture ----------
PICTURE = """\
........................
.........######.........
.......###....###.......
......##........##......
......##........##......
....################....
....################....
....#######..#######....
....#######..#######....
....################....
....################....
........................
"""
PICTURE_KEY, START = "1010000010", "01101001"


def picture_blocks() -> list[list[str]]:
    """Each square of the picture is one block of 8 bits: all zeros or all ones."""
    return [["11111111" if c == "#" else "00000000" for c in line] for line in PICTURE.splitlines()]


def each_block_alone(rows: list[list[str]], key: str = PICTURE_KEY) -> list[list[str]]:
    return [[sdes(block, key) for block in row] for row in rows]


def chained(rows: list[list[str]], key: str = PICTURE_KEY, start: str = START) -> list[list[str]]:
    out, previous = [], start
    for row in rows:
        out.append([])
        for block in row:
            previous = sdes(xor(block, previous), key)
            out[-1].append(previous)
    return out


def show_picture() -> None:
    signs = " .:-=+*#%@"
    rows = picture_blocks()
    for title, version in (("The picture", rows), ("Each block encrypted by itself", each_block_alone(rows)),
                           ("Each block mixed with the one before it", chained(rows))):
        print(f"{title}: {len({block for row in version for block in row})} different blocks")
        for row in version:
            print("  " + "".join(signs[int(block, 2) * len(signs) // 256] for block in row))
        print()


# ---------- practice ----------
def practice_clock(rng: random.Random) -> tuple[str, str]:
    n, clock = rng.randint(20, 99), rng.randint(5, 13)
    return f"The remainder of {n} on a clock with {clock} hours?", str(n % clock)


def practice_power(rng: random.Random) -> tuple[str, str]:
    base, exponent, clock = rng.randint(2, 6), rng.randint(3, 6), rng.choice((7, 11, 13, 17, 19, 23))
    return f"{base}^{exponent} on a clock with {clock} hours?", str(pow(base, exponent, clock))


def practice_shift(rng: random.Random) -> tuple[str, str]:
    word, places = rng.choice(("window", "garden", "coffee", "summer", "bridge", "orange")), rng.randint(2, 9)
    return f'"{shift(word, places)}" was made by moving every letter {places} places forward. What was the word?', word


def practice_xor(rng: random.Random) -> tuple[str, str]:
    a, b = (f"{rng.randrange(256):08b}" for _ in range(2))
    return f"{a} XOR {b}?", xor(a, b)


def practice_dh(rng: random.Random) -> tuple[str, str]:
    a, b = rng.sample(range(2, 9), 2)
    return (f"Clock 23, start number 5. Your secret is {a}. The other side sends {pow(5, b, 23)}. What is the shared secret?",
            str(pow(5, a * b, 23)))


def practice_rsa(rng: random.Random) -> tuple[str, str]:
    p, q, e = rng.choice(((3, 11, 3), (5, 11, 3), (3, 17, 3), (5, 17, 3), (2, 17, 3), (3, 11, 7), (5, 7, 5), (7, 11, 7)))
    return f"p = {p}, q = {q}, e = {e}. What is d? (The smallest one, using phi.)", str(private_key(e, (p - 1) * (q - 1))[0])


def practice_sdes(rng: random.Random) -> tuple[str, str]:
    key = f"{rng.randrange(1024):010b}"
    return f"Simplified DES: what is the first round key K1 of the key {key}?", round_keys(key)["k1"]


PRACTICE = {"clock": practice_clock, "power": practice_power, "shift": practice_shift, "xor": practice_xor,
            "dh": practice_dh, "rsa": practice_rsa, "sdes": practice_sdes}


def show_practice(topic: str) -> None:
    if topic not in PRACTICE:
        raise LabError(f"Choose one of these after practice: {', '.join(PRACTICE)}.")
    question, answer = PRACTICE[topic](random.Random())
    print(question)
    try:
        typed = input("Your answer: ")
    except (EOFError, KeyboardInterrupt):
        print(f"\nThe answer was {answer}.")
        return
    right = typed.replace(" ", "").lower() == answer
    print("Right!" if right else f"Not quite: it's {answer}. Go through your steps again, and see where it went another way.")


# command: (what each value must be, function)
COMMANDS = {
    "clock": ((int, int), show_clock),
    "power": ((int, int, int), show_power),
    "shift": ((str, int), lambda text, places: print(shift(text, places))),
    "shifts": ((str,), show_shifts),
    "count": ((str,), show_count),
    "xor": ((str, str), show_xor),
    "rsa": ((int, int, int), show_rsa),
    "factor": ((int,), show_factor),
    "sdes": ((str, str, str), show_sdes),
    "sdes-break": ((str, str), show_break),
    "picture": ((), show_picture),
    "practice": ((str,), show_practice),
}


def run(name: str, values: list[str]) -> None:
    kinds, function = COMMANDS[name]
    if len(values) != len(kinds):
        raise LabError(f'"{name}" needs {len(kinds)} value(s) after it, and got {len(values)}. Put "quotes" around a text with spaces.\n'
                       "Type  py by_hand.py  to see examples.")
    ready = []
    for kind, value in zip(kinds, values):
        try:
            ready.append(kind(value))
        except ValueError as err:
            raise LabError(f'"{value}" should be a whole number.') from err
    if name in ("clock", "power") and (ready[-1] < 2 or ready[0] < 0):
        raise LabError("The clock needs at least 2 hours, and the first number can't be below 0.")
    function(*ready)


def main() -> int:
    sys.stdout.reconfigure(errors="replace")  # an old Windows terminal can't show every character
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print(__doc__)
        return 0 if len(sys.argv) < 2 else 1
    try:
        run(sys.argv[1], sys.argv[2:])
    except LabError as err:
        print(err)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
