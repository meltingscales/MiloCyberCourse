"""5j, guided practice. How long are the passwords?

Each FILLMEIN is a gap: put the right thing in its place, and run the file as often as you like:  py guided.py
"""
FILLMEIN = ""   # this line makes the gaps harmless, so the file always runs. Leave it here.

lengths = [8, 16, 12, 6, 20]

# Step 1: which value do   total   and   short   have before the loop?
total = FILLMEIN
short = FILLMEIN

# Step 2: go through the list, entry by entry
for length in FILLMEIN:
    # Step 3: add this length to the total
    pass   # FILLMEIN: put your line here, in place of this one (pass means "do nothing")
    # Step 4: less than 12 characters is short. Count those
    if FILLMEIN:
        short += 1

print(f"Total: {total}, short: {short}")

# Step 5: a countdown the other way round: the numbers 1 to 5. Where does range have to stop?
stop = 1   # FILLMEIN: not 1
for number in range(1, stop):
    print(f"Reminder {number}")

# ===== Don't change anything below this line. It checks your work. =====
import contextlib, io, re


def run_again(typed=(), **changed):
    """Run the part above once more, with other values, and return the lines it printed and its variables."""
    code = open(__file__, encoding="utf-8").read().split("# ===== Don't")[0]
    for name, value in changed.items():
        code = re.sub(rf"(?m)^{name} = .*", lambda found: f"{name} = {value!r}", code, count=1)
    answers, seen = list(typed), io.StringIO()
    names = {"input": lambda question="": answers.pop(0)}
    with contextlib.redirect_stdout(seen):
        exec(code, names)
    return [line.rstrip() for line in seen.getvalue().splitlines()], names


def printed(*typed, **changed):
    return run_again(typed, **changed)[0]


steps = [
    (lambda: run_again(lengths=[])[1]["total"] == 0 and run_again(lengths=[])[1]["short"] == 0, 'nothing has been added yet, so both start with the number 0'),
    (lambda: run_again(lengths=[7, 9])[1]["length"] == 9, 'the name of the list'),
    (lambda: run_again()[1]["total"] == 62 and run_again(lengths=[1, 2])[1]["total"] == 3, 'total += length   and with 4 spaces in front'),
    (lambda: run_again()[1]["short"] == 2 and run_again(lengths=[11, 12, 13])[1]["short"] == 1, 'smaller than 12'),
    (lambda: printed()[-1] == "Reminder 5" and printed()[1] == "Reminder 1", 'range stops BEFORE the last number'),
]

print()
done = 0
for number, (check, hint) in enumerate(steps, start=1):
    try:
        good = check()
    except Exception:
        good = False
    print(f"[ok]      step {number}" if good else f"[not yet] step {number}: {hint}")
    done += good
print("All done." if done == len(steps) else f"{done} of {len(steps)} steps are done. Change the file, save it (Ctrl+S), and run it again.")
