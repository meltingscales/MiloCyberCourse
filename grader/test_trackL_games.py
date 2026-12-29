"""trackL, L1 to L7: the learner's rules get many boards, and their answers are compared with the reference or with the rule itself.

No test opens a window. Every message shows one small example: the call, what should come back, and what came back.
"""
import copy
import math
import random
import sys
import time
import traceback

import pytest

from helpers import check_answers, learner, load_module, reference

C = "trackL-gamesAndGraphics"
P = "courses/trackL-gamesAndGraphics"
L1 = f"{P}/L1_tic_tac_toe/tictactoe.py"
L2 = f"{P}/L2_never_loses/computer.py"
L3 = f"{P}/L3_crates/crates.py"
L4 = f"{P}/L4_mines/mines.py"
L5 = f"{P}/L5_falling_blocks/blocks.py"
L6 = f"{P}/L6_bricks/bricks.py"
L7 = f"{P}/L7_life/life.py"
LESSONS = ["L1_tic_tac_toe", "L2_never_loses", "L3_crates", "L4_mines", "L5_falling_blocks", "L6_bricks", "L7_life"]


# ---------------- tools ----------------
class Endless(Exception):
    pass


class watch:
    """with watch(rel): run the learner's code. A crash becomes one line with the line number, and a loop without an end is stopped.
    (The same idea as in test_trackC_data_structures.py, with other messages.)"""

    def __init__(self, rel: str, seconds: float = 10):
        self.path, self.root, self.doing, self.seconds = str(learner(rel)), str(learner("courses")), "", seconds

    def __enter__(self):
        self.old = sys.gettrace()
        if self.old is None:    # (a debugger uses the same hook: then there's no time limit)
            deadline = time.monotonic() + self.seconds

            def tracer(frame, event, arg):
                if not frame.f_code.co_filename.startswith(self.root):
                    return None
                if time.monotonic() > deadline:
                    raise Endless
                return tracer

            sys.settrace(tracer)
        return self

    def __exit__(self, kind, err, tb):
        sys.settrace(self.old)
        if err is None or isinstance(err, (NotImplementedError, AssertionError)) or not isinstance(err, Exception):
            return False        # fine, not written yet, or pytest's own
        lines = [f.lineno for f in traceback.extract_tb(tb) if f.filename == self.path]
        where = f"line {lines[-1]}: " if lines else ""
        if isinstance(err, Endless):
            text = f"{where}it didn't end after {self.seconds:.0f} seconds. Is there a loop that never stops?"
        elif isinstance(err, RecursionError):
            text = f"{where}a function calls itself without an end. Does it stop when the game is over, and does each call get a fuller board?"
        else:
            text = f"{where}{type(err).__name__}: {err}"
        pytest.fail(f"{self.doing}: {text}" if self.doing else text, pytrace=False)


def short(value) -> str:
    text = "{" + ", ".join(repr(v) for v in sorted(value)) + "}" if isinstance(value, set) and value else repr(value)
    return text if len(text) <= 170 else text[:160] + " ...(more)"


def call(w, module, name, *values, label=""):
    """Call one of the learner's functions. It must not change what it gets. label: the call for the message, if the values are too long."""
    before = copy.deepcopy(values)
    w.doing = label or f"{name}({', '.join(short(v) for v in values if not isinstance(v, random.Random))})"
    got = getattr(module, name)(*values)
    for old, new in zip(before, values):
        assert isinstance(new, random.Random) or old == new, \
            f"{w.doing}: the function changed what it was given. It was {short(old)}, and afterwards it's {short(new)}"
    return got


def wrong(w, expected, got, tip="") -> str:
    if got is None and expected is not None:
        tip = "None means: there's no return on the way that Python took through your function"
    return f"{w.doing} should give {short(expected)}, but it gave {short(got)}" + (f". {tip}" if tip else "")


def same(w, expected, got, tip=""):
    """The same value of the same kind (True isn't 1, and a list isn't a tuple)."""
    assert type(got) is type(expected) and got == expected, wrong(w, expected, got, tip)


def same_cells(w, expected, got, kind, tip=""):
    """A list or set of cells, in any order, and nothing twice."""
    names = {list: "a list", set: "a set"}
    assert isinstance(got, kind), wrong(w, expected, got, f"It has to be {names[kind]}")
    odd = [cell for cell in got if type(cell) is not tuple]
    assert not odd, f"{w.doing}: there's {short(odd[0])} in it. Each one has to be a tuple with round brackets, like {short(next(iter(expected)) if expected else (0, 0))}"
    missing, extra = sorted(set(expected) - set(got)), sorted(set(got) - set(expected))
    about = "; ".join(f"{what}: {short(cells)}" for what, cells in (("missing", missing), ("too much", extra)) if cells)
    assert not about, f"{w.doing} isn't right. {about}" + (f". {tip}" if tip else "")
    assert len(got) == len(expected), f"{w.doing}: something is in the list twice: {short(got)}"


def load_both(rel):
    """(learner's module, reference module). A file that imports another one of its track gets the one from its own repo."""
    def load(path):
        before, folders = set(sys.modules), list(sys.path)
        try:
            return load_module(path)
        finally:
            sys.path[:] = folders
            sys.modules.pop("tictactoe", None)
            for name in set(sys.modules) - before:
                if C in str(getattr(sys.modules[name], "__file__", "")) and not name.startswith("milo_"):
                    del sys.modules[name]
    ref = load(reference(rel))
    return load(learner(rel)), ref


@pytest.mark.parametrize("rel", [
    pytest.param(f"{P}/{lesson}/quiz.txt", id=lesson[:2], marks=pytest.mark.item(C, f"{lesson[:2]}", "quick quiz", files=[f"{P}/{lesson}/quiz.txt"]))
    for lesson in LESSONS])
def test_quiz(note, rel):
    note(f"{check_answers(rel)} answers correct")


# ---------------- L1: tic-tac-toe ----------------
def all_boards(ref, smallest_free=0):
    """Every board that can come up in a real game, X first: {the board as a tuple: whose turn it is}."""
    found, todo = {}, [((" ",) * 9, "X")]
    while todo:
        board, player = todo.pop()
        if board in found:
            continue
        found[board] = player
        if ref.winner(list(board)) is None:
            for square in range(9):
                if board[square] == " ":
                    todo.append(((*board[:square], player, *board[square + 1:]), ref.other(player)))
    return {b: p for b, p in found.items() if b.count(" ") >= smallest_free}


def some_boards(ref, number=250):
    boards = sorted(all_boards(ref))
    return [list(b) for b in random.Random(1).sample(boards, number)]


@pytest.mark.item(C, "L1", "Tic-tac-toe: free squares and legal moves", files=[L1])
def test_L1_squares(note):
    mine, ref = load_both(L1)
    with watch(L1) as w:
        for board in [["X", " ", "O", " ", "X", " ", " ", "O", " "], [" "] * 9, ["X"] * 4 + ["O"] * 5, *some_boards(ref, 60)]:
            same(w, ref.free_squares(board), call(w, mine, "free_squares", board))
        for board in [["X", " ", "O", " ", "X", " ", " ", "O", " "], *some_boards(ref, 30)]:
            for square in range(9):
                same(w, ref.is_legal(board, square), call(w, mine, "is_legal", board, square))
            for square in (-1, 9, 12, -9):
                w.doing = f"is_legal({board}, {square})"
                try:
                    got = mine.is_legal(board, square)
                except IndexError:
                    raise AssertionError(f"{w.doing} should give False, but it stopped with an IndexError. Ask first if the number is on the board")
                same(w, False, got, "Remember what board[-1] is (5i)" if square < 0 else "")
    note("free squares and legal moves are right")


@pytest.mark.item(C, "L1", "Tic-tac-toe: who won?", files=[L1])
def test_L1_winner(note):
    mine, ref = load_both(L1)
    with watch(L1) as w:
        lines = call(w, mine, "all_lines")
        assert isinstance(lines, (list, tuple, set)), wrong(w, ref.all_lines(), lines)
        got, right = {tuple(sorted(line)) for line in lines}, {tuple(sorted(line)) for line in ref.all_lines()}
        assert not got - right, f"all_lines() has {sorted(got - right)[0]} in it, and that isn't a line on the board. Compare it with the picture"
        assert not right - got, f"all_lines() is missing {sorted(right - got)[0]}. There are 3 rows, 3 columns and 2 diagonals"
        for line in ref.all_lines():                    # each line, for each player
            for player in "XO":
                board = [" "] * 9
                for square in line:
                    board[square] = player
                same(w, player, call(w, mine, "winner", board))
        for board in [[" "] * 9, ["X", "X", "O", "O", "O", "X", "X", "O", "X"], *some_boards(ref)]:
            same(w, ref.winner(board), call(w, mine, "winner", board), "Three free squares aren't a win" if board.count(" ") > 6 else "")
    note("all 8 lines are found, for both players")


@pytest.mark.item(C, "L1", "Tic-tac-toe: a draw", files=[L1])
def test_L1_draw(note):
    mine, ref = load_both(L1)
    full = [list(b) for b in all_boards(ref) if " " not in b]
    won = [b for b in full if ref.winner(b)]
    with watch(L1) as w:
        for board in [*(b for b in full if not ref.winner(b)), *won, *some_boards(ref, 60), [" "] * 9]:
            same(w, ref.is_draw(board), call(w, mine, "is_draw", board),
                 "The board is full, but somebody has won with the last move" if board in won else "")
    note("a full board with a winner isn't a draw")


# ---------------- L2: an opponent that never loses ----------------
def load_L2():
    """The learner's computer.py works with the reference's L1, so a mistake in L1 is only reported once."""
    try:
        mine, ref = load_both(L2)
    except (ImportError, SyntaxError) as err:
        pytest.fail(f"computer.py needs your tictactoe.py from L1, and that can't be read: {err}", pytrace=False)
    for name in ("free_squares", "is_draw", "other", "winner"):
        setattr(mine, name, getattr(ref, name))
    return mine, ref


@pytest.mark.item(C, "L2", "The computer: win at once, or block", files=[L2])
def test_L2_quick(note):
    mine, ref = load_L2()
    boards = [(list(b), p) for b, p in sorted(all_boards(ref).items()) if " " in b and ref.winner(list(b)) is None]
    boards = [(["O", " ", " ", " ", "X", " ", " ", "X", "O"], "O"), ([" ", "X", "X", "O", "O", " ", " ", " ", " "], "X"), *random.Random(2).sample(boards, 300)]
    with watch(L2) as w:
        for board, player in boards:
            for who in (player, ref.other(player)):
                same(w, ref.winning_square(board, who), call(w, mine, "winning_square", board, who))
        for seed, (board, player) in enumerate(boards):
            right = ref.quick_move(list(board), player, random.Random(seed))
            got = call(w, mine, "quick_move", board, player, random.Random(seed))
            if ref.winning_square(board, player) is not None:
                tip = f"{player} can win at once here"
            elif ref.winning_square(board, ref.other(player)) is not None:
                tip = f"{ref.other(player)} would win there, so {player} has to block. (And 0 is a square, too: ask for None)"
            else:
                tip = "Nobody can win at once, so it has to be   rng.choice(free_squares(board))   , called once"
            same(w, right, got, tip)
    note("it wins when it can, and blocks when it has to")


@pytest.mark.item(C, "L2", "The computer: looking ahead to the end", files=[L2])
def test_L2_value(note):
    mine, ref = load_L2()
    boards = sorted((b for b in all_boards(ref).items() if b[0].count(" ") <= 5), key=lambda b: (b[0].count(" "), b[0]))
    chosen = [(list(b), p) for b, p in random.Random(3).sample(boards, 160)]
    chosen.sort(key=lambda b: b[0].count(" "))          # the small problems first: their messages are easier to follow
    with watch(L2) as w:
        for board, player in chosen:
            for me in "XO":
                over = ref.winner(board) or ref.is_draw(board)
                tip = ("The game is over here, so nobody has to be asked" if over else
                       f"It's {player}'s turn, and we think for {me}. " + ("So the best answer counts" if player == me else "So the worst answer for me counts"))
                same(w, ref.value(list(board), player, me), call(w, mine, "value", board, player, me), tip)
    note("the value is right on 160 boards")


@pytest.mark.item(C, "L2", "The computer: it never loses", files=[L2])
def test_L2_never_loses(note):
    mine, ref = load_L2()
    boards = sorted(b for b in all_boards(ref).items() if 1 <= b[0].count(" ") <= 5 and ref.winner(list(b[0])) is None)
    with watch(L2) as w:
        for board, player in random.Random(4).sample(boards, 80):
            right, got = ref.best_move(list(board), player), call(w, mine, "best_move", list(board), player)
            tip = "It has to be the number of a free square"
            if got in ref.free_squares(board):
                after = {}
                for square in (right, got):
                    board_after = list(board)
                    board_after[square] = player
                    after[square] = ref.value(board_after, ref.other(player), player)
                tip = (f"Both are worth {after[got]} for {player}. Then take the smaller number" if after[got] == after[right] else
                       f"For {player}, square {right} is worth {after[right]}, but {got} only {after[got]}")
            same(w, right, got, tip)
    known, games = {}, 0                                # without the stopwatch, which makes it slow: three first moves, and every game that can follow

    def play(board):
        nonlocal games
        for square in ref.free_squares(board):
            after = list(board)
            after[square] = "X"
            assert ref.winner(after) != "X", f"your program (O) lost. The last board: {after}"
            if ref.is_draw(after):
                games += 1
                continue
            key = tuple(after)
            if key not in known:
                known[key] = mine.best_move(list(after), "O")
                assert known[key] in ref.free_squares(after), f"best_move({after}, 'O') gave {known[key]!r}, and that isn't a free square"
            after[known[key]] = "O"
            if ref.winner(after) is None:
                play(after)
            else:
                games += 1

    for first in (0, 1, 4):
        board = [" "] * 9
        board[first] = "X"
        known[tuple(board)] = answer = mine.best_move(list(board), "O")
        board[answer] = "O"
        play(board)
    note(f"{games} games played against it, and not one lost")


# ---------------- L3: crates ----------------
def rooms(number=80):
    """Small random rooms. The player isn't in a wall, and isn't on a crate."""
    rng = random.Random(5)
    for _ in range(number):
        inside = [(x, y) for x in range(1, 6) for y in range(1, 5)]
        rng.shuffle(inside)
        walls = {(x, y) for x in range(7) for y in range(6) if x in (0, 6) or y in (0, 5)} | set(inside[:4])
        yield {"walls": walls, "goals": set(inside[4:7])}, {"player": inside[7], "crates": set(inside[8:11])}


def around_player(level, state, direction, ref):
    front = ref.next_place(state["player"], direction)
    behind = ref.next_place(front, direction)

    def what(place):
        return "a wall" if place in level["walls"] else "a crate" if place in state["crates"] else "nothing"
    return f"In front of the player ({front}) is {what(front)}" + (f", and behind that ({behind}) is {what(behind)}" if front in state["crates"] else "")


def simple(state):
    return {"player": state["player"], "crates": sorted(state["crates"])}


@pytest.mark.item(C, "L3", "Crates: may I go there?", files=[L3])
def test_L3_can_move(note):
    mine, ref = load_both(L3)
    with watch(L3) as w:
        for place in ((3, 1), (0, 0), (7, 12)):
            for direction in ref.DIRECTIONS:
                same(w, ref.next_place(place, direction), call(w, mine, "next_place", place, direction))
        for level, state in rooms():
            for direction in ref.DIRECTIONS:
                right, got = ref.can_move(level, state, direction), call(w, mine, "can_move", level, state, direction)
                assert got is right, f"can_move(level, state, '{direction}') should give {right}, but it gave {got!r}. {around_player(level, state, direction, ref)}"
    note("walls, crates, and crates that are stuck")


@pytest.mark.item(C, "L3", "Crates: move, push, and keep the old state", files=[L3])
def test_L3_move(note):
    mine, ref = load_both(L3)
    with watch(L3) as w:
        for level, state in rooms():
            for direction in ref.DIRECTIONS:
                before, right = copy.deepcopy(state), ref.move(level, state, direction)
                w.doing = f"move(level, state, '{direction}')"
                got = mine.move(level, state, direction)
                assert state == before, (f"move(level, state, '{direction}') changed the OLD state, so undo can't bring it back. "
                                         "Copy the crates with set(state[\"crates\"]), and make a new dictionary")
                assert isinstance(got, dict) and set(got) == {"player", "crates"}, \
                    f"move should give back a dictionary with the keys player and crates, but it gave {short(got)}"
                assert got["player"] == right["player"] and set(got["crates"]) == right["crates"], \
                    f"move(level, state, '{direction}') should give {simple(right)}, but it gave {simple(got)}. {around_player(level, state, direction, ref)}"
                assert isinstance(got["crates"], set), f"the crates have to stay a set, but they're a {type(got['crates']).__name__} now"
    note("each step gives a new state, and the old one stays")


@pytest.mark.item(C, "L3", "Crates: solved, and undo", files=[L3])
def test_L3_solved_undo(note):
    mine, ref = load_both(L3)
    with watch(L3) as w:
        for level, state in rooms(30):
            where = lambda crates: f"is_solved(level, state), with goals at {sorted(level['goals'])} and crates at {sorted(crates)}"  # noqa: E731
            same(w, ref.is_solved(level, state), call(w, mine, "is_solved", level, state, label=where(state["crates"])))
            goals = sorted(level["goals"])
            for crates, tip in ((set(goals), "There's a crate on every goal"), (set(goals[:2]) | {(9, 9)}, "One crate isn't on a goal yet")):
                done = {"player": state["player"], "crates": crates}
                same(w, ref.is_solved(level, done), call(w, mine, "is_solved", level, done, label=where(crates)), tip)
        for length in (4, 2, 1):
            history = [{"player": (n, 1), "crates": {(5, 5)}} for n in range(length)]
            right = history[:-1] or history[:1]
            w.doing = f"undo(history) with {length} state{'s' if length > 1 else ''}"
            mine.undo(history)
            assert history == right, (f"{w.doing}: {len(right)} should be left, and there are {len(history)}. "
                                      + ("The first state always stays" if length == 1 else "Take away only the last one, and change the list itself"))
    note("solved, and back again")


# ---------------- L4: mines ----------------
def fields(number=40, seed=6):
    rng = random.Random(seed)
    for _ in range(number):
        width, height = rng.randint(3, 9), rng.randint(3, 8)
        cells = [(x, y) for x in range(width) for y in range(height)]
        yield width, height, set(rng.sample(cells, rng.randint(1, max(1, len(cells) // 6))))


@pytest.mark.item(C, "L4", "Mines: the cells around a cell", files=[L4])
def test_L4_neighbors(note):
    mine, ref = load_both(L4)
    with watch(L4) as w:
        for width, height in ((5, 4), (3, 7), (1, 1), (1, 5), (2, 2)):
            for x, y in sorted(((x, y) for x in range(width) for y in range(height)), key=lambda c: c != (1, 1)):
                same_cells(w, ref.neighbors(x, y, width, height), call(w, mine, "neighbors", x, y, width, height), list,
                           f"The board is {width} wide and {height} high, so x goes from 0 to {width - 1} and y from 0 to {height - 1}")
        for width, height, mines in fields(20):
            for x in range(width):
                for y in range(height):
                    same(w, ref.count_mines(mines, x, y, width, height), call(w, mine, "count_mines", mines, x, y, width, height))
    note("8 in the middle, 5 at an edge, 3 in a corner")


@pytest.mark.item(C, "L4", "Mines: hiding them", files=[L4])
def test_L4_place(note):
    mine, ref = load_both(L4)
    with watch(L4) as w:
        used = set()
        for seed in range(60):
            rng = random.Random(seed)
            first = (seed % 5, seed % 4)
            got = call(w, mine, "place_mines", 5, 4, 6, first, rng)
            assert isinstance(got, set), wrong(w, {(1, 0), (4, 2)}, got, "It has to be a set of cells")
            assert len(got) == 6, f"{w.doing} should give a set with 6 mines, but there are {len(got)}"
            outside = sorted(cell for cell in got if cell not in {(x, y) for x in range(5) for y in range(4)})
            assert not outside, f"{w.doing} put a mine at {outside[0]}, and that isn't on a board that's 5 wide and 4 high"
            assert first not in got, f"{w.doing} put a mine at {first}. That's the player's first click, so it has to stay free"
            assert mine.place_mines(5, 4, 6, first, random.Random(seed)) == got, \
                f"{w.doing}: the same seed gave two different boards. Use only the generator rng, and not random itself"
            used |= got
        assert len(used) == 20, f"in 60 games, there was never a mine at {sorted({(x, y) for x in range(5) for y in range(4)} - used)[0]}. Does your list have every cell of the board?"
        full = call(w, mine, "place_mines", 3, 3, 8, (1, 1), random.Random(1))
        assert len(full) == 8 and (1, 1) not in full, f"{w.doing}: with 8 mines on 9 cells, only (1, 1) stays free"
    note("the right number, and never under the first click")


@pytest.mark.item(C, "L4", "Mines: open an empty area", files=[L4])
def test_L4_open(note):
    mine, ref = load_both(L4)
    with watch(L4) as w:
        for width, height, mines in [(5, 4, {(4, 0)}), (4, 1, {(3, 0)}), (30, 30, {(0, 0)}), *fields()]:
            for start in sorted({(x, y) for x in range(width) for y in range(height)} - mines)[::max(1, width * height // 12)]:
                number = ref.count_mines(mines, *start, width, height)
                got = call(w, mine, "open_cells", mines, start, width, height)
                assert not isinstance(got, set) or not got & mines, \
                    f"{w.doing} opened {short(got & mines)}, and that's a mine. Only a cell with the number 0 opens the cells around it"
                same_cells(w, ref.open_cells(mines, start, width, height), got, set,
                           f"The cell {start} has the number {number}, so " + ("only this one opens" if number else "all around it opens, and so on, up to the cells with a number"))
    note("empty areas open up to the numbers, and never a mine")


@pytest.mark.item(C, "L4", "Mines: won?", files=[L4])
def test_L4_won(note):
    mine, ref = load_both(L4)
    with watch(L4) as w:
        for width, height, mines in [(3, 2, {(2, 0)}), *fields(15)]:
            board = {(x, y) for x in range(width) for y in range(height)}
            safe = sorted(board - mines)
            for opened, tip in ((set(safe), "Every cell without a mine is open"), (set(safe[1:]), f"The cell {safe[0]} isn't open yet"), (set(), "Nothing is open yet"),
                                (board, "The mines are open, too"), (set(safe[1:]) | {min(mines)}, f"One mine is open, and {safe[0]} isn't")):
                same(w, ref.is_won(mines, opened, width, height), call(w, mine, "is_won", mines, opened, width, height), tip)
    note("won only when everything else is open")


# ---------------- L5: falling blocks ----------------
SHAPES = [(4, [(0, 1), (1, 1), (2, 1), (3, 1)]), (2, [(0, 0), (1, 0), (0, 1), (1, 1)]), (3, [(1, 0), (0, 1), (1, 1), (2, 1)]), (3, [(2, 0), (0, 1), (1, 1), (2, 1)])]


def drawing(well) -> str:
    return " / ".join("".join("#" if color else "." for color in row) for row in well)


def wells(number=60):
    rng = random.Random(7)
    for _ in range(number):
        width, height = rng.randint(4, 7), rng.randint(4, 8)
        yield [["red" if y > 1 and rng.random() < 0.5 else "" for _ in range(width)] for y in range(height)]


@pytest.mark.item(C, "L5", "Falling blocks: move and turn a shape", files=[L5])
def test_L5_shapes(note):
    mine, ref = load_both(L5)
    with watch(L5) as w:
        for size, cells in SHAPES:
            for dx, dy in ((0, 1), (-2, 0), (3, 5)):
                same_cells(w, ref.moved(cells, dx, dy), call(w, mine, "moved", cells, dx, dy), list)
            turned = cells
            for _ in range(4):
                right = ref.turn(turned, size)
                same_cells(w, right, call(w, mine, "turn", turned, size), list, "Clockwise: what's at the top goes to the right")
                turned = right
    note("four turns, and it looks as at the start")


@pytest.mark.item(C, "L5", "Falling blocks: is there room?", files=[L5])
def test_L5_fits(note):
    mine, ref = load_both(L5)
    empty = [[""] * 5 for _ in range(4)]
    empty_bottom_full = [[""] * 5 for _ in range(3)] + [["red"] * 5]
    cases = [(empty, [(0, 0), (4, 3)], ""), (empty, [(-1, 2)], "x is -1: that's left of the well"), (empty, [(5, 0)], "The well is 5 wide, so x goes from 0 to 4"),
             (empty, [(2, 4)], "The well has 4 rows, so y goes from 0 to 3"), (empty, [(2, -1), (2, 0)], "Above the well is allowed"),
             (empty_bottom_full, [(2, -1), (2, 0)], "Above the well is allowed. And well[-1] is the LAST row, so don't look into it"),
             (empty, [(-1, -1)], "Above the well, but too far to the left"), (empty_bottom_full, [(2, 2), (2, 3)], "There's already a color at (2, 3)")]
    rng = random.Random(8)
    for well in wells():
        size, cells = rng.choice(SHAPES)
        cases += [(well, ref.moved(cells, x, y), "") for x in range(-2, 6, 2) for y in range(-2, 8, 2)]
    with watch(L5) as w:
        for well, cells, tip in cases:
            w.doing = f"fits(well, {cells}), with the well {drawing(well)}"
            before = copy.deepcopy(well)
            try:
                got = mine.fits(well, cells)
            except IndexError:
                raise AssertionError(f"{w.doing} should give {ref.fits(well, cells)}, but it stopped with an IndexError. Ask for the walls and the floor before you look into well[y][x]")
            same(w, ref.fits(well, cells), got, tip)
            assert well == before, f"{w.doing}: the well has changed. fits only looks"
    note("walls, floor, other blocks, and the space above")


@pytest.mark.item(C, "L5", "Falling blocks: land and clear rows", files=[L5])
def test_L5_rows(note):
    mine, ref = load_both(L5)
    with watch(L5) as w:
        for well in wells(20):
            for cells in ([(0, 0), (1, 0)], [(2, -1), (2, 0)], [(3, 1)]):
                a, b = copy.deepcopy(well), copy.deepcopy(well)
                w.doing = f"land(well, {cells}, 'blue'), with the well {drawing(well)}"
                ref.land(a, cells, "blue")
                mine.land(b, cells, "blue")
                assert a == b, f"{w.doing}: afterwards the well should be {drawing(a)}, but it's {drawing(b)}" + \
                    (". Leave out the cells above the well: well[-1] is the last row" if cells[0][1] < 0 else "")
        for number, well in enumerate(wells(40)):
            well = [[f"c{number}" if color else "" for color in row] for row in well]
            width = len(well[0])
            for y in random.Random(number).sample(range(len(well)), number % 5):
                well[y] = [f"full{y}"] * width
            w.doing = f"clear_rows(well), with the well {drawing(well)}"
            right, full = ref.clear_rows(copy.deepcopy(well))
            got = mine.clear_rows(copy.deepcopy(well))
            assert isinstance(got, tuple) and len(got) == 2, f"{w.doing} should give back two things: the new well, and how many rows were full. It gave {short(got)}"
            new, count = got
            assert count == full, f"{w.doing}: {full} rows are full, but it says {count!r}"
            assert isinstance(new, list) and len(new) == len(well), f"{w.doing}: there were {len(well)} rows, and now there are {len(new) if isinstance(new, list) else new!r}. Each row that goes out needs a new empty one at the top"
            assert new == right, f"{w.doing}: afterwards it should be {drawing(right)}, but it's {drawing(new)}"
            assert len({id(row) for row in new}) == len(new), (f"{w.doing}: some of the new rows are the same list, under two numbers. If a block lands in one of them, it's in the others, too. "
                                                              "Make a new list for each row (part 4 of the page)")
    note("rows go out, and the rest falls down")


@pytest.mark.item(C, "L5", "Falling blocks: points", files=[L5])
def test_L5_points(note):
    mine, ref = load_both(L5)
    with watch(L5) as w:
        for level in (1, 2, 7):
            for full in range(5):
                same(w, ref.points(full, level), call(w, mine, "points", full, level))
    note("points")


# ---------------- L6: bricks ----------------
def close(w, right, got, tip=""):
    """Two numbers, with room for rounding."""
    assert isinstance(got, (tuple, list)) and len(got) == 2, f"{w.doing} should give back two numbers, but it gave {short(got)}"
    assert all(isinstance(n, (int, float)) for n in got) and all(math.isclose(a, b, abs_tol=0.01) for a, b in zip(right, got)), \
        f"{w.doing} should give {tuple(round(n, 2) for n in right)}, but it gave {tuple(round(n, 2) if isinstance(n, (int, float)) else n for n in got)}" + (f". {tip}" if tip else "")


@pytest.mark.item(C, "L6", "Bricks: fly, and bounce off the walls", files=[L6])
def test_L6_fly(note):
    mine, ref = load_both(L6)
    with watch(L6) as w:
        for values in ((100, 50, 200, -40, 0.5), (0, 0, 300, 300, 1), (10, 380, -90, -120, 0.1), (7, 7, 100, 100, 0)):
            close(w, ref.fly(*values), call(w, mine, "fly", *values), "The way is the speed times the time")
        for left, top in ((200, 100), (-3, 100), (395, 100), (200, -2), (-3, -2), (395, -4), (0, 0), (390, 50)):
            for vx, vy in ((120, 80), (-120, 80), (120, -80), (-120, -80)):
                ball = (left, top, 10, 10)
                right = ref.bounce_walls(ball, vx, vy, 400)
                out = [side for side, sticks in (("on the left", left < 0), ("on the right", left > 390), ("at the top", top < 0)) if sticks]
                tip = ("It's inside the field, or only touches a wall, so nothing changes" if not out else
                       "It sticks out " + " and ".join(out) + (", but it's already on its way back, so it must not turn around again (part 2)" if right == (vx, vy) else ""))
                close(w, right, call(w, mine, "bounce_walls", ball, vx, vy, 400), tip)
    note("speed times time, and three walls")


@pytest.mark.item(C, "L6", "Bricks: do two boxes overlap?", files=[L6])
def test_L6_overlap(note):
    mine, ref = load_both(L6)
    brick = (100, 50, 60, 20)
    boxes = [(120, 55, 10, 10), (0, 55, 10, 10), (300, 55, 10, 10), (120, 0, 10, 10), (120, 200, 10, 10), (95, 45, 10, 10), (155, 65, 10, 10), (90, 55, 10, 10), (160, 55, 10, 10),
             (120, 40, 10, 10), (120, 70, 10, 10), (90, 40, 80, 40), (155, 45, 10, 10), (125, 40, 5, 60)]
    rng = random.Random(9)
    boxes += [(rng.randint(80, 170), rng.randint(30, 80), rng.randint(4, 30), rng.randint(4, 30)) for _ in range(150)]
    with watch(L6) as w:
        for box in boxes:
            for a, b in ((box, brick), (brick, box)):
                touching = box[0] in (brick[0] - box[2], 160) or box[1] in (brick[1] - box[3], 70)
                same(w, ref.overlap(a, b), call(w, mine, "overlap", a, b), "They only touch at the edge, and that doesn't count" if touching and not ref.overlap(a, b) else "")
    note("beside, above, touching, and one in the other")


@pytest.mark.item(C, "L6", "Bricks: which side, and the paddle", files=[L6])
def test_L6_angles(note):
    mine, ref = load_both(L6)
    brick = (100, 50, 60, 20)
    with watch(L6) as w:
        for ball in ((95, 55, 12, 12), (157, 55, 12, 12), (120, 40, 12, 12), (120, 67, 12, 12), (98, 40, 12, 12), (90, 58, 12, 12), (155, 41, 12, 12)):
            wide = min(ball[0] + 12, 160) - max(ball[0], 100)
            high = min(ball[1] + 12, 70) - max(ball[1], 50)
            same(w, ref.hit_side(ball, brick), call(w, mine, "hit_side", ball, brick), f"The piece that they share is {wide} wide and {high} high")
        for paddle_left, width in ((100, 80), (0, 90)):
            for part in (0.5, 1, 0, 0.75, 0.25, 0.9, 1.1, -0.1):
                middle = paddle_left + part * width
                tip = "The middle of the paddle: straight up" if part == 0.5 else "The ball is a bit outside: still 60 degrees" if not 0 <= part <= 1 else \
                    "Up is minus. And math.sin wants radians, so use math.radians" if part in (0, 1) else "The angle grows evenly from the middle to the end"
                close(w, ref.off_the_paddle(middle, paddle_left, width, 300), call(w, mine, "off_the_paddle", middle, paddle_left, width, 300), tip)
    note("the angle depends on the place, the speed stays the same")


# ---------------- L7: life ----------------
def colonies(number=30):
    rng = random.Random(10)
    for _ in range(number):
        width, height = rng.randint(4, 9), rng.randint(4, 9)
        yield {(x, y) for x in range(width) for y in range(height) if rng.random() < 0.35}, width, height


@pytest.mark.item(C, "L7", "Life: around the edge", files=[L7])
def test_L7_around(note):
    mine, ref = load_both(L7)
    with watch(L7) as w:
        for width, height in ((6, 4), (3, 5)):
            for x, y in sorted(((x, y) for x in range(width) for y in range(height)), key=lambda c: c != (1, 1)):
                same_cells(w, ref.around(x, y, width, height), call(w, mine, "around", x, y, width, height), list,
                           f"The board is {width} wide and {height} high, and what goes out on one side comes in on the other")
        for alive, width, height in colonies(12):
            for x in range(width):
                for y in range(height):
                    same(w, ref.count_alive(alive, x, y, width, height), call(w, mine, "count_alive", alive, x, y, width, height), "The cell itself doesn't count")
    note("always 8, also in a corner")


@pytest.mark.item(C, "L7", "Life: the next generation", files=[L7])
def test_L7_generation(note):
    mine, ref = load_both(L7)
    with watch(L7) as w:
        for is_alive in (True, False):
            for count in range(9):
                got = call(w, mine, "lives_next", is_alive, count)
                same(w, ref.lives_next(is_alive, count), got, "" if isinstance(got, bool) else "Python doesn't read   count == 2 or 3   like a person. Write   count == 2 or count == 3")
        blinker = {(2, 1), (2, 2), (2, 3)}
        for alive, width, height in [(blinker, 6, 6), (set(), 5, 5), ({(0, 0), (1, 0), (0, 1), (1, 1)}, 6, 6), *colonies()]:
            right = ref.next_generation(alive, width, height)
            w.doing = f"next_generation({short(alive)}, {width}, {height})"
            before = set(alive)
            got = mine.next_generation(alive, width, height)
            assert alive == before, f"{w.doing}: the old set has changed. Then the cells that come later count wrong neighbors. Collect the new ones in a set of their own"
            same_cells(w, right, got, set)
    note("every cell looks at the old generation")


@pytest.mark.item(C, "L7", "Life: a picture made of text", files=[L7])
def test_L7_picture(note):
    mine, ref = load_both(L7)
    with watch(L7) as w:
        for values in ((["##", ".#"], 4, 2, 20, 20), (["#..", "..#"], 0, 0, 10, 10), ([], 3, 3, 9, 9), ([".O.", "###", "#"], 7, 8, 9, 10), (["....", "#", ".##"], 1, 5, 12, 6)):
            same_cells(w, ref.cells_from_picture(*values), call(w, mine, "cells_from_picture", *values), set, "left is for x, and top is for y")
    note("texts become cells")
