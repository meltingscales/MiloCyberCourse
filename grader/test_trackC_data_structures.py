"""trackC: the learner's classes run against a plain Python model or the reference, and the building blocks count every step."""
import random
import sys
import time
import traceback
from collections import deque

import pytest

from helpers import check_answers, check_assessment, check_quiz, either, has_fillmein, learner, load_module, reference

C = "trackC-dataStructures"
P = "courses/trackC-dataStructures"
ACC = f"{P}/1a_classes/accounts.py"
STEPS = f"{P}/1b_counting_steps/steps.py"
FOLDERS = f"{P}/1c_recursion/folders.py"
DA = f"{P}/6a_dynamic_array/dynamic_array.py"
TUP = f"{P}/6b_tuples/tuples.py"
LL = f"{P}/6c_singly_linked/linked_list.py"
DQ = f"{P}/6d_doubly_linked/deque.py"
BST = f"{P}/6e_bst/bst.py"
BT = f"{P}/6f_btree/btree.py"
SNAKE = f"{P}/6g_snake/snake.py"
RPS = f"{P}/6h_rps_bot/rps_bot.py"

STORAGE_TYPES = (list, tuple, dict, set, deque)


# ---------------- messages a beginner can use ----------------
def show(values) -> str:
    """A list for a message: the whole list when it's short, else its first 10 values."""
    values = list(values)
    return repr(values) if len(values) <= 10 else repr(values[:10])[:-1] + f", ...] ({len(values)} values)"


class Endless(Exception):
    pass


class watch:
    """with watch(rel) as w: run the learner's code. `w.doing` says what is being tried, and goes in front of the message.

    A crash becomes one readable line with the line number in the learner's file, and a loop without an end is stopped.
    """

    def __init__(self, rel: str, doing: str = "", seconds: float = 20):
        self.path, self.doing, self.seconds = str(learner(rel)), doing, seconds

    def __enter__(self):
        self.old = sys.gettrace()
        if self.old is None:  # (a debugger uses the same hook: then there's no time limit)
            deadline = time.monotonic() + self.seconds

            def tracer(frame, event, arg):
                if frame.f_code.co_filename != self.path:
                    return None
                if time.monotonic() > deadline:
                    raise Endless
                return tracer

            sys.settrace(tracer)
        return self

    def __exit__(self, kind, err, tb):
        sys.settrace(self.old)
        if err is None or isinstance(err, NotImplementedError) or not isinstance(err, Exception):
            return False  # fine, not written yet, or pytest's own (fail, skip)
        if isinstance(err, AssertionError):
            if self.doing and self.doing not in str(err):
                pytest.fail(f"{self.doing}: {str(err).splitlines()[0]}", pytrace=False)
            return False
        lines = [f.lineno for f in traceback.extract_tb(tb) if f.filename == self.path]
        where = f"line {lines[-1]}: " if lines else ""
        if isinstance(err, Endless):
            text = f"{where}it didn't end after {self.seconds:.0f} seconds. Is there a loop that never stops, or a node that leads back to an earlier one?"
        elif isinstance(err, RecursionError):
            text = f"{where}a function calls itself without an end. Is there a case that returns without another call, and does every call get something smaller?"
        elif isinstance(err, AttributeError) and "NoneType" in str(err):
            text = f"{where}{err}. The thing in front of the dot is None: there is nothing at that place. Check for None first"
        else:
            text = f"{where}{type(err).__name__}: {err}"
        pytest.fail(f"{self.doing + ': ' if self.doing else ''}{text}", pytrace=False)


def must_raise(kind, what, action):
    """action() has to raise this exception. Any other one goes on to watch()."""
    try:
        got = action()
    except kind:
        return
    raise AssertionError(f"{what} should raise {kind.__name__}, but it gave {got!r}")


def no_builtin_storage(obj, what):
    for name, value in vars(obj).items():
        assert not isinstance(value, STORAGE_TYPES), \
            f"{what}.{name} is a {type(value).__name__}. Here you build the storage yourself, so no Python list, tuple, dict or set"


# ---------- quick quizzes ----------
LESSONS = ["1a_classes", "1b_counting_steps", "1c_recursion", "6a_dynamic_array", "6b_tuples", "6c_singly_linked", "6d_doubly_linked",
           "6e_bst", "6f_btree", "6g_snake", "6h_rps_bot"]


@pytest.mark.parametrize("rel", [
    pytest.param(f"{P}/{lesson}/quiz.txt", id="C" + lesson[:2], marks=pytest.mark.item(C, f"C{lesson[:2]}", "quick quiz", files=[f"{P}/{lesson}/quiz.txt"]))
    for lesson in LESSONS])
def test_C_quiz(note, rel):
    note(f"{check_answers(rel)} answers correct")


# ---------------- instrumented building blocks (swapped in for the learner's copies) ----------------
class CountingFixedArray:
    writes = 0

    def __init__(self, capacity):
        self._slots = [None] * capacity

    def __len__(self):
        return len(self._slots)

    def __getitem__(self, index):
        if not 0 <= index < len(self._slots):
            raise IndexError(index)
        return self._slots[index]

    def __setitem__(self, index, value):
        if not 0 <= index < len(self._slots):
            raise IndexError(index)
        CountingFixedArray.writes += 1
        self._slots[index] = value


def counting_node(*links, signature="value"):
    """A Node class whose link attributes (.next/.prev/.left/.right) count every read."""
    counter = {"reads": 0}

    def make_property(name):
        def get(self):
            counter["reads"] += 1
            return self.__dict__.get("_" + name)

        def set_(self, value):
            self.__dict__["_" + name] = value

        return property(get, set_)

    def __init__(self, value, next=None):
        setattr(self, signature, value)
        for name in links:
            setattr(self, name, None)
        if "next" in links and next is not None:
            self.next = next

    cls = type("Node", (), {"__init__": __init__, **{n: make_property(n) for n in links}})
    cls.counter = counter
    return cls


def raw(node, name):
    """Read a link without counting it."""
    return node.__dict__.get("_" + name)


def load_with(rel, root, **swaps):
    module = load_module(learner(rel) if root == "mine" else reference(rel))
    for name, value in swaps.items():
        setattr(module, name, value)
    return module


# ---------------- 1a classes ----------------
@pytest.mark.item(C, "C1a", "an account that locks itself", files=[ACC])
def test_C1a_account():
    mine, ref = load_with(ACC, "mine"), load_with(ACC, "ref")
    with watch(ACC) as w:
        for limit in (3, 1, 5):
            w.doing = f'a new Account("ada", {limit})'
            a, model = mine.Account("ada", limit), ref.Account("ada", limit)
            compare_account(a, model)
            rng, done = random.Random(limit), []
            calls = ["wrong_password"] * (limit + 1) + ["right_password", "unlock", "wrong_password", "right_password"]
            calls += [rng.choice(["wrong_password"] * 4 + ["right_password", "unlock"]) for _ in range(50)]
            for method in calls:
                done.append(method)
                w.doing = f'Account("ada", {limit}), after {", ".join(done[-6:])}' + (f" (the last 6 of {len(done)} calls)" if len(done) > 6 else "")
                got, expected = getattr(a, method)(), getattr(model, method)()
                if method == "right_password":
                    assert got == expected, f"right_password() should return {expected}, it returned {got!r}"
                compare_account(a, model)
        w.doing = 'Account("bob") without a limit'
        assert mine.Account("bob").limit == 3, "limit should be 3"
        w.doing = "two accounts, and one of them gets a wrong password"
        first, second = mine.Account("ada"), mine.Account("bob")
        first.wrong_password()
        assert (first.name, second.name) == ("ada", "bob"), "each account needs its own name: self.name"
        assert (first.failed, second.failed) == (1, 0), f"failed should be 1 and 0, it is {first.failed} and {second.failed}. Each object needs its own number: self.failed"


def compare_account(a, model):
    for name in ("name", "limit", "failed", "locked"):
        assert hasattr(a, name), f"the account has no `{name}`. Did you write self.{name} = ... in __init__?"
        assert getattr(a, name) == getattr(model, name), f"{name} should be {getattr(model, name)!r}, it is {getattr(a, name)!r}"


@pytest.mark.item(C, "C1a", "a list of accounts", files=[ACC])
def test_C1a_account_list():
    mod = load_with(ACC, "mine")
    with watch(ACC) as w:
        w.doing = "an empty AccountList"
        team = mod.AccountList()
        assert len(team) == 0, f"len() should be 0, it is {len(team)}"
        assert team.find("ada") is None, f'find("ada") should return None, it returned {team.find("ada")!r}'
        assert team.locked_names() == [], f"locked_names() should be [], it is {team.locked_names()!r}"
        accounts = [mod.Account(name, limit) for name, limit in (("cleo", 1), ("ada", 2), ("ben", 1))]
        for i, account in enumerate(accounts):
            w.doing = f"after {i + 1} x add()"
            team.add(account)
            assert len(team) == i + 1, f"len() should be {i + 1}, it is {len(team)}"
        w.doing = "a list with cleo, ada and ben"
        for account in accounts:
            assert team.find(account.name) is account, f'find("{account.name}") should return the account of {account.name}, the object itself'
        assert team.find("Zoe") is None, 'find("Zoe") should return None, because nobody has that name'
        assert team.locked_names() == [], f"nobody is locked yet, so locked_names() should be [], it is {team.locked_names()!r}"
        for account in accounts:
            account.wrong_password()
        w.doing = "cleo and ben are locked, ada isn't"
        assert team.locked_names() == ["cleo", "ben"], f'locked_names() should be ["cleo", "ben"], it is {team.locked_names()!r}'
        w.doing = "two AccountLists"
        assert len(mod.AccountList()) == 0, "a new AccountList isn't empty. Its list has to be made in __init__, with self."


# ---------------- 1b counting steps ----------------
class CountingNames:
    """The learner's CountingList, but the grader's own copy: it counts each name that's read."""

    def __init__(self, items):
        self._items, self.reads = list(items), 0

    def __len__(self):
        return len(self._items)

    def __getitem__(self, index):
        if isinstance(index, slice):
            raise TypeError("a slice like names[a:b] copies a part of the list, and each copy costs steps. Use names[i]")
        value = self._items[index]
        self.reads += 1
        return value


def names_for(n, rng):
    return [f"pc-{k:06}" for k in rng.sample(range(10 * n + 10), n)]


def check_steps(function, cases, allowed, advice, note):
    """cases: (names, wanted or None). Compare with the reference, and count the reads for the biggest one."""
    mine, ref = load_with(STEPS, "mine"), load_with(STEPS, "ref")
    with watch(STEPS) as w:
        for names, *wanted in cases:
            shown = ", ".join([show(names) if len(names) <= 10 else f"a list with {len(names):,} names", *map(repr, wanted)])
            w.doing = f"{function}({shown})"
            counted = CountingNames(names)
            got, expected = getattr(mine, function)(counted, *wanted), getattr(ref, function)(CountingNames(names), *wanted)
            assert got == expected, f"should return {expected!r}, it returned {got!r}"
            limit = allowed(len(names))
            assert counted.reads <= limit, f"the answer is right, but it read {counted.reads:,} names. At most {limit:,} are allowed for {len(names):,} names. {advice}"
        note(f"{counted.reads:,} steps for {len(names):,} names")


@pytest.mark.item(C, "C1b", "one after the other", files=[STEPS])
def test_C1b_position(note):
    rng = random.Random(1)
    big = names_for(2000, rng)
    cases = [(["web", "mail", "web"], "web"), (["web", "mail", "web"], "mail"), (["web"], "db"), ([], "db"), (["a", "b", "c"], "c"),
             (big, big[1500]), (big, "nobody")]
    check_steps("position", cases, lambda n: 3 * n + 10, "Go through the list once", note)


@pytest.mark.item(C, "C1b", "half, and half again", files=[STEPS])
def test_C1b_position_sorted(note):
    rng = random.Random(2)
    cases = [([], "a"), (["b"], "b"), (["b"], "a"), (["b"], "c"), (["a", "b"], "a"), (["a", "b"], "b"), (["a", "b"], "c")]
    for n in range(3, 12):
        names = sorted(names_for(n, rng))
        cases += [(names, name) for name in names] + [(names, "a"), (names, "z"), (names, names[n // 2] + "x")]
    big = sorted(names_for(4000, rng))
    cases += [(big, big[0]), (big, big[-1]), (big, big[1234]), (big, "nobody")]
    check_steps("position_sorted", cases, lambda n: 3 * n.bit_length() + 6, "Look in the middle, and throw away the half where the name can't be", note)


@pytest.mark.item(C, "C1b", "a double name", files=[STEPS])
def test_C1b_first_double(note):
    rng = random.Random(3)
    big = names_for(2000, rng)
    cases = [([],), (["a"],), (["a", "b"],), (["a", "a"],), (["a", "b", "c", "b", "a"],), (["c", "a", "b", "b", "c"],), (big + [big[700]],), (big,)]
    check_steps("first_double", cases, lambda n: 3 * n + 10, "Don't compare each name with every other one: remember the names you've seen in a set", note)


# ---------------- 1c recursion ----------------
def random_folder(rng, levels):
    folder = {}
    for i in range(rng.randint(0, 4)):
        if levels and rng.random() < 0.5:
            folder[f"dir{i}"] = random_folder(rng, levels - 1)
        else:
            folder[f"file{i}.{rng.choice(['log', 'txt', 'exe'])}"] = rng.randint(0, 900)
    return folder


def deep_folder(levels):
    folder = {"end.log": 7}
    for i in range(levels):
        folder = {f"d{i}": folder}
    return folder


@pytest.mark.item(C, "C1c", "folders in folders", files=[FOLDERS])
@pytest.mark.parametrize("function", ["total_size", "depth", "find_files"])
def test_C1c_folders(function):
    mine, ref = load_with(FOLDERS, "mine"), load_with(FOLDERS, "ref")
    rng = random.Random(4)
    cases = [{}, {"a.log": 5}, {"docs": {}}, {"a.txt": 5, "docs": {"b.log": 7}}, {"docs": {"b.log": 7, "old": {"c.log": 1}}, "a.log": 5},
             {"x": {"y": {"z": {}}}, "w": {}}, {"a.log": 0, "logs.log": {"b.txt": 3}}, *(random_folder(rng, 4) for _ in range(40)), deep_folder(60)]
    with watch(FOLDERS) as w:
        for folder in cases:
            args = [".log"] if function == "find_files" else []
            shown = ", ".join([repr(folder) if len(repr(folder)) < 160 else "a folder with many folders inside", *map(repr, args)])
            w.doing = f"{function}({shown})"
            before = repr(folder)
            got, expected = getattr(mine, function)(folder, *args), getattr(ref, function)(folder, *args)
            assert got == expected, f"should return {expected!r}, it returned {got!r}"
            assert repr(folder) == before, "the function changed the folder. It should only look"
            if function == "find_files":
                assert mine.find_files(folder, ".log") == expected, "the second call gives something else. Is the list of the first call used again? Make a new one inside the function"


# ---------------- 6a dynamic array ----------------
@pytest.mark.item(C, "C6a", "dynamic array: behavior", files=[DA])
def test_C6a_behavior():
    mod = load_with(DA, "mine", FixedArray=CountingFixedArray)
    with watch(DA) as w:
        w.doing = "a new DynamicArray()"
        arr, model = mod.DynamicArray(), []
        no_builtin_storage(arr, "DynamicArray")
        rng = random.Random(6)
        for step in range(600):
            op = rng.choice(["append"] * 4 + ["pop", "insert", "set", "get"])
            before, v = show(model), rng.randint(0, 99)
            if op == "append":
                w.doing = f"append({v}) on {before}"
                arr.append(v), model.append(v)
            elif op == "pop" and model:
                w.doing = f"pop() on {before}"
                expected, got = model.pop(), arr.pop()
                assert got == expected, f"should return {expected}, it returned {got!r}"
            elif op == "insert":
                i = rng.randint(0, len(model))
                w.doing = f"insert({i}, {v}) on {before}"
                arr.insert(i, v), model.insert(i, v)
            elif op in ("set", "get") and model:
                i = rng.randint(-len(model), len(model) - 1)
                w.doing = f"a[{i}] on {before}"
                if op == "set":
                    w.doing = f"a[{i}] = {v} on {before}"
                    arr[i] = model[i] = v
                got = arr[i]
                assert got == model[i], f"a[{i}] should be {model[i]}, it is {got!r}"
            assert len(arr) == len(model), f"len() should be {len(model)}, it is {len(arr)}"
            assert list(arr) == model, f"the values should be {show(model)}, they are {show(arr)}"
        no_builtin_storage(arr, "DynamicArray")
        for bad in (len(model), -len(model) - 1):
            w.doing = f"an array with {len(model)} values"
            must_raise(IndexError, f"a[{bad}]", lambda: arr[bad])
        w.doing = "taking all values out with pop()"
        while model:
            assert arr.pop() == model.pop(), "a wrong value came out"
        w.doing = "an empty array"
        must_raise(IndexError, "pop()", arr.pop)
        must_raise(IndexError, "a[0]", lambda: arr[0])


@pytest.mark.item(C, "C6a", "dynamic array: O(1) amortized append", files=[DA])
def test_C6a_amortized(note):
    mod = load_with(DA, "mine", FixedArray=CountingFixedArray)
    n = 5_000
    with watch(DA, f"{n:,} x append()"):
        arr = mod.DynamicArray()
        CountingFixedArray.writes = 0
        for i in range(n):
            arr.append(i)
            assert CountingFixedArray.writes <= 3.5 * (i + 1) + 10, (
                f"the first {i + 1} already needed {CountingFixedArray.writes} writes, and it gets worse. "
                "Everything is copied too often: when the array is full, DOUBLE its capacity")
        per = CountingFixedArray.writes / n
        assert arr.capacity < 2 * n + 2, f"a capacity of {arr.capacity:,} for {n:,} items is wasteful. Double it, and only when the array is full"
    note(f"{per:.2f} writes per append")


# ---------------- 6b tuples ----------------
@pytest.mark.item(C, "C6b", "tuples: questions", files=[TUP])
def test_C6b_quiz(note):
    note(f"{check_quiz(TUP)} answers correct")


@pytest.mark.item(C, "C6b", "tuple functions", files=[TUP])
def test_C6b_functions():
    mine, ref = load_with(TUP, "mine"), load_with(TUP, "ref")
    rng = random.Random(7)

    def compare(name, *args):
        w.doing = f"{name}({', '.join(show(a) if isinstance(a, list) else repr(a) for a in args)})"
        got, expected = getattr(mine, name)(*args), getattr(ref, name)(*args)
        assert type(got) is type(expected), f"should return a {type(expected).__name__}, it returned {got!r}"
        assert got == expected, f"should return {expected!r}, it returned {got!r}"

    with watch(TUP) as w:
        for numbers in ([3, 1, 2], [5], [-1, -5, 10, 0], [rng.randint(-99, 99) for _ in range(50)], (4, 4), [7, 9], [-3, -8]):
            compare("min_max", numbers)
        w.doing = "an empty list"
        must_raise(ValueError, "min_max([])", lambda: mine.min_max([]))
        for path in ([], [(1, 1)], [(0, 0), (0, 1), (0, 0)], [(rng.randint(0, 3), rng.randint(0, 3)) for _ in range(40)]):
            compare("count_visits", path)
        for args in [((2, 2), 5, 5), ((0, 0), 5, 5), ((4, 0), 5, 3), ((0, 0), 1, 1), ((3, 1), 4, 2), ((1, 0), 2, 6)]:
            compare("neighbors", *args)


# ---------------- 6c singly linked list ----------------
def limited(values, limit, what):
    """list(values), but a chain that leads back to an earlier node ends here, and not when the memory is full."""
    found = []
    for value in values:
        found.append(value)
        assert len(found) <= limit, f"{what} never ends: it starts with {found[:5]}. One node leads back to an earlier one"
    return found


@pytest.mark.item(C, "C6c", "singly linked list: behavior", files=[LL])
def test_C6c_behavior():
    mod = load_with(LL, "mine", Node=counting_node("next"))
    with watch(LL) as w:
        w.doing = "a new LinkedList()"
        ll, model = mod.LinkedList(), []
        rng = random.Random(8)
        for step in range(500):
            op = rng.choice(["push_front", "push_back", "push_back", "pop_front", "find", "remove", "reverse"])
            v, expected = rng.randint(0, 15), None
            args = () if op in ("pop_front", "reverse") else (v,)
            w.doing = f"{op}({v if args else ''}) on {show(model)}"
            if op == "pop_front" and not model:
                must_raise(IndexError, "pop_front()", ll.pop_front)
                continue
            got = getattr(ll, op)(*args)
            if op == "push_front":
                model.insert(0, v)
            elif op == "push_back":
                model.append(v)
            elif op == "pop_front":
                expected = model.pop(0)
            elif op in ("find", "remove"):
                expected = v in model
                if op == "remove" and expected:
                    model.remove(v)
            else:
                model.reverse()
            if expected is not None:
                assert got == expected, f"should return {expected}, it returned {got!r}"
            values = limited(ll, len(model) + 5, "the list")
            assert values == model, f"the list should be {show(model)} now, it is {show(values)}"
            assert len(ll) == len(model), f"len() should be {len(model)}, it is {len(ll)}. Change self._size too"
            last = model[-1] if model else None
            tail = ll.tail.value if ll.tail is not None else None
            assert tail == last, f"the values are right, but tail should {f'be the node with {last}' if model else 'be None'}, it {f'holds {tail}' if ll.tail is not None else 'is None'}"
        no_builtin_storage(ll, "LinkedList")


@pytest.mark.item(C, "C6c", "singly linked list: O(1) ends", files=[LL])
def test_C6c_big_o(note):
    Node = counting_node("next")
    mod = load_with(LL, "mine", Node=Node)
    n = 1500
    with watch(LL) as w:
        ll = mod.LinkedList()
        for op in ("push_back", "push_front", "pop_front", "len"):
            w.doing = f"{n:,} x {op}()"
            Node.counter["reads"] = 0
            for i in range(n):
                len(ll) if op == "len" else ll.pop_front() if op == "pop_front" else getattr(ll, op)(i)
            reads = Node.counter["reads"]
            assert reads <= 3 * n, f"it followed .next {reads:,} times. This has to work without walking through the list: use head, tail and _size"
    note("the ends are O(1)")


# ---------------- 6d doubly linked deque ----------------
@pytest.mark.item(C, "C6d", "doubly linked deque: behavior", files=[DQ])
def test_C6d_behavior():
    mod = load_with(DQ, "mine", Node=counting_node("next", "prev"))
    with watch(DQ) as w:
        w.doing = "a new Deque()"
        dq, model = mod.Deque(), []  # model: (value, node)
        rng = random.Random(9)
        for step in range(600):
            op = rng.choice(["push_front", "push_back", "pop_front", "pop_back", "remove_node"])
            before = show(v for v, _ in model)
            w.doing = f"{op}() on {before}"
            if op in ("push_front", "push_back"):
                w.doing = f"{op}({step}) on {before}"
                node = getattr(dq, op)(step)
                assert getattr(node, "value", None) == step, f"should return the new node, it returned {node!r}"
                model.insert(0 if op == "push_front" else len(model), (step, node))
            elif not model:
                if op != "remove_node":
                    must_raise(IndexError, f"{op}()", getattr(dq, op))
            elif op == "remove_node":
                value, node = model.pop(rng.randrange(len(model)))
                w.doing = f"remove_node(the node with {value}) on {before}"
                dq.remove_node(node)
            else:
                expected, got = model.pop(0 if op == "pop_front" else -1)[0], getattr(dq, op)()
                assert got == expected, f"should return {expected}, it returned {got!r}"
            values = [v for v, _ in model]
            forward = limited(dq, len(values) + 5, "the deque")
            assert forward == values, f"from the front it should be {show(values)}, it is {show(forward)}. Look at the .next links and at head"
            backward = limited(reversed(dq), len(values) + 5, "the deque from the back")
            assert backward == values[::-1], f"from the back it should be {show(values[::-1])}, it is {show(backward)}. Look at the .prev links and at tail"
            assert len(dq) == len(values), f"len() should be {len(values)}, it is {len(dq)}. Change self._size too"
        no_builtin_storage(dq, "Deque")


@pytest.mark.item(C, "C6d", "doubly linked deque: O(1) everything", files=[DQ])
def test_C6d_big_o():
    Node = counting_node("next", "prev")
    mod = load_with(DQ, "mine", Node=Node)
    n = 1500
    with watch(DQ, f"{2 * n:,} x push, on both ends") as w:
        dq = mod.Deque()
        nodes = [dq.push_back(i) for i in range(n)] + [dq.push_front(-i) for i in range(n)]
        for what, action, times in (("remove_node()", None, n), ("pop_front()", dq.pop_front, n // 2), ("pop_back()", dq.pop_back, n // 2)):
            w.doing = f"{times:,} x {what} on a long deque"
            Node.counter["reads"] = 0
            for node in nodes[::2] if action is None else range(times):
                dq.remove_node(node) if action is None else action()
            reads = Node.counter["reads"]
            assert reads <= 10 * times, f"it followed .next and .prev {reads:,} times, more than 10 for each one. You already have the node: don't look for it"


# ---------------- 6e BST ----------------
def bst_check(node, lo=None, hi=None):
    if node is None:
        return
    assert (lo is None or node.key > lo) and (hi is None or node.key < hi), \
        f"the rule of the tree is broken at {node.key}: " + (f"it's to the right of {lo}, but not bigger" if lo is not None and node.key <= lo else f"it's to the left of {hi}, but not smaller")
    bst_check(raw(node, "left"), lo, node.key)
    bst_check(raw(node, "right"), node.key, hi)


@pytest.mark.item(C, "C6e", "binary search tree: behavior", files=[BST])
def test_C6e_behavior():
    mine = load_with(BST, "mine", Node=counting_node("left", "right", signature="key"))
    ref = load_with(BST, "ref", Node=counting_node("left", "right", signature="key"))
    rng = random.Random(10)
    with watch(BST) as w:
        for rounds, biggest in ((60, 6), (60, 9), (500, 120)):      # small trees first: they make the shortest messages
            tree, expected_tree, model = mine.BST(), ref.BST(), []
            w.doing = "an empty tree"
            must_raise(ValueError, "min()", tree.min)
            must_raise(ValueError, "max()", tree.max)
            for step in range(rounds):
                op = rng.choice(["insert", "insert", "insert", "remove", "contains"])
                k = rng.randint(0, biggest)
                w.doing = f"{op}({k}) on a tree with the keys {show(model)}"
                expected, got = getattr(expected_tree, op)(k), getattr(tree, op)(k)
                assert got == expected, f"should return {expected}, it returned {got!r}"
                model = expected_tree.inorder()
                bst_check(tree.root)
                for name, value in (("inorder", model), ("height", expected_tree.height())):
                    result = getattr(tree, name)()
                    extra = ". With two children, take the smallest key of the RIGHT side" if name == "height" and op == "remove" else ""
                    assert result == value, f"{name}() should be {value}, it is {result!r}{extra}"
                assert len(tree) == len(model), f"len() should be {len(model)}, it is {len(tree)}. Change self._size too"
                if model:
                    assert tree.min() == model[0], f"min() should be {model[0]}, it is {tree.min()!r}"
                    assert tree.max() == model[-1], f"max() should be {model[-1]}, it is {tree.max()!r}"


@pytest.mark.item(C, "C6e", "binary search tree: O(log n) search", files=[BST])
def test_C6e_big_o(note):
    keys = list(range(2047))
    random.Random(11).shuffle(keys)
    probes = [random.Random(i).randint(-10, 2100) for i in range(300)]
    counts = {}
    for root in ("ref", "mine"):
        Node = counting_node("left", "right", signature="key")
        module = load_with(BST, root, Node=Node)
        with watch(BST, f"contains() on a tree with {len(keys):,} keys"):
            tree = module.BST()
            for k in keys:
                tree.insert(k)
            Node.counter["reads"] = 0
            for k in probes:
                tree.contains(k)
            counts[root] = Node.counter["reads"] / len(probes)
            assert counts[root] <= 2 * counts["ref"] + 1, (
                f"it follows {counts[root]:.0f} links for one search, and {counts['ref']:.0f} are enough. "
                "Walk down ONE path: compare, then go left or right, never both")
    note(f"{counts['mine']:.1f} links per search")


# ---------------- 6f B-tree ----------------
def btree_check(tree):
    t, depths, seen = tree.t, set(), []

    def walk(node, depth, lo, hi, is_root):
        keys = node.keys
        assert len(keys) <= 2 * t - 1, f"a node has {len(keys)} keys: {keys}. At most 2t-1 = {2 * t - 1} are allowed. Split full nodes on the way down"
        if not is_root:
            assert len(keys) >= t - 1, f"a node has {len(keys)} keys: {keys}. Only the root may have fewer than t-1 = {t - 1}"
        assert keys == sorted(keys), f"the keys in a node must be sorted, but one has {keys}"
        assert all((lo is None or k > lo) and (hi is None or k < hi) for k in keys), \
            f"a node with {keys} is in the wrong place: its keys should be " + " and ".join(
                part for part in (lo is not None and f"bigger than {lo}", hi is not None and f"smaller than {hi}") if part)
        assert node.leaf == (len(node.children) == 0), f"the node with {keys} has {len(node.children)} children, and leaf is {node.leaf}. leaf must be True exactly when there are no children"
        if node.leaf:
            depths.add(depth)
            seen.extend(keys)
            return
        assert len(node.children) == len(keys) + 1, f"the node with {keys} needs {len(keys) + 1} children, it has {len(node.children)}"
        bounds = [lo] + keys + [hi]
        for i, child in enumerate(node.children):
            walk(child, depth + 1, bounds[i], bounds[i + 1], False)
            if i < len(keys):
                seen.append(keys[i])

    walk(tree.root, 1, None, None, True)
    assert len(depths) <= 1, f"the leaves are on different levels {sorted(depths)}: they all have to be on the same one. Only the root may add a level"
    return seen, depths.pop()


@pytest.mark.item(C, "C6f", "B-tree: search + insert", files=[BT])
@pytest.mark.parametrize("t", [2, 3, 5])
def test_C6f_btree(t, note):
    mod = load_with(BT, "mine")
    with watch(BT) as w:
        w.doing = f"a new BTree({t})"
        tree, model, rng = mod.BTree(t), [], random.Random(t)
        assert tree.contains(1) is False, "contains(1) should be False"
        for step in range(400):
            k = rng.randint(0, 600)
            w.doing = f"t={t}, insert({k}) into a tree with {show(model)}"
            tree.insert(k)
            model = sorted({*model, k})
            seen, depth = btree_check(tree)
            assert seen == model, f"the tree should hold {show(model)}, it holds {show(seen)}"
            w.doing = f"t={t}, a tree with {show(model)}"
            keys, height = tree.keys(), tree.height()
            assert keys == model, f"keys() should be {show(model)}, it is {show(keys) if isinstance(keys, list) else repr(keys)}"
            assert height == depth, f"height() should be {depth}, it is {height!r}"
            for probe in (k, rng.randint(-5, 605)):
                got = tree.contains(probe)
                assert got == (probe in model), f"contains({probe}) should be {probe in model}, it is {got!r}"
    note(f"t={t}: {len(model)} keys in {depth} levels")


# ---------------- 6g snake ----------------
def snake_state(game):
    return {"body": list(game.body), "food": game.food, "score": game.score, "game_over": game.game_over, "direction": game.direction}


def snake_pair(*args):
    return load_with(SNAKE, "mine").SnakeGame(*args), load_with(SNAKE, "ref").SnakeGame(*args)


def compare_snakes(mine, ref):
    expected, got = snake_state(ref), snake_state(mine)
    for name, value in expected.items():
        hint = ". Food comes from self.rng.choice(free), with free sorted" if name == "food" and value else ""
        assert got[name] == value, f"{name} should be {value}, it is {got[name]}{hint}"
    assert mine.occupied == set(mine.body), f"body and occupied don't match: only in body {set(mine.body) - mine.occupied}, only in occupied {mine.occupied - set(mine.body)}"


def run_both(w, mine, ref, moves, what):
    for i, move in enumerate(moves):
        w.doing = f"{what}, step {i + 1}" + (f" after turn({move!r})" if move else "") + f", head at {ref.body[0]}, food at {ref.food}, going {ref.direction}"
        if move:
            mine.turn(move), ref.turn(move)
        mine.step(), ref.step()
        compare_snakes(mine, ref)


@pytest.mark.item(C, "C6g", "snake: rules", files=[SNAKE])
def test_C6g_rules():
    with watch(SNAKE) as w:
        w.doing = "a new game on a 10 x 8 board"
        mine, ref = snake_pair(10, 8, 1)
        compare_snakes(mine, ref)
        run_both(w, mine, ref, [None] * 6 + ["up", None], "straight into the wall, and nothing may move after that")
        mine, ref = snake_pair(10, 8, 2)
        for g in (mine, ref):
            g.food = (g.body[0][0] + 1, g.body[0][1])
        run_both(w, mine, ref, [None, "left", "up", "left", "down", None], "food straight ahead, then turns")
        mine, ref = snake_pair(10, 8, 3)
        for g in (mine, ref):
            g.body = deque([(2, 2), (2, 3), (3, 3), (3, 2)])
            g.occupied = set(g.body)
            g.direction, g.food = "up", (9, 7)
        run_both(w, mine, ref, ["right", "down", "left", "up", "right"], "a snake that follows its own tail in a 2 x 2 square, which is allowed")
        mine, ref = snake_pair(10, 8, 4)
        for g in (mine, ref):
            g.body = deque([(5, 5), (4, 5), (4, 4), (5, 4), (6, 4), (6, 5), (6, 6)])
            g.occupied = set(g.body)
            g.direction, g.food = "up", (0, 0)
        run_both(w, mine, ref, [None, None], "a snake that bites itself")
        mine, ref = snake_pair(4, 1, 5)
        run_both(w, mine, ref, [None, None], "a board of 4 x 1, until it's full")


@pytest.mark.item(C, "C6g", "snake: random games", files=[SNAKE])
@pytest.mark.parametrize("seed", [11, 22, 33])
def test_C6g_random(seed):
    with watch(SNAKE) as w:
        rng = random.Random(seed)
        for game in range(4):
            w.doing = f"random game {game + 1}, the start"
            mine, ref = snake_pair(12, 9, seed + game)
            run_both(w, mine, ref, [rng.choice([None, None, "up", "down", "left", "right", "sideways"]) for _ in range(100)], f"random game {game + 1}")


# ---------------- 6h rock paper scissors ----------------
MOVES = "RPS"
COUNTER = {"S": "R", "R": "P", "P": "S"}
BEATS = {"R": "S", "P": "R", "S": "P"}


class HouseRock:
    def move(self, my, their):
        return "R"


class HouseCycler:
    def move(self, my, their):
        return "RPS"[len(my) % 3]


class HouseCopycat:
    def move(self, my, their):
        return their[-1] if their else "R"


class HouseBeatLast:
    def move(self, my, their):
        return COUNTER[their[-1]] if their else "P"


class HouseFrequency:
    def move(self, my, their):
        return COUNTER[max(MOVES, key=their.count)] if their else "S"


class HousePattern:
    def __init__(self, seed):
        self.rng = random.Random(seed)

    def move(self, my, their):
        if len(their) < 3:
            return self.rng.choice(MOVES)
        key, counts = their[-2:], {m: 0 for m in MOVES}
        for i in range(len(their) - 2):
            if their[i:i + 2] == key:
                counts[their[i + 2]] += 1
        return COUNTER[max(MOVES, key=lambda m: counts[m])]


class HouseRandom:
    def __init__(self, seed):
        self.rng = random.Random(seed)

    def move(self, my, their):
        return self.rng.choice(MOVES)


def rps_match(bot, house, rounds=1000):
    mine, theirs, net = [], [], 0
    for _ in range(rounds):
        a = bot.move(list(mine), list(theirs))
        assert a in ("R", "P", "S"), f"move() must return 'R', 'P' or 'S', got {a!r}"
        b = house.move(list(theirs), list(mine))
        net += 1 if BEATS[a] == b else -1 if BEATS[b] == a else 0
        mine.append(a), theirs.append(b)
    return net / rounds


@pytest.mark.item(C, "C6h", "iocaine powder: RPS tournament", files=[RPS])
@pytest.mark.parametrize("house,need", [
    ("rock", 0.25), ("cycler", 0.25), ("copycat", 0.25), ("beat_last", 0.25), ("frequency", 0.25), ("pattern", 0.05),
])
def test_C6h_rps(house, need, note):
    bots = {"rock": HouseRock(), "cycler": HouseCycler(), "copycat": HouseCopycat(), "beat_last": HouseBeatLast(),
            "frequency": HouseFrequency(), "pattern": HousePattern(99)}
    Bot = load_with(RPS, "mine").Bot
    with watch(RPS, f"1000 rounds against {house}", seconds=60):
        net = rps_match(Bot(2026), bots[house])
        assert net >= need, f"wins minus losses was {net:+.0%} of the rounds, and you need at least {need:+.0%}. To see every match: py tournament.py"
        vs_random = rps_match(Bot(2026), HouseRandom(5), 300)
    note(f"vs {house} {net:+.0%} (vs random, just for fun: {vs_random:+.0%})")


# ---------------- 6i: the assessment ----------------
C6I = f"{P}/6i_assessment"


def graded(note, lessons_a, grade_a, a, lessons_b, grade_b, b):
    """Version A or B, with the lessons to reread in front of the message once the learner has written something."""
    def grade(rel):
        lessons, check = (lessons_a, grade_a) if rel == a else (lessons_b, grade_b)
        try:
            check(rel)
        except (AssertionError, pytest.fail.Exception) as err:
            pytest.fail(("" if has_fillmein(rel) else f"Worth rereading: {lessons}. ") + str(err), pytrace=False)
    either(note, grade, a, b)


def grade_line(rel, class_name, storage, moves, listing):
    """History and Playlist: the same calls on the learner's and the reference class, and no walking through the nodes."""
    Node = counting_node("next", "prev")
    mine, ref = load_with(rel, "mine", Node=Node), load_with(rel, "ref", Node=counting_node("next", "prev"))
    rng = random.Random(26)
    with watch(rel) as w:
        for game in range(30):
            w.doing = f"a new {class_name}()"
            thing, model, done = getattr(mine, class_name)(), getattr(ref, class_name)(), []
            for step in range(20):
                if step:
                    op = rng.choice(moves)
                    args = (f"{storage}{step}",) if op in ("visit", "add") else ()
                    done.append(f"{op}({', '.join(map(repr, args))})")
                    w.doing = ("... " if len(done) > 7 else "") + ", ".join(done[-7:])
                    Node.counter["reads"] = 0
                    got, expected = getattr(thing, op)(*args), getattr(model, op)(*args)
                    if op not in ("visit", "add"):
                        assert got == expected, f"should return {expected!r}, it returned {got!r}"
                for name in ("current", listing):
                    got, expected = getattr(thing, name)(), getattr(model, name)()
                    assert got == expected, f"then {name}() should be {expected!r}, it is {got!r}"
        n = 1000
        w.doing = f"a {class_name} with {n:,} {storage}s"
        thing = getattr(mine, class_name)()
        add = getattr(thing, moves[0])
        Node.counter["reads"] = 0
        for i in range(n):
            add(i)
        back, on = ("back", "forward") if "back" in moves else ("next", "previous")
        for op in [on, back] * 5 + [back] * (n // 2) + ["current"] * 50 + [on] * 100 + ["remove_current"] * (100 * ("remove_current" in moves)):
            getattr(thing, op)()
        reads = Node.counter["reads"]
        assert reads <= 12 * n, f"about {n * 2:,} calls followed .next and .prev {reads:,} times. Each call should need only a few steps, no matter how many {storage}s there are"
        no_builtin_storage(thing, class_name)


@pytest.mark.item(C, "C6i", "assessment: write it", files=[f"{C6I}/a1_history.py"], retake=[f"{C6I}/b1_playlist.py"])
def test_C6i_write(note):
    graded(note, "C6c, C6d", lambda rel: grade_line(rel, "History", "page", ["visit", "visit", "back", "back", "forward"], "pages"), f"{C6I}/a1_history.py",
           "C6c, C6d", lambda rel: grade_line(rel, "Playlist", "song", ["add", "add", "next", "next", "previous", "remove_current"], "songs"), f"{C6I}/b1_playlist.py")


def grade_tree(rel):
    Node = counting_node("left", "right", signature="name")
    mine, ref = load_with(rel, "mine", Node=Node), load_with(rel, "ref")
    rng = random.Random(27)
    pool = ["ada", "ben", "cleo", "dan", "eve", "finn", "gus", "hana", "ida", "jon", "kim", "leo"]
    with watch(rel) as w:
        for size in (0, 1, 2, 2, 3, 3, 3, 4, 5, 7, 9, 14):
            names = [rng.choice(pool) for _ in range(size)]
            w.doing = f"a tree with {names}, put in in this order"
            tree, model = mine.NameTree(), ref.NameTree()
            for name in names:
                got, expected = tree.insert(name), model.insert(name)
                assert got == expected, f"insert({name!r}) should return {expected}, it returned {got!r}"
            for method in ("names", "height", "first"):
                got, expected = getattr(tree, method)(), getattr(model, method)()
                assert got == expected, f"{method}() should be {expected!r}, it is {got!r}"
            assert len(tree) == len(model), f"len() should be {len(model)}, it is {len(tree)}"
            for name in pool:
                assert tree.contains(name) == model.contains(name), f"contains({name!r}) should be {model.contains(name)}"
        names = [f"user{k:04}" for k in range(1023)]
        rng.shuffle(names)
        w.doing = f"a tree with {len(names):,} names"
        tree = mine.NameTree()
        for name in names:
            tree.insert(name)
        for what, wanted in (("a name that's there", names[::10]), ("a name that isn't there", [n + "x" for n in names[::10]])):
            Node.counter["reads"] = 0
            for name in wanted:
                tree.contains(name)
            reads = Node.counter["reads"] / len(wanted)
            assert reads <= 45, f"contains() is right, but too slow: {what} needs {reads:.0f} links. Half of the rest should drop out with each step"


def grade_sorted(rel):
    mine, ref = load_with(rel, "mine", FixedArray=CountingFixedArray), load_with(rel, "ref")
    rng = random.Random(28)
    with watch(rel) as w:
        for size in (0, 1, 2, 2, 3, 3, 4, 5, 8, 9, 16, 17):
            ports = [rng.randint(20, 40) for _ in range(size)]
            w.doing = f"a SortedPorts with {ports}, put in in this order"
            box, model = mine.SortedPorts(), ref.SortedPorts()
            for port in ports:
                got, expected = box.add(port), model.add(port)
                assert got == expected, f"add({port}) should return {expected}, it returned {got!r}"
            for method in ("ports", "biggest"):
                got, expected = getattr(box, method)(), getattr(model, method)()
                assert got == expected, f"{method}() should be {expected!r}, it is {got!r}"
            assert len(box) == len(model), f"len() should be {len(model)}, it is {len(box)}"
            for port in range(18, 43):
                assert box.contains(port) == model.contains(port), f"contains({port}) should be {model.contains(port)}"
        n = 1000
        w.doing = f"{n:,} x add(), from small to big"
        box = mine.SortedPorts()
        CountingFixedArray.writes = 0
        for port in range(n):
            box.add(port)
        assert CountingFixedArray.writes <= 5 * n, f"the result is right, but it needed {CountingFixedArray.writes:,} writes. Everything is copied too often"


@pytest.mark.item(C, "C6i", "assessment: repair it", files=[f"{C6I}/a2_fix_names.py"], retake=[f"{C6I}/b2_fix_ports.py"])
def test_C6i_repair(note):
    graded(note, "C1b, C1c, C6e", grade_tree, f"{C6I}/a2_fix_names.py", "C1b, C6a", grade_sorted, f"{C6I}/b2_fix_ports.py")


@pytest.mark.item(C, "C6i", "assessment: questions", files=[f"{C6I}/quiz_a.txt"], retake=[f"{C6I}/quiz_b.txt"])
def test_C6i_quiz(note):
    either(note, check_assessment, f"{C6I}/quiz_a.txt", f"{C6I}/quiz_b.txt")
