"""Check your work. Run it from the main course folder:

    py check.py            check everything, and show your progress map
    py check.py 0a         check one lesson (here: 0a)
    py check.py 0a 0b      check several lessons
    py check.py course1    check a whole course
    py check.py 0b --hint  a hint for one question that isn't right yet; run it again for the next hint
    py check.py 0b q2 --hint    the same, for a question you choose
    py check.py --report=my-answers.html    also save your answered questions as a web page

(On macOS / Linux, type python3 instead of py.) This is a shortcut for the grader, `py -m pytest`:
anything starting with - is passed on to it, e.g.  py check.py 0a -v
"""
import os
import sys
from pathlib import Path

if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parent)   # the grader expects to start in the main course folder
    try:
        import pytest
    except ImportError:
        print("The grader (pytest) isn't installed for this Python. That's a setup problem, not your work.")
        print("Run the setup check, which says what to do:  " + ("py scripts\\check_setup.py" if os.name == "nt" else "python3 scripts/check_setup.py"))
        sys.exit(1)
    lessons = [a for a in sys.argv[1:] if not a.startswith("-")]
    options = [a for a in sys.argv[1:] if a.startswith("-")]
    if "--hint" in options:
        sys.path.insert(0, str(Path("grader").resolve()))
        import hints
        sys.exit(hints.main(lessons))
    args = ([f"--item={','.join(lessons)}"] if lessons else []) + options   # one word: see conftest.py
    sys.exit(pytest.main(args))
