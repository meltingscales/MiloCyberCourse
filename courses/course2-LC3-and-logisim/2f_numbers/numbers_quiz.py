"""2f: binary, hex, two's complement, and LC-3 machine code.

Computers only have bits. Before you write LC-3, get fast at reading them.
Work these out on paper FIRST, then check with Python's REPL: bin(11), hex(200), int("1011", 2), int("x3000"[1:], 16)
LC-3 writes hex as x3000 (Python writes 0x3000; either style is accepted here).
Delete the `FILLMEIN = None` line when done.
"""
FILLMEIN = None

BIN_1011_TO_DEC = FILLMEIN           # 1011 (binary) in decimal, as a number
DEC_200_TO_HEX = FILLMEIN            # 200 in hex, as a string like "x1F"
HEX_3000_TO_DEC = FILLMEIN           # x3000 in decimal (it's where LC-3 programs start)
BIN_11010110_TO_HEX = FILLMEIN       # as a string like "x1F". Hint: each group of 4 bits is one hex digit
NEG_ONE_16BIT_HEX = FILLMEIN         # -1 as a 16-bit two's complement number, in hex (string)
FOUR_BIT_1011_SIGNED = FILLMEIN      # 1011 read as a 4-bit TWO'S COMPLEMENT number, in decimal
NEG_6_8BIT_BINARY = FILLMEIN         # -6 as an 8-bit two's complement number, as a string of 8 bits
IMM5_MIN = FILLMEIN                  # smallest number that fits in LC-3's 5-bit signed immediate (ADD R1, R1, #?)
IMM5_MAX = FILLMEIN                  # largest number that fits in it
ENCODE_ADD_R1_R2_3 = FILLMEIN        # the machine code for  ADD R1, R2, #3  as hex (string). Use the ISA table!
DECODE_X5020 = FILLMEIN              # what instruction is x5020? (string, written like "ADD R1, R2, #3")
