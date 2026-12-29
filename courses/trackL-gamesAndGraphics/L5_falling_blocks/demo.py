"""A shelf as a list of rows. Texts stand for things, and "" is an empty place."""

shelf = [
    ["", "", "", ""],
    ["cup", "", "", "jar"],
    ["box", "box", "tin", "lid"],
]


def show(shelf: list[list[str]]) -> None:
    for row in shelf:
        line = ""
        for thing in row:
            line = line + (thing or ".").ljust(5)
        print("  " + line.rstrip())


print("row 1, column 3:", shelf[1][3])
shelf[1][2] = "pot"
show(shelf)

print("Which rows have a free place?")
for y in range(len(shelf)):
    print("  row", y, "" in shelf[y])

print("shelf[-1] is the last row:", shelf[-1])

print("Two new rows, made the wrong way:")
wrong = [[""] * 3] * 2                  # the same row, twice
wrong[0][1] = "cup"
show(wrong)

print("Two new rows, made the right way:")
right = []
for _ in range(2):
    right.append([""] * 3)              # each round makes a new list
right[0][1] = "cup"
show(right)

print("A shape, as in a mirror (left and right change places):")
corner = [(0, 0), (0, 1), (1, 1)]
mirrored = []
for x, y in corner:
    mirrored.append((1 - x, y))
print(" ", corner, "becomes", mirrored)
