# L19: Backpack: slots, limits, all or nothing

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L19: Backpack: slots, limits, all or nothing**

**Time:** 60–90 min · **Before you start:** [L5: falling blocks](../L5_falling_blocks/README.md)

**Ready?** Can you read `well[1][2]`: which list comes first, and which place in it? If not, look at part 1 in [L5](../L5_falling_blocks/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L5: a block should turn, but there may be no room for it. In which order does the program work?
   <details><summary>Answer</summary>It makes the new cells first, then asks if they fit, and takes them only if they do. Otherwise, the old ones stay.</details>
2. From L3: <code>crates = state["crates"]</code>. Is that a copy?
   <details><summary>Answer</summary>No. It's a second name for the same set. If you change one, you see it in the other one, too.</details>
3. From 5m: a function gives back a number, or <code>None</code> if there's no answer. How do you ask for the <code>None</code>?
   <details><summary>Answer</summary><code>if answer is None:</code></details>

## Why it matters
You pay in an online shop, and at this moment the connection breaks. Is your money gone, and no order was made? A good program never leaves things half done. Banks, shops and databases all use the idea that you write today: everything works, or nothing has happened.

![Five sellers with their offers. Under them, a backpack with four slots: 2 bread, 5 shells, 3 rope, and one that's empty](finished.svg)

In words: you're on an island, and you collect shells. At the market, you trade them for other things, until you have a raft and enough bread for the trip. Your backpack has only four slots, with room for 5 things in each.

## You will be able to
- work with slots that have a limit, and that can be empty
- hand a function to another function, and call it there
- make a real copy of a list with lists in it
- change data "all or nothing"

## New words
- **[shallow copy](../../course0-computerFoundations/GLOSSARY.md#shallow-copy)**: a copy of only the outer list. The lists inside are still the same ones.
- **[transaction](../../course0-computerFoundations/GLOSSARY.md#transaction)**: several steps that count as one. Either all of them happen, or none.

## The idea

**1. A slot is empty, or it's a small list.** The backpack is a list, as long as it has slots. An empty slot is `None`. A used one is a list with two things in it, the name and the number:

```python
pack = [["shell", 5], None, ["rope", 2]]
print(pack[2][0])           # rope
pack[2][1] += 1             # one more rope
pack[1] = ["bread", 1]      # an empty slot becomes a used one
print(pack)
```

```text
rope
[['shell', 5], ['bread', 1], ['rope', 3]]
```

`None[0]` stops with a `TypeError`. So first ask if the slot is `None`, and only then look into it. In one line, that's `if slot is not None and slot[0] == "rope":`. Python stops reading at an `and` when the first part is false, so the second part is safe.

Where does one more rope go? First look for a slot that has rope already *and* still has room. Only if there's none, take the first empty slot:

![Three backpacks. In the first one, the rope goes into slot 2, where 3 ropes are, although slot 1 is empty. In the second one, the slot with rope is full, so it's slot 2, the first empty one. In the third one, there's no room: None](slots.svg)

In words: in the first backpack, slot 1 is empty, but slot 2 already has rope with some room. So slot 2 is right. That's why you need **two loops**, one after the other: the first one looks at all the slots for rope, and only then the second one looks for an empty slot.

The answer is the *number* of the slot. A `for` loop gives you the things, but not their numbers. `enumerate` gives you both:

```python
for number, day in enumerate(["Mon", "Tue", "Wed"]):
    print(number, day)
```

```text
0 Mon
1 Tue
2 Wed
```

And here's a trap. The first slot has the number **0**, and behind an `if`, 0 counts as false (5p). So `if number:` says "no room" when the first slot has room. Ask `if number is None:` instead.

**2. From several slots.** You have rope in two slots, and need more than the first one has. It's like paying a bill of 70 with the money from three envelopes. Look into one envelope after the other, and each time, take the **smaller** one of two numbers: what you still need, and what's in there.

```python
envelopes = [20, 40, 30]
needed = 70
for number, euros in enumerate(envelopes):
    now = min(needed, euros)
    envelopes[number] -= now
    needed -= now
    print("took", now, "  still needed:", needed, "  envelopes:", envelopes)
```

```text
took 20   still needed: 50   envelopes: [0, 40, 30]
took 40   still needed: 10   envelopes: [0, 0, 30]
took 10   still needed: 0   envelopes: [0, 0, 20]
```

`min` does all the thinking. If there's a fourth envelope, it's `min(0, ...)`, so nothing is taken any more. And if there isn't enough, `needed` is more than 0 at the end.

In a backpack, there's one more rule: a slot that's used up becomes `None`. With `["rope", 0]`, the slot would look used, and nothing else could go in. To write `None` into the backpack, you need the number of the slot again: `pack[number] = None`. (`slot = None` only changes your name for it, and not the backpack.)

**3. A function goes in.** How much food do you have? How many rafts? The loop is the same for both, and only the question is different. So write the loop once, and **hand over the question**. The question is a function that says True or False:

```python
from collections.abc import Callable

def is_long(word: str) -> bool:
    return len(word) > 4

def has_an_a(word: str) -> bool:
    return "a" in word

def count_words(words: list[str], test: Callable[[str], bool]) -> int:
    count = 0
    for word in words:
        if test(word):
            count += 1
    return count

fruit = ["apple", "fig", "banana", "plum", "melon"]
print(count_words(fruit, is_long))
print(count_words(fruit, has_an_a))
```

```text
3
2
```

* In the call, there are **no brackets** behind `is_long`. You don't want its answer. You hand over the function itself, like a tool.
* In `count_words`, the tool is called `test`. `test(word)` uses it, whichever function it is. In the first call, `test(word)` means `is_long(word)`.
* The hint `Callable[[str], bool]` says "something that you can call". The inner square brackets have what goes in: one text. Then comes what it gives back: `True` or `False`. If a list and a text went in, it would be `Callable[[list, str], bool]`.

If you did [5v](../../course5-pythonFromZero/5v_yesno_gui/README.md), you've seen the other side: there, you gave your function to a button. Now you write the part that gets one, and calls it.

**4. The copy that shares.** It's L3's trap again, one floor deeper. `pack.copy()` and `list(pack)` do make a new list. But the slots in it are lists, too, and *these* aren't copied:

![Left: the lists pack and quick both lead to the same slot, with rope 99. Right: pack leads to a slot with rope 3, and real to a slot of its own with rope 99](copy.svg)

In words: on the left, there are two backpacks, but only one slot with rope. If you change its number, you see it in both. That's a [shallow copy](../../course0-computerFoundations/GLOSSARY.md#shallow-copy). On the right, the copy has a slot of its own.

For a real copy, make a new outer list, and in it a new list for each inner one. Here with a plan for two weeks:

```python
weeks = [["Ada", "Ben"], ["Kim"]]
real = []
for week in weeks:
    real.append(list(week))     # list(...) makes a new list with the same things in it
real[0][0] = "Zoe"
print("old:", weeks)
print("new:", real)
```

```text
old: [['Ada', 'Ben'], ['Kim']]
new: [['Zoe', 'Ben'], ['Kim']]
```

In a backpack, there are empty slots, too. `list(None)` is a `TypeError`, so they need an `if`. `None` itself can go into both lists: nobody can change it.

**5. All or nothing.** 2 shells for 2 bread. The program takes the shells, puts one bread in, and then there's no room for the second one. What now? Put the shells back, take the bread out? That's a lot of code, and easy to get wrong. There's a better way, and you know it from L5: try it first, and take it only if it works.

![Two trades. Above: copy, pay, put in, both are in, so the copy becomes the new pack. Below: only one bread fits, so the copy is thrown away, and the old pack still has 3 shells](trade.svg)

In words: all the work happens on a real copy. If every step works, the copy becomes the new backpack. If one step fails, you give back `None`, and nobody looks at the copy again. You don't have to repair anything, because the old backpack never changed. Several steps that count as one: that's a [transaction](../../course0-computerFoundations/GLOSSARY.md#transaction).

With a shallow copy, this goes wrong in a nasty way: the shells disappear from the old backpack, too. So part 4 is what makes part 5 work.

A small thing for the end: `for _ in range(3):` does something three times. The `_` is a normal name. People use it for "I don't need this number".

**Where it comes back:** in [L16](../L16_milocraft/README.md), you dig in a world of blocks. What you dig goes into a bag with slots, and in a workshop you make new things from it, all or nothing.

## Demo
**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see how money disappears, and how a copy prevents it.

```powershell
cd courses\trackL-gamesAndGraphics\L19_backpack
py demo.py
```

[`demo.py`](demo.py) sends money from one account to another. Somebody types "bne" and not "ben". Read it, then run it. **You should see:**

```text
At the start:    [['ada', 60], ['ben', 0], ['kim', 15]]  together 75
empty: ['ben']   rich: ['ada']
Clumsy, to 'bne': False
Afterwards:      [['ada', 40], ['ben', 0], ['kim', 15]]  together 55
Safely, to 'bne': None
Afterwards:      [['ada', 60], ['ben', 0], ['kim', 15]]  together 75
Safely, to 'ben': [['ada', 40], ['ben', 20], ['kim', 15]]  together 75
```

* `names_with` gets a function as its second value: once `is_empty`, and once `is_rich`.
* `send` takes the money first, and then finds no account "bne". It says `False`, but 20 euros are gone. Together, it's only 55 now.
* `send_safely` calls the same clumsy `send`, but with a copy. The mistake happens there, and the copy is thrown away.
* "Together" is a good test: in a transfer, it must never change.

Now change `new.append(list(account))` to `new.append(account)`, and run it again. Look at the second "Afterwards". (To start over: Discard changes.)

## More examples

Take these if one of the ideas is still foggy.

**1. First this, then that.** Two people look for a seat. Each table has room for 4. They like a table where somebody already sits, and take an empty one only if there's none:

```python
tables = [0, 4, 2, 0]
choice = None
for number, people in enumerate(tables):
    if 0 < people <= 2:
        choice = number
        break
if choice is None:
    for number, people in enumerate(tables):
        if people == 0:
            choice = number
            break
print("table", choice)
```

```text
table 2
```

Table 0 is empty and comes first, but table 2 is better. With only one loop that takes "the first one that's possible", they'd sit at table 0. (`break` ends a loop, 5k. In a function, `return` does it.)

**2. The zero that looks like nothing.** The same question, asked in two ways:

```python
def find(names: list[str], name: str) -> int | None:
    for number, other in enumerate(names):
        if other == name:
            return number
    return None

for name in ["kim", "ada", "zoe"]:
    number = find(["ada", "kim"], name)
    print(name, number, "| if number:", bool(number), "| is not None:", number is not None)
```

```text
kim 1 | if number: True | is not None: True
ada 0 | if number: False | is not None: True
zoe None | if number: False | is not None: False
```

Ada is there, at place 0. `if number:` can't tell her from Zoe, who isn't there at all.

**3. A tool with two values.** A cook gets a list of steps, and somebody else decides how a step is done:

```python
from collections.abc import Callable

def stir(pot: list[str], what: str) -> bool:
    pot.append(what)
    return len(pot) <= 3        # False: it's too full now

def cook(steps: list[str], do: Callable[[list, str], bool]) -> str:
    pot = []
    for step in steps:
        if not do(pot, step):
            return f"stopped at {step}"
    return "done: " + ", ".join(pot)

print(cook(["water", "salt", "rice"], stir))
print(cook(["water", "salt", "rice", "peas", "corn"], stir))
```

```text
done: water, salt, rice
stopped at peas
```

`do(pot, step)` does two things: it changes the pot, and it says if that went well. `if not do(...)` calls it and looks at the answer, all in one line.

**4. A booking, all or nothing.** A family wants seats in three trains, one after the other. One without the others is useless:

```python
def book(free: dict[str, int], trains: list[str], people: int) -> dict[str, int] | None:
    new = dict(free)            # the values are numbers, so this copy is enough
    for train in trains:
        if new[train] < people:
            return None
        new[train] -= people
    return new

free = {"A": 9, "B": 5, "C": 2}
print(book(free, ["A", "B"], 4))
print(book(free, ["A", "B", "C"], 4))
print(free)
```

```text
{'A': 5, 'B': 1, 'C': 2}
None
{'A': 9, 'B': 5, 'C': 2}
```

In the second booking, seats in A and B were already taken from the copy when C failed. In `free`, you see nothing of that.

**5. Now you.** What does this print?

```python
rooms = [["lamp", 1], ["chair", 4]]
other = list(rooms)
other[1][1] = 6
other[0] = ["table", 2]
print(rooms)
```

<details><summary>Answer</summary>

```text
[['lamp', 1], ['chair', 6]]
```

`list(rooms)` is a shallow copy. `other[1][1] = 6` changes something *in* an inner list, and both share that. `other[0] = [...]` puts a new inner list into the *outer* list, and there are two of those. So the lamp stays.

</details>

## Your turn
Open [`backpack.py`](backpack.py), and write the six functions. Then go to the market:

```powershell
py play.py
```

Space: pick up a shell. **1** to **5**: trade. A click on a slot throws one of these things away. **N**: new game. You've made it with a raft and 3 bread in your backpack.

| You've written | What the game does then |
|---|---|
| nothing yet | you see the market, and Space gives you a line about a missing function |
| `find_slot` and `put_in` | shells go into your backpack, until it's full |
| `how_many` | the line at the bottom counts your bread |
| `take_away` | a click on a slot throws something away |
| `real_copy` and `trade` | the sellers trade with you. Try it with a full backpack, too! |

Some help on the way:

* `put_in` doesn't have to search. `find_slot` does that.
* `take_away` gives back how many it really took. `trade` can use that: if it's fewer than the price, you couldn't pay. That happened on the copy, so it's no problem.

Then go back with `cd ..\..\..`, and check: `py check.py L19`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `TypeError: 'NoneType' object is not subscriptable` | you looked into an empty slot | first `slot is not None and`, then `slot[0]` |
| a new slot is used, although there's room next to the same thing | one loop does both jobs, and an empty slot came first | part 1: two loops, one after the other |
| nothing goes into the first slot | `if number:` | `if number is None:` |
| a slot shows "0 of 5" | it's used up, but it isn't `None` | `pack[number] = None`, with the number from `enumerate` |
| things disappear although it says "No deal" | the copy shares its slots with the old backpack | part 4: a new list for each slot |
| `TypeError: 'bool' object is not callable` | you wrote `wanted = wanted(...)`: now the name means the answer, and the function is gone | another name for the answer, or no name at all: `if wanted(...):` |
| `can't open file '...play.py'` | the terminal is in another folder | `cd` into this lesson's folder |

If you've been at this for more than 180 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Work out the first two in your head, before you run anything. Save, then check from the main course folder: `py check.py L19`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Somebody says: "My trade gives back `None` when there's no room. But the shells are gone anyway." What are two possible reasons?

<details><summary>One good answer</summary>Perhaps they work on the old backpack, and not on a copy. Or they do have a copy, but a shallow one. Then the outer list is new, but the slots are the same ones, and the shells are taken out of both. Each slot has to be copied, too.</details>

## Stop point
✅ Good place to stop, or carry on with [L20: a saved game that you can't trust](../L20_save_file/README.md).

## Optional challenge
What's the fewest moves that you need? Each shell, each trade and each thing that you throw away counts. It's possible in 25. (Tip: does every bread cost the same?) Or add a seller of your own to `OFFERS` at the top of [`play.py`](play.py). (Not graded.)

---
← [L18: Jump](../L18_jump/README.md) · Next: **[L20: A saved game that you can't trust →](../L20_save_file/README.md)**
