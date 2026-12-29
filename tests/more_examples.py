"""The "## More examples" section of a lesson: worked examples with other data, checked by tests/test_more_examples.py."""
import re

_SECTION = re.compile(r"^## More examples\n.*?(?=^## |\Z)", re.M | re.S)


def without_more_examples(page: str) -> str:
    """The page as the tests of a course's demos want it: that section has its own programs and outputs."""
    return _SECTION.sub("", page)


def more_examples(page: str) -> str:
    found = _SECTION.search(page)
    return found[0] if found else ""


def pairs(section: str) -> list[tuple[str, str, str, list[str]]]:
    """(language, code, the output that the page promises, typed answers) for each code block whose next block is a ```text block.
    Typed answers stand above the ```text block, as in course5: <!-- typed: 15 | yes -->"""
    found, last, typed = [], None, []
    for part in re.finditer(r"<!-- typed: (.*?) -->|^```(\w*)\n(.*?)^```$", section, re.M | re.S):
        answers, language, text = part.groups()
        if answers is not None:
            typed = [answer.strip() for answer in answers.split("|")]
        elif language == "text":
            if last:
                found.append((*last, text, typed))
            last, typed = None, []
        else:
            last = (language, text)
    return found
