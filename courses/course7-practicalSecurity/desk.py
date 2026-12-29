"""Three small tools for the security desk (course7). They work offline: nothing here ever opens a link.

    py desk.py link "https://shop.example/sale?item=7"     take a link apart, without visiting it
    py desk.py guess 8 26                                  how long does guessing take? 8 characters, 26 possibilities each
    py desk.py hashes 7e_did_it_change/website             the SHA-256 of every file in a folder

(On macOS / Linux, type python3 instead of py.) Put "quotes" around a link: some characters in it mean something to the terminal.
"""
import hashlib
import re
import sys
from collections.abc import Callable
from pathlib import Path
from urllib.parse import unquote, urlsplit


class DeskError(Exception):
    """Something the learner can fix. The message says how."""


def refang(link: str) -> str:
    """hxxps://bad[.]example -> https://bad.example"""
    return re.sub(r"^hxxp", "http", link.strip(), flags=re.I).replace("[.]", ".")


def take_apart(link: str) -> dict[str, str]:
    try:
        parts = urlsplit(refang(link))
        port = parts.port
    except ValueError as err:
        raise DeskError(f"I can't read that link: {err}.") from err
    if not parts.scheme or not parts.hostname:
        raise DeskError("That isn't a whole link. It should start with something like https://")
    host = parts.hostname
    is_address = bool(re.fullmatch(r"[\d.]+|[0-9a-f:]*:[0-9a-f:]*", host))
    out = {"protocol": parts.scheme}
    if "@" in parts.netloc:
        out["before the @"] = parts.netloc.rpartition("@")[0]
    out["host"] = host
    out["last two parts"] = "(none: this is an IP address)" if is_address else ".".join(host.split(".")[-2:])
    if "xn--" in host:
        try:
            out["host, as shown"] = host.encode("ascii").decode("idna")
        except UnicodeError:
            out["host, as shown"] = "(not a valid name)"
    out["port"] = str(port) if port else {"https": "443 (normal)", "http": "80 (normal)"}.get(parts.scheme, "(not given)")
    out["path"] = unquote(parts.path) or "/"
    if parts.query:
        out["after the ?"] = unquote(parts.query)
    return out


def show_link(link: str) -> None:
    for name, value in take_apart(link).items():
        print(f"{name + ':':<18}{value}")


SPEEDS = (("on a website that allows 100 guesses an hour", 100 / 3600),
          ("on stolen hashes, made slow on purpose: 10,000 a second", 1e4),
          ("on stolen hashes, fast ones: 100 billion a second", 1e11))


def duration(seconds: float) -> str:
    for size, name in ((365.25 * 86400, "years"), (86400, "days"), (3600, "hours"), (60, "minutes"), (1, "seconds")):
        if seconds >= size:
            number = seconds / size
            name = name.removesuffix("s") if f"{number:,.0f}" == "1" else name
            return f"{number:,.0f} {name}" if number < 1e6 else f"{number / 1e6:,.0f} million {name}" if number < 1e12 else f"far more than a million million {name}"
    return "less than a second"


def show_guess(length: str, kinds: str) -> None:
    if not (length.isdigit() and kinds.isdigit() and 1 <= int(length) <= 100 and 2 <= int(kinds) <= 100_000):
        raise DeskError("Give two whole numbers: how long it is (1 to 100), and how many possibilities each place has (2 to 100000).")
    total = int(kinds) ** int(length)
    print(f"{kinds}^{length} = {total:,} possibilities\n\nTrying all of them takes, at most:")
    for name, speed in SPEEDS:
        print(f"  {duration(total / speed):<42}{name}")
    print("\nThis is only true if every place was chosen at random. A word, a name or a year is guessed first.")


def hashes(folder: Path) -> list[tuple[str, str]]:
    return [(file.relative_to(folder).as_posix(), hashlib.sha256(file.read_bytes()).hexdigest())
            for file in sorted(folder.rglob("*")) if file.is_file()]


def show_hashes(folder: str) -> None:
    path = Path(folder)
    if not path.is_dir():
        raise DeskError(f"There's no folder {folder} here. Is your terminal in the course7 folder (1b)?")
    for name, digest in hashes(path):
        print(f"{digest}  {name}")


COMMANDS: dict[str, tuple[int, Callable]] = {"link": (1, show_link), "guess": (2, show_guess), "hashes": (1, show_hashes)}


def main() -> int:
    sys.stdout.reconfigure(errors="replace")  # an old Windows terminal can't show every character
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print(__doc__)
        return 0 if len(sys.argv) < 2 else 1
    count, function = COMMANDS[sys.argv[1]]
    values = sys.argv[2:]
    if len(values) != count:
        print(f'"{sys.argv[1]}" needs {count} value(s) after it, and got {len(values)}. Put "quotes" around a link or a name with spaces.')
        return 1
    try:
        function(*values)
    except DeskError as err:
        print(err)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
