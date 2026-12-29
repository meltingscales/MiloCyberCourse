"""5o: visitors, a blocklist, and open ports.

Run it:  py exercise.py     The lines at the bottom try your functions. Behind each one you see what it should print.
"""


def count_visitors(addresses: list[str]) -> int:
    """How many DIFFERENT addresses are in the list?"""
    raise NotImplementedError("FILLMEIN")


def blocked_visitors(addresses: list[str], blocklist: list[str]) -> list[str]:
    """Which addresses are on the blocklist? Both parameters are lists.

    Give back a sorted list, with each address only once.
    """
    raise NotImplementedError("FILLMEIN")


def split_ports(services: list[tuple[str, bool]]) -> tuple[list[str], list[str]]:
    """services is a list of tuples (name, is_open), like [("ssh", True), ("telnet", False)].

    Give back two values: the list of the open names, and the list of the closed names. Keep the order.
    """
    # FILLMEIN hint: start with two empty lists. In the for line, you can unpack each tuple into two names.
    raise NotImplementedError("FILLMEIN")


visitors = ["192.0.2.7", "198.51.100.4", "192.0.2.7", "203.0.113.50", "192.0.2.7"]
print(count_visitors(visitors))                                        # 3
print(blocked_visitors(visitors, ["203.0.113.50", "192.0.2.7", "192.0.2.99"]))   # ['192.0.2.7', '203.0.113.50']
is_open, is_closed = split_ports([("ssh", True), ("telnet", False), ("https", True)])
print(is_open)                                                         # ['ssh', 'https']
print(is_closed)                                                       # ['telnet']
