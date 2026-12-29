"""A smaller game than yours: one row with six squares. Who has two next to each other wins. Two people, or one who plays both."""


def free_places(row: list[str]) -> list[int]:
    free = []
    for place in range(len(row)):
        if row[place] == " ":
            free.append(place)
    return free


def all_pairs() -> list[tuple[int, int]]:
    pairs = []
    for place in range(5):              # five pairs: (0, 1), (1, 2), (2, 3), (3, 4), (4, 5)
        pairs.append((place, place + 1))
    return pairs


def winner(row: list[str]) -> str | None:
    for a, b in all_pairs():
        if row[a] != " " and row[a] == row[b]:
            return row[a]
    return None


row = [" "] * 6
player = "X"
for place in [2, 3, 0, 5, 1]:           # what the two of them play
    row[place] = player
    print("|".join(row), "   free:", free_places(row), "   winner:", winner(row))
    if player == "X":
        player = "O"
    else:
        player = "X"

print("The pairs:", all_pairs())
print("Two free squares next to each other:", winner([" ", " ", "X", "O", "X", "O"]))
