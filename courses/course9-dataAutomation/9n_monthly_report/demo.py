"""9n demo: a rule for the back door, tried with several limits, and a small report in Markdown.

Run it from this folder:  py demo.py
"""
# For each night: how often did somebody shake the locked back door, and what was it really?
NIGHTS = [
    ("Mon", 2, "wind"), ("Tue", 0, ""), ("Wed", 9, "burglar"), ("Thu", 3, "wind"),
    ("Fri", 5, "a guest looked for the exit"), ("Sat", 1, "wind"), ("Sun", 4, "burglar"),
]


def alarms(limit: int) -> list[tuple[str, int, str]]:
    return [night for night in NIGHTS if night[1] >= limit]


print("limit  alarms  false  missed")
for limit in (1, 3, 4, 6):
    rung = alarms(limit)
    false = [night for night in rung if night[2] != "burglar"]
    missed = [night for night in NIGHTS if night[2] == "burglar" and night not in rung]
    print(f"{limit:5}  {len(rung):6}  {len(false):5}  {len(missed):6}")

# The report: a list of lines, joined at the end
lines = ["# The back door this week", "", "There were burglars at the door on two nights. Please repair the lamp.", "", "| Night | Times |", "| --- | --- |"]
for name, times, what in alarms(4):
    lines.append(f"| {name} | {times} |")
lines += ["", "What we don't know: if it was the same person."]
print()
print("\n".join(lines))
