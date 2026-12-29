"""5l: the checklist for the start and the end of a shift.

Write the three functions. The lines at the bottom are done: they call print_checklist() twice.
When you run the file, it has to print exactly this:

    Morning
    ===============
    SHIFT CHECKLIST
    ===============
    1. Read the new alerts
    2. Look at the open tickets
    3. Check the backups
    Evening
    ===============
    SHIFT CHECKLIST
    ===============
    1. Read the new alerts
    2. Look at the open tickets
    3. Check the backups

Run it:  py exercise.py
"""
ITEMS = ["Read the new alerts", "Look at the open tickets", "Check the backups"]


def print_title():
    """Print the three lines of the title. The lines above and below the text have 15 equals signs."""
    raise NotImplementedError("FILLMEIN")


def print_items():
    """Print each text in ITEMS with its number in front, like   1. Read the new alerts"""
    # FILLMEIN hint: a loop. If you add a fourth item to ITEMS, it should show up by itself.
    raise NotImplementedError("FILLMEIN")


def print_checklist():
    """Print the title, and then the items."""
    # FILLMEIN hint: two calls are enough
    raise NotImplementedError("FILLMEIN")


print("Morning")
print_checklist()
print("Evening")
print_checklist()
