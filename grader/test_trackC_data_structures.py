import random
from collections import deque

import pytest

from helpers import check_quiz, learner, load_module, reference

C = "trackC-dataStructures"
P = "courses/trackC-dataStructures"
DA = f"{P}/6a_dynamic_array/dynamic_array.py"
TUP = f"{P}/6b_tuples/tuples.py"
LL = f"{P}/6c_singly_linked/linked_list.py"
DQ = f"{P}/6d_doubly_linked/deque.py"
BST = f"{P}/6e_bst/bst.py"
BT = f"{P}/6f_btree/btree.py"
SNAKE = f"{P}/6g_snake/snake.py"
RPS = f"{P}/6h_rps_bot/rps_bot.py"

STORAGE_TYPES = (list, tuple, dict, set, deque)


def no_builtin_storage(obj, what):
    for name, value in vars(obj).items():
        assert not isinstance(value, STORAGE_TYPES), \
            f"{what}.{name} is a {type(value).__name__}: build it from scratch, no Python containers as storage"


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


# ---------------- 6a dynamic array ----------------
@pytest.mark.item(C, "C6a", "dynamic array: behavior", files=[DA])
def test_C6a_behavior():
    mod = load_with(DA, "mine", FixedArray=CountingFixedArray)
    arr, model = mod.DynamicArray(), []
    no_builtin_storage(arr, "DynamicArray")
    rng = random.Random(6)
    for step in range(600):
        op = rng.choice(["append"] * 4 + ["pop", "insert", "set", "get"])
        if op == "append":
            v = rng.randint(0, 99)
            arr.append(v), model.append(v)
        elif op == "pop" and model:
            assert arr.pop() == model.pop(), f"step {step}: pop() returned the wrong value"
        elif op == "insert":
            i, v = rng.randint(0, len(model)), rng.randint(0, 99)
            arr.insert(i, v), model.insert(i, v)
        elif op in ("set", "get") and model:
            i = rng.randint(-len(model), len(model) - 1)
            if op == "set":
                arr[i] = model[i] = rng.randint(0, 99)
            assert arr[i] == model[i], f"step {step}: a[{i}] should be {model[i]}, got {arr[i]}"
        assert len(arr) == len(model), f"step {step} ({op}): len should be {len(model)}, got {len(arr)}"
        assert list(arr) == model, f"step {step} ({op}): contents should be {model[:8]}..., got {list(arr)[:8]}..."
    for bad in (len(model), -len(model) - 1):
        with pytest.raises(IndexError):
            arr[bad]
    while model:
        arr.pop(), model.pop()
    with pytest.raises(IndexError):
        arr.pop()


@pytest.mark.item(C, "C6a", "dynamic array: O(1) amortized append", files=[DA])
def test_C6a_amortized(note):
    mod = load_with(DA, "mine", FixedArray=CountingFixedArray)
    arr = mod.DynamicArray()
    CountingFixedArray.writes = 0
    n = 20_000
    for i in range(n):
        arr.append(i)
    per = CountingFixedArray.writes / n
    assert per <= 3.5, (f"{n:,} appends did {CountingFixedArray.writes:,} writes ({per:.0f} per append). "
                        f"That's O(n) per append; grow by DOUBLING the capacity to get amortized O(1)")
    assert arr.capacity < 2 * n + 2, f"capacity {arr.capacity:,} for {n:,} items is wasteful"
    note(f"{per:.2f} writes per append")


# ---------------- 6b tuples ----------------
@pytest.mark.item(C, "C6b", "tuples quiz", files=[TUP])
def test_C6b_quiz(note):
    note(f"{check_quiz(TUP)} answers correct")


@pytest.mark.item(C, "C6b", "tuple functions", files=[TUP])
def test_C6b_functions():
    mine, ref = load_with(TUP, "mine"), load_with(TUP, "ref")
    rng = random.Random(7)
    for numbers in ([3, 1, 2], [5], [-1, -5, 10, 0], [rng.randint(-99, 99) for _ in range(50)], (4, 4)):
        assert mine.min_max(numbers) == ref.min_max(numbers), f"min_max({numbers})"
        assert isinstance(mine.min_max(numbers), tuple), "min_max must return a tuple"
    with pytest.raises(ValueError):
        mine.min_max([])
    path = [(rng.randint(0, 3), rng.randint(0, 3)) for _ in range(40)]
    assert mine.count_visits(path) == ref.count_visits(path), "count_visits gave the wrong counts"
    for cell, w, h in [((0, 0), 5, 5), ((2, 2), 5, 5), ((4, 0), 5, 3), ((0, 0), 1, 1), ((3, 1), 4, 2)]:
        assert mine.neighbors(cell, w, h) == ref.neighbors(cell, w, h), f"neighbors({cell}, {w}, {h})"


# ---------------- 6c singly linked list ----------------
@pytest.mark.item(C, "C6c", "singly linked list: behavior", files=[LL])
def test_C6c_behavior():
    Node = counting_node("next")
    mod = load_with(LL, "mine", Node=Node)
    ll, model = mod.LinkedList(), []
    no_builtin_storage(ll, "LinkedList")
    rng = random.Random(8)
    for step in range(500):
        op = rng.choice(["push_front", "push_back", "push_back", "pop_front", "find", "remove", "reverse"])
        v = rng.randint(0, 15)
        if op == "push_front":
            ll.push_front(v), model.insert(0, v)
        elif op == "push_back":
            ll.push_back(v), model.append(v)
        elif op == "pop_front":
            if model:
                assert ll.pop_front() == model.pop(0), f"step {step}: pop_front returned the wrong value"
            else:
                with pytest.raises(IndexError):
                    ll.pop_front()
        elif op == "find":
            assert ll.find(v) == (v in model), f"step {step}: find({v}) should be {v in model}"
        elif op == "remove":
            expected = v in model
            if expected:
                model.remove(v)
            assert ll.remove(v) == expected, f"step {step}: remove({v}) should return {expected}"
        else:
            ll.reverse(), model.reverse()
        assert list(ll) == model, f"step {step} ({op}): list should be {model}, got {list(ll)}"
        assert len(ll) == len(model), f"step {step} ({op}): len should be {len(model)}"
        tail = ll.tail.value if ll.tail is not None else None
        assert tail == (model[-1] if model else None), f"step {step} ({op}): tail is wrong (should hold {model[-1] if model else None})"


@pytest.mark.item(C, "C6c", "singly linked list: O(1) ends", files=[LL])
def test_C6c_big_o(note):
    Node = counting_node("next")
    ll = load_with(LL, "mine", Node=Node).LinkedList()
    n = 3000
    for op in ("push_back", "push_front"):
        Node.counter["reads"] = 0
        for i in range(n):
            getattr(ll, op)(i)
        reads = Node.counter["reads"]
        assert reads <= 3 * n, f"{n} x {op} followed .next {reads:,} times: it should be O(1), no walking the list"
    Node.counter["reads"] = 0
    for _ in range(n):
        ll.pop_front()
        len(ll)
    assert Node.counter["reads"] <= 3 * n, "pop_front/len should be O(1)"
    note("ends are O(1)")


# ---------------- 6d doubly linked deque ----------------
@pytest.mark.item(C, "C6d", "doubly linked deque: behavior", files=[DQ])
def test_C6d_behavior():
    Node = counting_node("next", "prev")
    dq = load_with(DQ, "mine", Node=Node).Deque()
    no_builtin_storage(dq, "Deque")
    model = []  # list of (value, node)
    rng = random.Random(9)
    counter = 0
    for step in range(600):
        op = rng.choice(["push_front", "push_back", "pop_front", "pop_back", "remove_node"])
        if op in ("push_front", "push_back"):
            counter += 1
            node = getattr(dq, op)(counter)
            assert node is not None and node.value == counter, f"{op} must return the new node"
            (model.insert(0, (counter, node)) if op == "push_front" else model.append((counter, node)))
        elif not model:
            if op != "remove_node":
                with pytest.raises(IndexError):
                    getattr(dq, op)()
        elif op == "pop_front":
            assert dq.pop_front() == model.pop(0)[0], f"step {step}: pop_front returned the wrong value"
        elif op == "pop_back":
            assert dq.pop_back() == model.pop()[0], f"step {step}: pop_back returned the wrong value"
        else:
            value, node = model.pop(rng.randrange(len(model)))
            dq.remove_node(node)
        values = [v for v, _ in model]
        assert list(dq) == values, f"step {step} ({op}): forward should be {values}, got {list(dq)}"
        assert list(reversed(dq)) == values[::-1], f"step {step} ({op}): backward (via .prev) is wrong"
        assert len(dq) == len(values), f"step {step} ({op}): len should be {len(values)}"


@pytest.mark.item(C, "C6d", "doubly linked deque: O(1) everything", files=[DQ])
def test_C6d_big_o():
    Node = counting_node("next", "prev")
    dq = load_with(DQ, "mine", Node=Node).Deque()
    n = 3000
    nodes = [dq.push_back(i) for i in range(n)] + [dq.push_front(-i) for i in range(n)]
    Node.counter["reads"] = 0
    for node in nodes[::2]:
        dq.remove_node(node)
    for _ in range(n // 2):
        dq.pop_front(), dq.pop_back()
    reads = Node.counter["reads"]
    assert reads <= 10 * (2 * n), f"{2 * n} removes/pops followed links {reads:,} times: they should each be O(1)"


# ---------------- 6e BST ----------------
def bst_check(node, lo=None, hi=None):
    if node is None:
        return 0
    assert (lo is None or node.key > lo) and (hi is None or node.key < hi), \
        f"BST rule broken at key {node.key}: left subtree must be smaller, right subtree bigger"
    return 1 + max(bst_check(raw(node, "left"), lo, node.key), bst_check(raw(node, "right"), node.key, hi))


@pytest.mark.item(C, "C6e", "binary search tree: behavior", files=[BST])
def test_C6e_behavior():
    Node = counting_node("left", "right", signature="key")
    RefNode = counting_node("left", "right", signature="key")
    mine = load_with(BST, "mine", Node=Node).BST()
    ref = load_with(BST, "ref", Node=RefNode).BST()
    model = set()
    rng = random.Random(10)
    with pytest.raises(ValueError):
        mine.min()
    for step in range(700):
        op = rng.choice(["insert", "insert", "insert", "remove", "contains"])
        k = rng.randint(0, 120)
        if op == "insert":
            assert mine.insert(k) == (k not in model), f"insert({k}) should return {k not in model}"
            ref.insert(k)
            model.add(k)
        elif op == "remove":
            assert mine.remove(k) == (k in model), f"remove({k}) should return {k in model}"
            ref.remove(k)
            model.discard(k)
        else:
            assert mine.contains(k) == (k in model), f"contains({k}) should be {k in model}"
        assert mine.inorder() == sorted(model), f"step {step} ({op} {k}): inorder should be {sorted(model)[:10]}..."
        assert len(mine) == len(model), f"step {step}: len should be {len(model)}"
        bst_check(mine.root)
        assert mine.height() == ref.height(), \
            f"step {step} ({op} {k}): height should be {ref.height()}, got {mine.height()} (remove uses the in-order SUCCESSOR)"
        if model:
            assert (mine.min(), mine.max()) == (min(model), max(model)), "min()/max() wrong"


@pytest.mark.item(C, "C6e", "binary search tree: O(log n) search", files=[BST])
def test_C6e_big_o(note):
    keys = list(range(4095))
    random.Random(11).shuffle(keys)
    probes = [random.Random(12).randint(-10, 4200) for _ in range(500)]
    counts = {}
    for root in ("mine", "ref"):
        Node = counting_node("left", "right", signature="key")
        tree = load_with(BST, root, Node=Node).BST()
        for k in keys:
            tree.insert(k)
        Node.counter["reads"] = 0
        for k in probes:
            tree.contains(k)
        counts[root] = Node.counter["reads"]
    assert counts["mine"] <= 2 * counts["ref"] + 100, (
        f"500 searches followed {counts['mine']:,} child links (reference: {counts['ref']:,}). "
        "contains() should walk ONE path down, not the whole tree")
    note(f"{counts['mine'] / 500:.1f} links per search")


# ---------------- 6f B-tree ----------------
def btree_check(tree):
    t, depths, seen = tree.t, set(), []

    def walk(node, depth, lo, hi, is_root):
        keys = node.keys
        assert len(keys) <= 2 * t - 1, f"a node has {len(keys)} keys; max is 2t-1 = {2 * t - 1}"
        if not is_root:
            assert len(keys) >= t - 1, f"a non-root node has {len(keys)} keys; min is t-1 = {t - 1}"
        assert keys == sorted(keys), f"keys in a node must be sorted: {keys}"
        assert all((lo is None or k > lo) and (hi is None or k < hi) for k in keys), \
            f"keys {keys} are outside the range their parent allows ({lo}, {hi})"
        assert node.leaf == (len(node.children) == 0), "node.leaf must be True exactly when a node has no children"
        if node.leaf:
            depths.add(depth)
            seen.extend(keys)
            return
        assert len(node.children) == len(keys) + 1, f"a node with {len(keys)} keys needs {len(keys) + 1} children"
        bounds = [lo] + keys + [hi]
        for i, child in enumerate(node.children):
            walk(child, depth + 1, bounds[i], bounds[i + 1], False)
            if i < len(keys):
                seen.append(keys[i])

    walk(tree.root, 1, None, None, True)
    assert len(depths) <= 1, f"leaves are at different depths {sorted(depths)}: all leaves must be on the same level"
    return seen, (depths.pop() if depths else 1)


@pytest.mark.item(C, "C6f", "B-tree: search + insert", files=[BT])
@pytest.mark.parametrize("t", [2, 3, 5])
def test_C6f_btree(t, note):
    mod = load_with(BT, "mine")
    tree = mod.BTree(t)
    model = set()
    rng = random.Random(t)
    for step in range(600):
        k = rng.randint(0, 900)
        tree.insert(k)
        model.add(k)
        seen, depth = btree_check(tree)
        assert seen == sorted(model), f"after inserting {k}: tree holds {len(seen)} keys, should hold {len(model)}"
    assert tree.keys() == sorted(model), "keys() should return every key in sorted order"
    assert tree.height() == depth, f"height() says {tree.height()} but the tree has {depth} levels"
    for k in range(-5, 910, 7):
        assert tree.contains(k) == (k in model), f"contains({k}) should be {k in model}"
    note(f"t={t}: {len(model)} keys in {depth} levels")


# ---------------- 6g snake ----------------
def snake_state(game):
    assert game.occupied == set(game.body), "occupied and body are out of sync"
    return list(game.body), game.food, game.score, game.game_over, game.direction


def snake_pair(*args):
    return load_with(SNAKE, "mine").SnakeGame(*args), load_with(SNAKE, "ref").SnakeGame(*args)


def run_both(mine, ref, moves):
    for i, move in enumerate(moves):
        if move:
            mine.turn(move), ref.turn(move)
        mine.step(), ref.step()
        expected, got = snake_state(ref), snake_state(mine)
        assert got == expected, (f"step {i + 1} (turn {move!r}): expected body={expected[0][:4]}... food={expected[1]} "
                                 f"score={expected[2]} over={expected[3]}, got body={got[0][:4]}... food={got[1]} "
                                 f"score={got[2]} over={got[3]}")


@pytest.mark.item(C, "C6g", "snake: rules", files=[SNAKE])
def test_C6g_rules():
    mine, ref = snake_pair(10, 8, 1)
    assert snake_state(mine) == snake_state(ref), "starting position/food differ from the rules"
    run_both(mine, ref, [None] * 12)                                    # into the right wall
    mine, ref = snake_pair(10, 8, 2)
    for g in (mine, ref):
        g.food = (g.head[0] + 1, g.head[1])                            # food straight ahead
    run_both(mine, ref, [None, "left", "up", "left", "down", None])  # eat, ignore reversal, keep going
    mine, ref = snake_pair(10, 8, 3)
    for g in (mine, ref):                                               # tail-chasing in a 2x2 loop is legal
        g.body = deque([(2, 2), (2, 3), (3, 3), (3, 2)])
        g.occupied = set(g.body)
        g.direction, g.food = "up", (9, 7)
    run_both(mine, ref, ["right", "down", "left", "up", "right"])
    mine, ref = snake_pair(10, 8, 4)
    for g in (mine, ref):
        g.food = None
    run_both(mine, ref, ["down", "left", "up", "right", None])          # tight turns, no food
    mine, ref = snake_pair(4, 1, 5)
    run_both(mine, ref, [None, None])                                  # fill the board: win


@pytest.mark.item(C, "C6g", "snake: random games", files=[SNAKE])
@pytest.mark.parametrize("seed", [11, 22, 33])
def test_C6g_random(seed):
    mine, ref = snake_pair(12, 9, seed)
    rng = random.Random(seed)
    run_both(mine, ref, [rng.choice([None, None, "up", "down", "left", "right", "sideways"]) for _ in range(250)])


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
    net = rps_match(Bot(2026), bots[house])
    assert net >= need, f"vs {house}: (wins - losses) was {net:+.0%} of rounds; you need at least {need:+.0%}"
    vs_random = rps_match(Bot(2026), HouseRandom(5), 300)
    note(f"vs {house} {net:+.0%} (vs random, just for fun: {vs_random:+.0%})")
