"""A robot in a small room collects keys. It has walls, steps, and a way back in time. There are no crates here: those are your part."""

STEPS = {"N": (0, -1), "S": (0, 1), "W": (-1, 0), "E": (1, 0)}
WALLS = {(2, 0), (2, 1)}                    # inside. Around the room (4 wide, 3 high) there's a wall, too


def step(state: dict, letter: str) -> dict:
    """The state after this step. If there's a wall, it's the old state."""
    x, y = state["robot"]
    dx, dy = STEPS[letter]
    place = (x + dx, y + dy)
    inside = 0 <= place[0] and place[0] < 4 and 0 <= place[1] and place[1] < 3
    if not inside or place in WALLS:
        return state
    keys = set(state["keys"])               # a copy, so that the old state keeps its keys
    keys.discard(place)                     # if a key was there, the robot has it now
    return {"robot": place, "keys": keys}


history = [{"robot": (1, 0), "keys": {(1, 1), (3, 2)}}]
for letter in "ESSEE":
    before = history[-1]
    after = step(before, letter)
    if after == before:
        print(letter, "is blocked. The robot stays at", before["robot"])
    else:
        history.append(after)
        print(letter, "to", after["robot"], "  keys left:", sorted(after["keys"]))

print("Undo, until we're back at the start:")
while len(history) > 1:
    history.pop()
    print("  at", history[-1]["robot"], "  keys left:", sorted(history[-1]["keys"]))
