"""C6i, version B, part 1: a playlist with the buttons Next, Previous and Remove.

    p = Playlist()
    p.add("rain")
    p.add("sun")
    p.add("snow")
    p.current()         # "rain": the first song is the current one
    p.next()            # "sun"
    p.remove_current()  # "sun" is gone, and now "snow" is the current one
    p.songs()           # ["rain", "snow"]

Rules:
  * Songs live in Nodes, not in a Python list, tuple, dict or set.
  * add, current, next, previous and remove_current need only a few steps, no matter how many songs there are.
    The grader counts .next and .prev.
  * Only songs() may walk through the nodes, and it returns a normal list.

Try it:  py b1_playlist.py
"""


class Node:
    """GIVEN, don't edit (the grader swaps in a version that counts .next and .prev)."""

    def __init__(self, value: str) -> None:
        self.value = value
        self.prev: "Node | None" = None
        self.next: "Node | None" = None


class Playlist:
    def __init__(self) -> None:
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def add(self, song: str) -> None:
        """Put a song at the end. The first song of an empty playlist becomes the current one."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def current(self) -> str | None:
        """The current song, or None when the playlist is empty."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def next(self) -> str | None:
        """Go one song on, and return the song that's current now. At the last song (or when it's empty) nothing moves."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def previous(self) -> str | None:
        """Go one song back, and return the song that's current now. At the first song (or when it's empty) nothing moves."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def remove_current(self) -> str | None:
        """Take the current song out, and return it (None when the playlist is empty).
        Then the song after it is the current one. Was it the last song? Then the one before it."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def songs(self) -> list[str]:
        """A list of all songs, from the first to the last."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")


if __name__ == "__main__":
    p = Playlist()
    for song in ("rain", "sun", "snow"):
        p.add(song)
    print(p.current(), p.next())             # rain sun
    print(p.remove_current(), p.current())   # sun snow
    print(p.songs())                         # ['rain', 'snow']
