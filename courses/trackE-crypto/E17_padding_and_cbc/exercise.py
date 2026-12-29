"""E17: padding, and decrypting CBC.

Three functions. Run the file to try them:  py exercise.py
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py and aes_block.py are in the folder above this one

from aes_block import decrypt_block
from toolbox import xor


def pad(data: bytes) -> bytes:
    """Fill up the last block, so that the length is a multiple of 16. Each new byte is the number of bytes that you add.

        pad(b"yellow taxi")        ->  b"yellow taxi", and behind it 5 bytes with the value 5
        pad(b"sixteen letters!")   ->  b"sixteen letters!", and behind it 16 bytes with the value 16
    """
    # FILLMEIN hint: how many bytes are missing? bytes([5]) * 5 makes five bytes with the value 5
    raise NotImplementedError("FILLMEIN")


def unpad(data: bytes) -> bytes:
    """Take the padding away again. raise ValueError("wrong padding") if data can't be the result of pad:

        * its length is 0, or no multiple of 16
        * the last byte is 0, or more than 16
        * the last byte is 5 (for example), but not all of the last 5 bytes are 5
    """
    # FILLMEIN hint: data[-1] is the last byte, data[-5:] are the last 5, and data[:-5] is everything before them
    raise NotImplementedError("FILLMEIN")


def cbc_decrypt(data: bytes, key: bytes, start: bytes) -> bytes:
    """Decrypt data (its length is a multiple of 16), and take the padding away.

    start is the start value: 16 bytes that take the place of "the encrypted block before the first one".
    """
    # FILLMEIN hint: decrypt the block, then XOR it with the encrypted block before it. Then this block is "the one before"
    raise NotImplementedError("FILLMEIN")


def main() -> None:
    print(pad(b"yellow taxi"))
    print(unpad(pad(b"yellow taxi")))
    with open("report.hex", encoding="utf-8") as file:
        message = bytes.fromhex(file.read())
    # The start value isn't secret: it's sent along, in front of the message
    print(cbc_decrypt(message[16:], b"night shift 2026", message[:16]).decode("utf-8"))


if __name__ == "__main__":
    main()
