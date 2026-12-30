"""A robot gets its orders from a text that anybody may have written. It checks each line before it moves."""

DIRECTIONS = {"left", "right"}


def steps(text: str) -> int:
    """A text becomes a number of steps, from 1 to 10. Anything else is an error."""
    try:
        number = int(text)
    except ValueError:
        raise ValueError(f"{text} isn't a number of steps") from None
    if number < 1 or number > 10:
        raise ValueError(f"{text} steps? I can do 1 to 10")
    return number


def read_order(line: str) -> tuple:
    """Two things: what to do, and more about it. The second one is a number, a text or None."""
    order, *rest = line.split(" ")
    if order == "go" and len(rest) == 1:
        return "go", steps(rest[0])
    if order == "turn" and len(rest) == 1 and rest[0] in DIRECTIONS:
        return "turn", rest[0]
    if order == "stop" and len(rest) == 0:
        return "stop", None
    raise ValueError(f"I don't know this order: {line}")


for line in ["go 4", "turn left", "go far", "go 500", "go", "turn around", "dance", "stop"]:
    try:
        order, more = read_order(line)
        print(f"{line:12} ok: {order!r}, {more!r}")
    except ValueError as error:
        print(f"{line:12} ERROR: {error}")
