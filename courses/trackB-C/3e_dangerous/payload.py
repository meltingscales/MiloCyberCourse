"""3e part 1: exploit vuln.c's buffer overflow to get ACCESS GRANTED.

Read vuln.c carefully. `name` is 16 bytes and `is_admin` sits right after it in memory.
You need is_admin == 0x1337. Remember: ints are stored little-endian (least significant byte FIRST).

Hints: b"A" * 16 is 16 bytes. bytes([0x37]) is one byte. int.to_bytes(4, "little") exists.

    python3 payload.py | ./vuln
"""
import sys


def payload() -> bytes:
    # FILLMEIN
    raise NotImplementedError("FILLMEIN")


if __name__ == "__main__":
    sys.stdout.buffer.write(payload())
