"""trackL, L19 (backpack) and L20 (a saved game): the learner's functions against the reference, on many inputs. No window is opened.

The helpers (watch, call, same, ...) are those of the games' lessons.
"""
import copy
import random

import pytest

from helpers import check_answers
from test_trackL_games import call, load_both, same, short, watch, wrong

C = "trackL-gamesAndGraphics"
P = "courses/trackL-gamesAndGraphics"
L19 = f"{P}/L19_backpack/backpack.py"
L20 = f"{P}/L20_save_file/savefile.py"
QUIZ19, QUIZ20 = f"{P}/L19_backpack/quiz.txt", f"{P}/L20_save_file/quiz.txt"
THINGS = ["shell", "rope", "bread", "wood"]


@pytest.mark.item(C, "L19", "quick quiz", files=[QUIZ19])
def test_L19_quiz(note):
    note(f"{check_answers(QUIZ19)} answers correct")


@pytest.mark.item(C, "L20", "quick quiz", files=[QUIZ20])
def test_L20_quiz(note):
    note(f"{check_answers(QUIZ20)} answers correct")


# ---------------- L19: the backpack ----------------
def packs(ref, count=60, slots=4):
    """Backpacks as they come up in a game: full, empty and in between, with the same thing in several slots."""
    rng = random.Random(19)
    for _ in range(count):
        kinds = rng.sample(THINGS, rng.choice((1, 2, 3)))
        yield [None if rng.random() < 0.3 else [rng.choice(kinds), rng.choice((ref.LIMIT, rng.randint(1, ref.LIMIT)))] for _ in range(slots)]


def answer(w, expected, got, tip=""):
    """As same(), for functions where None is a real answer."""
    if got is None and expected is not None and not tip:
        tip = "Did you return None too early, or is there a way without a return?"
    assert type(got) is type(expected) and got == expected, f"{w.doing} should give {short(expected)}, but it gave {short(got)}" + (f". {tip}" if tip else "")


def changing(w, mine, ref, name, pack, *values, tip=""):
    """For a function that changes the backpack: compare the backpack afterwards, and the answer."""
    w.doing = f"{name}({', '.join(map(short, (pack, *values)))})"
    a, b = copy.deepcopy(pack), copy.deepcopy(pack)
    got, expected = getattr(mine, name)(a, *values), getattr(ref, name)(b, *values)
    assert a == b, f"{w.doing}: afterwards, the backpack should be {short(b)}, but it's {short(a)}" + (f". {tip}" if tip else "")
    if not (type(got) is type(expected) and got == expected):
        raise AssertionError(f"{w.doing}: the backpack is right afterwards, but the function should give back {short(expected)}, and it gave {short(got)}"
                             + (". Is there a return on every way?" if got is None else ""))


@pytest.mark.item(C, "L19", "find_slot and put_in", files=[L19])
def test_L19_put(note):
    mine, ref = load_both(L19)
    with watch(L19) as w:
        cases = [([["rope", 2], None], "rope", "The slot with rope still has room, and it's number 0"), ([None, ["rope", 2]], "rope", "Slot 0 is empty, but a slot with the same thing comes before an empty one"),
                 ([["rope", 5], None, None], "rope", "Slot 0 has rope, but it's full. So it's the first empty one"), ([["rope", 5], ["rope", 5]], "rope", "Every slot is full"),
                 ([["rope", 1], ["bread", 1]], "wood", "No slot is empty, and none has wood"), ([None, None], "wood", "It's the first empty one, and it has the number 0"),
                 ([["rope", 4], ["rope", 1]], "rope", "Both have room, so it's the first one")]
        for pack, thing, tip in cases:
            answer(w, ref.find_slot(pack, thing), call(w, mine, "find_slot", pack, thing), tip)
        for pack in packs(ref):
            for thing in THINGS:
                answer(w, ref.find_slot(pack, thing), call(w, mine, "find_slot", pack, thing))
        for pack, thing, tip in cases:
            changing(w, mine, ref, "put_in", pack, thing, tip=tip)
        for pack in packs(ref):
            changing(w, mine, ref, "put_in", pack, "rope")
        w.doing = 'put_in for "shell", 25 times into an empty backpack with 4 slots'
        pack = [None] * 4
        fine = [mine.put_in(pack, "shell") for _ in range(25)]
        assert fine == [True] * 20 + [False] * 5, f"{w.doing}: the first 20 have room, and the last 5 don't. But True came {fine.count(True)} times"
        assert pack == [["shell", 5]] * 4, f"{w.doing}: it should be full afterwards, but it's {short(pack)}"


@pytest.mark.item(C, "L19", "how_many: a function goes in", files=[L19])
def test_L19_how_many(note):
    mine, ref = load_both(L19)

    def is_food(thing):
        return thing == "bread"

    def has_an_o(thing):
        return "o" in thing

    def nothing(thing):
        return False

    with watch(L19) as w:
        for pack in [[["bread", 2], None, ["rope", 5], ["bread", 4]], [["wood", 1], ["rope", 3], None, None], [None] * 4, *packs(ref, 25)]:
            for wanted, words in ((is_food, 'says True for "bread"'), (has_an_o, 'says True for every name with an "o" in it'), (nothing, "never says True")):
                asked = []

                def spy(thing, wanted=wanted, asked=asked):
                    asked.append(thing)
                    return wanted(thing)

                spy.__qualname__ = wanted.__name__      # for the message, if it's called without a value
                w.doing = f"how_many({short(pack)}, {wanted.__name__}) ({wanted.__name__} {words})"
                given = copy.deepcopy(pack)
                got = mine.how_many(given, spy)
                odd = [thing for thing in asked if not isinstance(thing, str)]
                assert not odd, f"{w.doing}: the function wants the name of a thing, like \"rope\", but it got {short(odd[0])}"
                expected = ref.how_many(pack, wanted)
                used = sum(1 for slot in pack if slot is not None and wanted(slot[0]))
                same(w, expected, got, "Add up the numbers in the slots, and not the slots" if got == used else "Did you ask the function that you get?" if not asked and expected else "")
                assert given == pack, f"{w.doing}: it should only count, but it changed the backpack"


@pytest.mark.item(C, "L19", "take_away: from several slots", files=[L19])
def test_L19_take_away(note):
    mine, ref = load_both(L19)
    with watch(L19) as w:
        for pack, thing, many, tip in (([["rope", 5], None], "rope", 2, "Only 2 go out, and 3 stay"), ([["rope", 2], None], "rope", 2, "A slot that's used up becomes None"),
                                       ([["rope", 2], ["bread", 1], ["rope", 4]], "rope", 5, "The first slot gives 2, and the last one the other 3"),
                                       ([["rope", 2], ["rope", 1]], "rope", 9, "There are only 3, so it takes 3, and says so"), ([["bread", 3], None], "rope", 1, "There's no rope, so nothing changes"),
                                       ([["wood", 4], ["wood", 4], ["wood", 4]], "wood", 4, "The first slot has enough. The others stay as they are")):
            changing(w, mine, ref, "take_away", pack, thing, many, tip=tip)
        rng = random.Random(7)
        for pack in packs(ref):
            changing(w, mine, ref, "take_away", pack, rng.choice(THINGS), rng.randint(1, 12))


@pytest.mark.item(C, "L19", "real_copy and trade: all or nothing", files=[L19])
def test_L19_trade(note):
    mine, ref = load_both(L19)
    with watch(L19) as w:
        for pack in [[["rope", 3], None], *packs(ref, 10)]:
            old = copy.deepcopy(pack)
            got = call(w, mine, "real_copy", pack)
            assert got == old and isinstance(got, list), wrong(w, old, got)
            assert got is not pack, f"{w.doing}: that's the old backpack itself, and not a copy"
            for number, slot in enumerate(got):
                if slot is not None:
                    slot[1] += 90
                    assert pack == old, (f"{w.doing}: when slot {number} of the copy changes, the old backpack changes, too. "
                                         "They share this slot: each one needs a new list (The idea, part 4)")
            got[0] = ["new", 1]
            assert pack == old, f"{w.doing}: when the copy gets a new slot, the old backpack gets it, too"
        cases = [([["shell", 5], None], ("shell", 3, "rope", 2), "2 shells stay, and the ropes go into the empty slot"),
                 ([["shell", 3], ["bread", 1]], ("shell", 3, "rope", 2), "Paying makes slot 0 empty, and then there's room"),
                 ([["shell", 2], None], ("shell", 3, "rope", 2), "3 shells is the price, and there are only 2"),
                 ([["shell", 4], ["bread", 4]], ("shell", 2, "bread", 2), "Only one bread fits in, so there's no trade"),
                 ([["shell", 2], ["bread", 1], ["shell", 4], None], ("shell", 5, "wood", 1), "The shells are in two slots"),
                 ([["rope", 5], ["bread", 1]], ("rope", 1, "wood", 1), "There's no slot for the wood"),
                 ([None, None], ("shell", 1, "bread", 1), "An empty backpack can't pay")]
        rng = random.Random(5)
        for pack in packs(ref, 80):
            pay, get = rng.sample(THINGS, 2)
            cases.append((pack, (pay, rng.randint(1, 7), get, rng.randint(1, 7)), ""))
        for pack, offer, tip in cases:
            w.doing = f"trade({short(pack)}, {offer})"
            given, expected = copy.deepcopy(pack), ref.trade(copy.deepcopy(pack), offer)
            got = mine.trade(given, offer)
            assert given == pack, f"{w.doing}: the old backpack must stay as it was, in every case. But afterwards it's {short(given)}. Work on a real copy"
            answer(w, expected, got, tip)


# ---------------- L20: the saved game ----------------
def refused(w, function, *values, has=(), why=""):
    """It must raise ValueError, with all these texts in its message."""
    because = f", because {why}" if why else ""
    try:
        got = function(*values)
    except ValueError as error:
        lacking = [text for text in has if text not in str(error)]
        assert not lacking, f"{w.doing} raises a ValueError, and that's right{because}. But its message should have {lacking[0]!r} in it. It's: {error}"
        return
    except (IndexError, TypeError, KeyError) as error:
        tip = ". Look at how many words there are before you use them" if isinstance(error, IndexError) else ""
        raise AssertionError(f"{w.doing} should raise a ValueError{because}. But it raised a {type(error).__name__}: {error}{tip}") from None
    raise AssertionError(f"{w.doing} should raise a ValueError{because}. But it gave back {short(got)}"
                         + (". Do you give the error back, or print it? It has to be raised" if got is None or isinstance(got, BaseException) else ""))


@pytest.mark.item(C, "L20", "one_of and number_between: refuse what's wrong", files=[L20])
def test_L20_raise(note):
    mine, ref = load_both(L20)
    with watch(L20) as w:
        allowed = {"red", "dark blue", "green"}
        for text in ("red", "dark blue", "green"):
            same(w, text, call(w, mine, "one_of", text, allowed), "It's allowed, so the text comes back")
        for text in ("blue", "Red", "gre", "purple"):
            w.doing = f"one_of({text!r}, {short(allowed)})"
            refused(w, mine.one_of, text, allowed, has=(text,), why="that isn't one of the allowed texts")
        for text, low, high in (("7", 3, 12), ("3", 3, 12), ("12", 3, 12), ("-4", -9, -1), ("0", 0, 0)):
            try:
                got = call(w, mine, "number_between", text, low, high)
            except ValueError as error:
                raise AssertionError(f"{w.doing} should give {text}{', because low and high themselves are allowed' if text in (str(low), str(high)) else ''}. But it raised an error: {error}") from None
            same(w, int(text), got, f"{text} itself is allowed" if text in (str(low), str(high)) else "It has to be a number, and not a text" if isinstance(got, str) else "")
        for text, low, high, why in (("2", 13, 57, "it's too small"), ("12", 13, 57, "it's too small"), ("58", 13, 57, "it's too big"), ("99999999", 13, 57, "it's too big"), ("-20", 13, 57, "it's too small"),
                                     ("4o", 13, 57, "that's no number"), ("", 13, 57, "there's nothing"), ("20.5", 13, 57, "that isn't a whole number"), ("twenty", 13, 57, "that's no number")):
            w.doing = f"number_between({text!r}, {low}, {high})"
            refused(w, mine.number_between, text, low, high, has=(text, str(low), str(high)), why=why)


@pytest.mark.item(C, "L20", "read_line: don't trust it", files=[L20])
def test_L20_read_line(note):
    mine, ref = load_both(L20)
    with watch(L20) as w:
        for line in ("day 12", "day 1", "day 999", "coins 0", "coins 9999", "bed A1 lettuce 3", "bed D3 pumpkin 0", "bed C2 radish 99"):
            same(w, ref.read_line(line), call(w, mine, "read_line", line))
        for line, why in (("day", "the number is missing"), ("day 0", "days start at 1"), ("day 1000", "1000 is more than MAX_DAY"), ("day 3 4", "that's one word too many"), ("day two", "two isn't a number"),
                          ("coins -5", "nobody has -5 coins"), ("coins 10000", "10000 is more than MAX_COINS"), ("coins", "the number is missing"), ("coins 5 gold", "that's one word too many"),
                          ("bed A1 lettuce", "the age is missing"), ("bed A1", "two words are missing"), ("bed", "three words are missing"), ("bed A1 lettuce 3 4", "that's one word too many"),
                          ("bed Z9 lettuce 3", "there's no bed Z9"), ("bed a1 lettuce 3", "a1 isn't A1"), ("bed A1 cactus 3", "there's no such plant"), ("bed A1 lettuce -1", "nothing is -1 days old"),
                          ("bed A1 lettuce 100", "100 is more than MAX_AGE"), ("bed lettuce A1 3", "the place and the plant are the wrong way round"), ("tree A1 lettuce 3", "there's no such first word"),
                          ("Day 3", "that's another word than day"), ("", "the line is empty"), ("hello", "there's no such word"), ("12", "there's no such word")):
            w.doing = f"read_line({line!r})"
            refused(w, mine.read_line, line, why=why)


GARDENS = [{"day": 1, "coins": 5, "beds": {}}, {"day": 12, "coins": 35, "beds": {"B2": ("pumpkin", 1), "A1": ("lettuce", 3)}},
           {"day": 999, "coins": 0, "beds": {"D3": ("radish", 0), "C1": ("radish", 7), "A3": ("pumpkin", 99), "B1": ("lettuce", 2), "A2": ("radish", 1)}}]


@pytest.mark.item(C, "L20", "save_text: a garden becomes a text", files=[L20])
def test_L20_save_text(note):
    mine, ref = load_both(L20)
    with watch(L20) as w:
        for garden in GARDENS:
            got, expected = call(w, mine, "save_text", garden), ref.save_text(garden)
            assert isinstance(got, str), wrong(w, expected, got, "It has to be one text")
            for number, (a, b) in enumerate(zip(got.splitlines(), expected.splitlines()), start=1):
                if a != b:
                    tip = ". The beds have to be sorted by place" if sorted(got.splitlines()) == sorted(expected.splitlines()) else ""
                    raise AssertionError(f"{w.doing}: line {number} should be {b!r}, but it's {a!r}{tip}")
            assert len(got.splitlines()) == len(expected.splitlines()), f"{w.doing} should have {len(expected.splitlines())} lines, but it has {len(got.splitlines())}"
            assert got == expected, f"{w.doing}: every line is right, but each one needs one \\n at its end, also the last one. Your text ends with {got[-8:]!r}"


@pytest.mark.item(C, "L20", "compare: new, changed, gone", files=[L20])
def test_L20_compare(note):
    mine, ref = load_both(L20)
    rng = random.Random(20)
    beds = [GARDENS[1]["beds"], GARDENS[2]["beds"], {}]
    for _ in range(25):
        beds.append({place: (rng.choice(sorted(ref.PLANTS)), rng.randint(0, 2)) for place in rng.sample(sorted(ref.PLACES), rng.randint(0, 8))})
    one = {"C2": ("radish", 1), "A1": ("lettuce", 3)}
    pairs = [(one, dict(one)), ({}, one), (one, {}), (one, {**one, "A1": ("lettuce", 4)}), (one, {**one, "A1": ("radish", 3)}), (one, {"C2": ("radish", 1), "B1": ("radish", 0)}), *zip(beds, beds[1:])]
    with watch(L20) as w:
        for before, after in pairs:
            got, expected = call(w, mine, "compare", before, after), ref.compare(before, after)
            assert isinstance(got, tuple) and len(got) == 3, wrong(w, expected, got, "It has to be three lists: return new, changed, gone")
            for name, a, b in zip(("new", "changed", "gone"), got, expected):
                assert isinstance(a, list) and a == b, f"{w.doing}: {name} should be {short(b)}, but it's {short(a)}" + (". Each list has to be sorted" if isinstance(a, list) and sorted(a) == b else "")
