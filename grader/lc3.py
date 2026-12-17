"""A small LC-3 assembler + simulator, used by the auto-grader. You can use it too:

    python grader/lc3.py run  courses/course2-LC3-and-logisim/2g_add/add.asm --set R1=3 --set R2=4
    python grader/lc3.py run  hello.asm --trace            # print every instruction as it runs
    python grader/lc3.py run  shout.asm --input "hi there\n"
    python grader/lc3.py asm  add.asm                       # show the machine code, line by line

It understands the standard syntax from Patt & Patel's textbook (and LC3Tools):
ADD AND NOT BR[n][z][p] JMP RET JSR JSRR LD LDI LDR LEA ST STI STR TRAP,
the trap aliases GETC OUT PUTS IN PUTSP HALT, and .ORIG .FILL .BLKW .STRINGZ .END.

Traps are handled directly in Python (there is no operating system image), so
TRAP only supports the six standard vectors x20-x25.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import deque
from dataclasses import dataclass, field

OPCODES = {
    "ADD": 0b0001, "AND": 0b0101, "NOT": 0b1001, "JMP": 0b1100, "RET": 0b1100, "JSR": 0b0100, "JSRR": 0b0100,
    "LD": 0b0010, "LDI": 0b1010, "LDR": 0b0110, "LEA": 0b1110, "ST": 0b0011, "STI": 0b1011, "STR": 0b0111,
    "TRAP": 0b1111, "RTI": 0b1000,
}
TRAP_ALIASES = {"GETC": 0x20, "OUT": 0x21, "PUTS": 0x22, "IN": 0x23, "PUTSP": 0x24, "HALT": 0x25}
DIRECTIVES = {".ORIG", ".FILL", ".BLKW", ".STRINGZ", ".END"}
BR_RE = re.compile(r"^BR(N?Z?P?)$", re.IGNORECASE)
TOKEN_RE = re.compile(r'"(?:[^"\\]|\\.)*"|[^\s,]+')
IN_PROMPT = "Input a character> "


class AsmError(Exception):
    """Assembly failed; message starts with the line number."""


class LC3Error(Exception):
    """The program did something the simulator can't continue from."""


def is_instruction(word: str) -> bool:
    w = word.upper()
    return w in OPCODES or w in TRAP_ALIASES or w in DIRECTIVES or bool(BR_RE.match(w))


def strip_comment(line: str) -> str:
    in_string, escaped = False, False
    for i, ch in enumerate(line):
        if in_string:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
        elif ch == '"':
            in_string = True
        elif ch == ";":
            return line[:i]
    return line


def parse_number(tok: str) -> int | None:
    t = tok.strip()
    neg = t.startswith("-")
    if neg:
        t = t[1:]
    try:
        if t.startswith("#"):
            value = int(t[1:], 10)
            return -value if neg else value
        if t[:2].lower() == "0x":
            value = int(t[2:], 16)
        elif t[:1] in "xX" and len(t) > 1:
            value = int(t[1:], 16)
        elif t[:1] in "bB" and len(t) > 1 and set(t[1:]) <= {"0", "1"}:
            value = int(t[1:], 2)
        else:
            value = int(t, 10)
    except ValueError:
        return None
    return -value if neg else value


def unescape(literal: str) -> str:
    body = literal[1:-1]
    return bytes(body, "utf-8").decode("unicode_escape")


@dataclass
class Line:
    number: int
    text: str
    label: str | None
    op: str | None
    args: list[str]
    address: int = 0


@dataclass
class Program:
    blocks: list[tuple[int, list[int]]]            # (origin, words)
    symbols: dict[str, int]
    listing: list[tuple[int, int, str]] = field(default_factory=list)  # (address, word, source)

    @property
    def start(self) -> int:
        return self.blocks[0][0]


def _tokenize(text: str, number: int) -> Line:
    tokens = TOKEN_RE.findall(strip_comment(text))
    label = None
    if tokens and not is_instruction(tokens[0]):
        label = tokens.pop(0).rstrip(":")
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", label):
            raise AsmError(f"line {number}: '{label}' is not a valid label or instruction")
    op = tokens.pop(0).upper() if tokens else None
    if op is not None and not is_instruction(op):
        raise AsmError(f"line {number}: unknown instruction '{op}'")
    return Line(number, text.rstrip(), label, op, tokens)


def _size(line: Line) -> int:
    if line.op is None or line.op in (".ORIG", ".END"):
        return 0
    if line.op == ".BLKW":
        count = parse_number(line.args[0]) if line.args else None
        if count is None or count < 1:
            raise AsmError(f"line {line.number}: .BLKW needs a positive count")
        return count
    if line.op == ".STRINGZ":
        if not line.args or not line.args[0].startswith('"'):
            raise AsmError(f'line {line.number}: .STRINGZ needs a "quoted string"')
        return len(unescape(line.args[0])) + 1
    return 1


def assemble(source: str) -> Program:
    lines = [_tokenize(t, n) for n, t in enumerate(source.splitlines(), start=1)]

    # pass 1: addresses and labels
    symbols: dict[str, int] = {}
    address, origin_seen, ended = None, False, False
    for line in lines:
        if ended:
            break
        if line.op == ".ORIG":
            value = parse_number(line.args[0]) if line.args else None
            if value is None:
                raise AsmError(f"line {line.number}: .ORIG needs an address like x3000")
            address, origin_seen = value & 0xFFFF, True
            continue
        if line.op == ".END":
            ended = True
            continue
        if line.op is None and line.label is None:
            continue  # blank line or comment
        if not origin_seen:
            raise AsmError(f"line {line.number}: code before .ORIG (start with  .ORIG x3000)")
        if line.label:
            key = line.label.upper()
            if key in symbols:
                raise AsmError(f"line {line.number}: label '{line.label}' defined twice")
            symbols[key] = address
        line.address = address
        address += _size(line)
    if not origin_seen:
        raise AsmError("line 1: no .ORIG found (start with  .ORIG x3000)")

    # pass 2: encode
    blocks: list[tuple[int, list[int]]] = []
    listing = []
    current: list[int] | None = None
    for line in lines:
        if line.op == ".END":
            break
        if line.op == ".ORIG":
            current = []
            blocks.append((parse_number(line.args[0]) & 0xFFFF, current))
            continue
        if line.op is None:
            continue
        words = _encode(line, symbols)
        for i, word in enumerate(words):
            listing.append((line.address + i, word, line.text if i == 0 else ""))
        current.extend(words)
    return Program(blocks, symbols, listing)


def _reg(tok: str, line: Line) -> int:
    m = re.fullmatch(r"[Rr]([0-7])", tok)
    if not m:
        raise AsmError(f"line {line.number}: expected a register R0-R7, got '{tok}'")
    return int(m.group(1))


def _imm(tok: str, bits: int, line: Line, signed: bool = True) -> int:
    value = parse_number(tok)
    if value is None:
        raise AsmError(f"line {line.number}: expected a number like #5 or x1F, got '{tok}'")
    lo, hi = (-(1 << (bits - 1)), (1 << (bits - 1)) - 1) if signed else (0, (1 << bits) - 1)
    if not lo <= value <= hi:
        raise AsmError(f"line {line.number}: {tok} doesn't fit in {bits} bits ({lo}..{hi})")
    return value & ((1 << bits) - 1)


def _offset(tok: str, bits: int, line: Line, symbols: dict[str, int]) -> int:
    if tok.upper() in symbols:
        value = symbols[tok.upper()] - (line.address + 1)
        lo, hi = -(1 << (bits - 1)), (1 << (bits - 1)) - 1
        if not lo <= value <= hi:
            raise AsmError(f"line {line.number}: label '{tok}' is too far away ({value} words; max {lo}..{hi})")
        return value & ((1 << bits) - 1)
    if parse_number(tok) is None:
        raise AsmError(f"line {line.number}: unknown label '{tok}'")
    return _imm(tok, bits, line)


def _need(line: Line, count: int):
    if len(line.args) != count:
        raise AsmError(f"line {line.number}: {line.op} takes {count} operand(s), got {len(line.args)}")


def _encode(line: Line, symbols: dict[str, int]) -> list[int]:
    op, a = line.op, line.args
    if op == ".FILL":
        _need(line, 1)
        if a[0].upper() in symbols:
            return [symbols[a[0].upper()]]
        value = parse_number(a[0])
        if value is None or not -32768 <= value <= 65535:
            raise AsmError(f"line {line.number}: .FILL needs a 16-bit number or a label")
        return [value & 0xFFFF]
    if op == ".BLKW":
        return [0] * parse_number(a[0])
    if op == ".STRINGZ":
        return [ord(c) & 0xFFFF for c in unescape(a[0])] + [0]
    if op in TRAP_ALIASES:
        _need(line, 0)
        return [0xF000 | TRAP_ALIASES[op]]
    m = BR_RE.match(op)
    if m:
        _need(line, 1)
        flags = m.group(1).upper() or "NZP"
        nzp = (4 if "N" in flags else 0) | (2 if "Z" in flags else 0) | (1 if "P" in flags else 0)
        return [(nzp << 9) | _offset(a[0], 9, line, symbols)]
    code = OPCODES[op] << 12
    if op in ("ADD", "AND"):
        _need(line, 3)
        dr, sr1 = _reg(a[0], line), _reg(a[1], line)
        if re.fullmatch(r"[Rr][0-7]", a[2]):
            return [code | dr << 9 | sr1 << 6 | _reg(a[2], line)]
        return [code | dr << 9 | sr1 << 6 | 1 << 5 | _imm(a[2], 5, line)]
    if op == "NOT":
        _need(line, 2)
        return [code | _reg(a[0], line) << 9 | _reg(a[1], line) << 6 | 0x3F]
    if op == "JMP":
        _need(line, 1)
        return [code | _reg(a[0], line) << 6]
    if op == "RET":
        _need(line, 0)
        return [code | 7 << 6]
    if op == "JSR":
        _need(line, 1)
        return [code | 1 << 11 | _offset(a[0], 11, line, symbols)]
    if op == "JSRR":
        _need(line, 1)
        return [code | _reg(a[0], line) << 6]
    if op in ("LD", "LDI", "LEA", "ST", "STI"):
        _need(line, 2)
        return [code | _reg(a[0], line) << 9 | _offset(a[1], 9, line, symbols)]
    if op in ("LDR", "STR"):
        _need(line, 3)
        return [code | _reg(a[0], line) << 9 | _reg(a[1], line) << 6 | _imm(a[2], 6, line)]
    if op == "TRAP":
        _need(line, 1)
        return [code | _imm(a[0], 8, line, signed=False)]
    if op == "RTI":
        return [code]
    raise AsmError(f"line {line.number}: can't encode {op}")


def sext(value: int, bits: int) -> int:
    value &= (1 << bits) - 1
    return value - (1 << bits) if value & (1 << (bits - 1)) else value


def signed(word: int) -> int:
    return sext(word, 16)


class LC3:
    def __init__(self):
        self.mem = [0] * 65536
        self.reg = [0] * 8
        self.pc = 0x3000
        self.n, self.z, self.p = False, True, False
        self.halted = False
        self.output: list[str] = []
        self.input: deque[str] = deque()
        self.steps = 0
        self.trace = False

    # ---------- setup ----------
    def load(self, program: Program):
        for origin, words in program.blocks:
            for i, word in enumerate(words):
                self.mem[(origin + i) & 0xFFFF] = word
        self.pc = program.start

    def set_reg(self, index: int, value: int):
        self.reg[index] = value & 0xFFFF

    def feed(self, text: str):
        self.input.extend(text)

    @property
    def out(self) -> str:
        return "".join(self.output)

    # ---------- execution ----------
    def _setcc(self, value: int):
        value &= 0xFFFF
        self.n, self.z, self.p = bool(value & 0x8000), value == 0, value != 0 and not value & 0x8000

    def _write(self, dr: int, value: int):
        self.reg[dr] = value & 0xFFFF
        self._setcc(value)

    def run(self, max_steps: int = 1_000_000):
        while not self.halted:
            if self.steps >= max_steps:
                raise LC3Error(
                    f"did not HALT within {max_steps:,} instructions (infinite loop? forgot HALT?)"
                )
            self.step()
        return self

    def step(self):
        pc = self.pc
        ir = self.mem[pc]
        self.pc = (pc + 1) & 0xFFFF
        self.steps += 1
        op = ir >> 12
        dr = (ir >> 9) & 7
        sr1 = (ir >> 6) & 7
        if op == 0b0001 or op == 0b0101:  # ADD / AND
            b = sext(ir, 5) if ir & 0x20 else self.reg[ir & 7]
            a = self.reg[sr1]
            self._write(dr, a + b if op == 0b0001 else a & b)
        elif op == 0b1001:  # NOT
            self._write(dr, ~self.reg[sr1])
        elif op == 0b0000:  # BR
            if (ir & 0x800 and self.n) or (ir & 0x400 and self.z) or (ir & 0x200 and self.p):
                self.pc = (self.pc + sext(ir, 9)) & 0xFFFF
        elif op == 0b1100:  # JMP / RET
            self.pc = self.reg[sr1]
        elif op == 0b0100:  # JSR / JSRR
            target = (self.pc + sext(ir, 11)) & 0xFFFF if ir & 0x800 else self.reg[sr1]
            self.reg[7] = self.pc
            self.pc = target
        elif op == 0b0010:  # LD
            self._write(dr, self.mem[(self.pc + sext(ir, 9)) & 0xFFFF])
        elif op == 0b1010:  # LDI
            self._write(dr, self.mem[self.mem[(self.pc + sext(ir, 9)) & 0xFFFF]])
        elif op == 0b0110:  # LDR
            self._write(dr, self.mem[(self.reg[sr1] + sext(ir, 6)) & 0xFFFF])
        elif op == 0b1110:  # LEA (no condition codes in the 3rd edition ISA)
            self.reg[dr] = (self.pc + sext(ir, 9)) & 0xFFFF
        elif op == 0b0011:  # ST
            self.mem[(self.pc + sext(ir, 9)) & 0xFFFF] = self.reg[dr]
        elif op == 0b1011:  # STI
            self.mem[self.mem[(self.pc + sext(ir, 9)) & 0xFFFF]] = self.reg[dr]
        elif op == 0b0111:  # STR
            self.mem[(self.reg[sr1] + sext(ir, 6)) & 0xFFFF] = self.reg[dr]
        elif op == 0b1111:  # TRAP
            self.reg[7] = self.pc
            self._trap(ir & 0xFF, pc)
        else:
            raise LC3Error(f"x{pc:04X}: instruction x{ir:04X} ({'RTI' if op == 0b1000 else 'reserved opcode'}) is not supported")
        if self.trace:
            regs = " ".join(f"R{i}=x{r:04X}" for i, r in enumerate(self.reg))
            cc = "N" if self.n else "Z" if self.z else "P"
            print(f"x{pc:04X}  x{ir:04X}  {regs}  CC={cc}", file=sys.stderr)

    def _getc(self, pc: int) -> int:
        if not self.input:
            raise LC3Error(f"x{pc:04X}: the program asked for input (GETC/IN) but there is none left")
        return ord(self.input.popleft())

    def _trap(self, vector: int, pc: int):
        if vector == 0x20:  # GETC
            self.reg[0] = self._getc(pc)
        elif vector == 0x21:  # OUT
            self.output.append(chr(self.reg[0] & 0xFF))
        elif vector == 0x22:  # PUTS
            addr = self.reg[0]
            for _ in range(65536):
                word = self.mem[addr]
                if word == 0:
                    break
                self.output.append(chr(word & 0xFF))
                addr = (addr + 1) & 0xFFFF
        elif vector == 0x23:  # IN
            self.output.append(IN_PROMPT)
            self.reg[0] = self._getc(pc)
            self.output.append(chr(self.reg[0]))
        elif vector == 0x24:  # PUTSP
            addr = self.reg[0]
            while self.mem[addr]:
                word = self.mem[addr]
                self.output.append(chr(word & 0xFF))
                if word >> 8:
                    self.output.append(chr(word >> 8))
                addr = (addr + 1) & 0xFFFF
        elif vector == 0x25:  # HALT
            self.halted = True
        else:
            raise LC3Error(f"x{pc:04X}: TRAP x{vector:02X} is not a standard trap (x20-x25)")


def run_source(source: str, regs: dict[int, int] | None = None, memory: dict[int, int] | None = None,
               stdin: str = "", max_steps: int = 1_000_000, trace: bool = False) -> LC3:
    machine = LC3()
    machine.load(assemble(source))
    for index, value in (regs or {}).items():
        machine.set_reg(index, value)
    for address, value in (memory or {}).items():
        machine.mem[address & 0xFFFF] = value & 0xFFFF
    machine.feed(stdin)
    machine.trace = trace
    return machine.run(max_steps)


def _main(argv=None):
    parser = argparse.ArgumentParser(description="Tiny LC-3 assembler + simulator")
    sub = parser.add_subparsers(dest="cmd", required=True)
    run = sub.add_parser("run", help="assemble and run a .asm file")
    run.add_argument("file")
    run.add_argument("--set", action="append", default=[], metavar="R1=5",
                     help="set a register before running (decimal, #5, or x1F); repeatable")
    run.add_argument("--mem", action="append", default=[], metavar="x4000=7", help="set a memory word; repeatable")
    run.add_argument("--input", default="", help=r'keyboard input for GETC/IN, e.g. "hi\n"')
    run.add_argument("--trace", action="store_true", help="print every instruction executed")
    run.add_argument("--max-steps", type=int, default=1_000_000)
    asm = sub.add_parser("asm", help="assemble and show the machine code")
    asm.add_argument("file")
    args = parser.parse_args(argv)

    source = open(args.file, encoding="utf-8").read()
    try:
        if args.cmd == "asm":
            program = assemble(source)
            for address, word, text in program.listing:
                print(f"x{address:04X}  x{word:04X}  {word:016b}  {text.strip()}")
            return 0
        regs = {}
        for item in args.set:
            name, _, value = item.partition("=")
            regs[_reg(name.strip(), Line(0, "", None, None, []))] = parse_number(value)
        memory = {parse_number(k): parse_number(v) for k, v in (m.partition("=")[::2] for m in args.mem)}
        stdin = args.input.encode().decode("unicode_escape")
        machine = run_source(source, regs, memory, stdin, args.max_steps, args.trace)
    except (AsmError, LC3Error) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if machine.out:
        print("---- console output ----")
        print(machine.out)
        print("------------------------")
    print(f"halted after {machine.steps} instructions")
    for i, value in enumerate(machine.reg):
        print(f"R{i} = x{value:04X} = {signed(value):6d}")
    return 0


if __name__ == "__main__":
    sys.exit(_main())
