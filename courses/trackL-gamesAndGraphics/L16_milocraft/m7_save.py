"""L16, milestone 7: save the world into a text file, and read it again. Write the four functions, then save (K) and load (L):  py play.py

A saved world looks like this. You can read it, and so can everybody else:
    MiloCraft 1
    seed 7
    you 12.5 9 20.25
    bag stone 12
    bag empty
    block 3 8 7 air
    block 3 9 7 bricks
"""

FIRST = "MiloCraft 1"    # the first line of each file: what it is, and which version
WIDE, TALL = 48, 24      # x and z: 0 to 47, y: 0 to 23
LIMIT, SLOTS = 25, 8     # so many blocks in a slot, and so many slots in the bag


def changes(start, now):
    """What's different between the world at the start and the world now? A dictionary {place: block}.

    start and now are worlds: {(x, y, z): name}. A place that's only in `start` was dug away: it gets "air".
    A place that's new, or has another block now, gets the block of now. Everything that's the same is left out.
    """
    raise NotImplementedError("FILLMEIN")


def to_text(save):
    """The text of the file, one line for each thing, and "\\n" after every line, also after the last one.

    save is a dictionary: {"seed": 7, "you": (12.5, 9, 20.25), "bag": [["stone", 12], None], "blocks": {(3, 8, 7): "air"}}
    First FIRST, then seed, then you, then one line per slot of the bag (an empty one is "bag empty"), then the blocks, sorted by place.
    """
    raise NotImplementedError("FILLMEIN")


def whole_number(text, low, high):
    """Turn a text from the file into a whole number from low to high (both included).

    If it isn't a whole number, or it's too small or too big: raise ValueError with a message that has this text in it.
    """
    raise NotImplementedError("FILLMEIN")


def read_line(line, names):
    """Read one line of the file (not the first one). Returns two things: its first word, and what the line says.

    Don't trust it: somebody may have changed the file, or half of it may be gone. For everything else than these five, raise ValueError.
        seed 7                gives   "seed", 7                      a whole number from 0 to 999999
        you 12.5 9 20.25      gives   "you", (12.5, 9.0, 20.25)      the given your_place(three words) checks it, and makes the tuple
        bag empty             gives   "bag", None
        bag stone 12          gives   "bag", ["stone", 12]           a name from names, and a whole number from 1 to LIMIT
        block 3 8 7 air       gives   "block", ((3, 8, 7), "air")    a name from names, or "air"
    names: all blocks that exist (a set). In a place, x and z go from 0 to WIDE - 1, and y from 1 to TALL - 1: nobody changes the base at the bottom.
    line.split(" ") gives the words. Look at the first one, AND at how many there are.
    """
    raise NotImplementedError("FILLMEIN")


# ---------------- given ----------------
def your_place(words):
    """GIVEN: three words from the file become your place (x, y, z). Raises ValueError if one isn't a number, or if it's outside of the world."""
    x, y, z = [float(word) for word in words]
    if not (0 < x < WIDE and 0 < y < 100 and 0 < z < WIDE):  # "nan" isn't a number between two others either, so it's caught here
        raise ValueError("you would be outside of the world")
    return x, y, z


def from_text(text, names):
    """GIVEN: read the whole file with your read_line. Returns a save as in to_text, or raises ValueError. The message says in which line it is."""
    lines = text.splitlines()
    save = {"seed": None, "you": None, "bag": [], "blocks": {}}
    number = 1
    try:
        if not lines or lines[0] != FIRST:
            raise ValueError(f"the file should begin with {FIRST}")
        for number, line in enumerate(lines[1:], start=2):
            word, value = read_line(line, names)
            if word == "bag":
                save["bag"].append(value)
            elif word == "block":
                save["blocks"][value[0]] = value[1]
            elif save[word] is not None:
                raise ValueError(f"there's a second line with {word}")
            else:
                save[word] = value
        if save["seed"] is None or save["you"] is None or len(save["bag"]) != SLOTS:
            raise ValueError("the file ends too early")
    except ValueError as error:
        raise ValueError(f"line {number}: {error}") from None
    return save
