"""5p: basic data types: int, float, str, bool, None, list, tuple, dict.

Implement each function. Run `py datatypes.py` to try them, then run the grader.
Everything you need is on the lesson's page: "The idea", part 4, and the section "Milestones".
"""


def type_name(value: object) -> str:
    """Return the name of value's type: type_name(3) == "int", type_name("x") == "str"."""
    # FILLMEIN hint: type(value) gives the type; types have a __name__
    raise NotImplementedError("FILLMEIN")


def to_number(text: str) -> int | float:
    """Turn text into an int if it is a whole number, otherwise a float.

    to_number("42") == 42      to_number("3.5") == 3.5      to_number(" -7 ") == -7
    """
    # FILLMEIN hint: try int(...) first; if it raises ValueError, use float(...)
    raise NotImplementedError("FILLMEIN")


def word_counts(sentence: str) -> dict[str, int]:
    """Count words, case-insensitively: word_counts("the cat The") == {"the": 2, "cat": 1}"""
    # FILLMEIN hint: str.lower(), str.split(), and a dict
    raise NotImplementedError("FILLMEIN")


def evens(numbers: list[int]) -> list[int]:
    """Return only the even numbers, in the same order: evens([1, 2, 3, 4]) == [2, 4]"""
    raise NotImplementedError("FILLMEIN")


def swap(pair: tuple[object, object]) -> tuple[object, object]:
    """swap((1, "a")) == ("a", 1)"""
    raise NotImplementedError("FILLMEIN")


def is_truthy(value: object) -> bool:
    """Return whether Python treats value as True in an `if`. Try 0, "", [], None, "0", [0]!"""
    raise NotImplementedError("FILLMEIN")


if __name__ == "__main__":
    print(type_name(3.0), to_number("42"), word_counts("a b A"), evens([1, 2, 3, 4]), swap((1, 2)), is_truthy([]))
