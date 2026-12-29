# L3: Crates: movement, walls and undo

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L3: Crates: movement, walls and undo**

**Time:** 45–75 min · **Before you start:** [L1: tic-tac-toe](../L1_tic_tac_toe/README.md). (You don't need L2 for this one.)

**Ready?** Can you say what `x, y = (4, 2)` does? And how to put something into a set, and take it out again? If not, reread [5o](../../course5-pythonFromZero/5o_tuples_sets/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L1: somebody clicks on a square. Which two questions does the program ask before it puts a mark there, and in which order?
   <details><summary>Answer</summary>First: is there such a square at all? Then: is it free? The other way round, a wrong number stops the program, or finds the wrong square.</details>
2. From 5o: what can a set do faster than a list, and what does it not have?
   <details><summary>Answer</summary>It says at once if something is in it. It has no order, so there's no first one, and each thing is in it only once.</details>
3. From 3i: OneDrive keeps your files in step on two computers. Why isn't that a backup?
   <details><summary>Answer</summary>It copies your mistakes, too. If you delete or ruin a file, it's soon ruined on the other side as well.</details>

## Why it matters
Something moves, and the world says no: a wall, a door, a crate that's stuck. That's in nearly every game. And then somebody presses Ctrl+Z. Undo is one of the most useful things that a program can have, and there's a trap in it that has caught nearly everybody who has ever written one.

![A room with a wall in the middle and a gap in it. One crate stands on its goal and is green, another one waits on the left](finished.svg)

In words: you're the round one. You can push a crate, but not pull it, and only one at a time. When each crate stands on a yellow point, the level is solved. (The first game of this kind was *Sokoban*, "warehouse keeper", from Japan, in the early 1980s.)

## You will be able to
- move in four directions with one line of code
- decide if a step is possible, by looking ahead
- build an undo key, and explain why it needs copies

## New words
- **[collision](../../course0-computerFoundations/GLOSSARY.md#collision-games)**: two things want to be in the same place. The game has to notice it, and decide what happens.
- **[snapshot](../../course0-computerFoundations/GLOSSARY.md#snapshot)**: a copy of everything, as it is at this moment.

## The idea

**1. A place is a pair, and so is a step.** The room is a grid. x counts the columns from left to right. y counts the rows, from the top **down**. (Screens have done it like this from the beginning. It feels strange for a day.)

| Direction | Step | From (3, 1) |
|---|---|---|
| left | `(-1, 0)` | `(2, 1)` |
| right | `(1, 0)` | `(4, 1)` |
| up | `(0, -1)` | `(3, 0)` |
| down | `(0, 1)` | `(3, 2)` |

So a step is "add the two numbers of the direction". With a dictionary from the name to the pair (5n), one line does it for all four directions, and you need no `if` at all.

**2. Look before you step.** Which place is in front of the player? If a crate is there, which place is behind it? That's the same function, called twice:

![Four cases: free floor, yes. A wall, no. A crate with free floor behind it, yes, and the crate moves too. A crate with a wall or another crate behind it, no](push.svg)

In words: only two places decide. If there's a wall in front, it's a no. If there's a crate in front, the place behind it has to be free of walls *and* of other crates. In all other cases, you can go.

The walls are a set of places, and so are the crates. So each of these questions is an `in` (5o).

**3. What changes, and what doesn't.** The walls and the goals never move. They're in the dictionary `level`. The player and the crates do: they're in `state`. It pays to keep these two apart, because then a whole moment of the game is one small thing, that you can put away.
The hints in `crates.py` say it, too: `Level = dict[str, set[Place]]` is a dictionary, with texts as keys and sets of places as values. `State` is only a `dict`, because its two values are of different kinds: one place, and a set of places.

**4. Undo is a list of moments.** Each step makes a **new** state, and the program puts it at the end of a list, `history`. The last one is what you see. Undo takes the last one away, and there's the one before it, with everything in its old place. You don't have to calculate anything backwards.

That works only if the old states stay as they were. And here's the trap:

```python
state = {"player": (1, 2), "crates": {(2, 2)}}
crates = state["crates"]            # NOT a copy: a second name for the same set
crates.add((9, 9))
print(state["crates"])              # (9, 9) is in here, too
```

`=` never copies a set, a list or a dictionary. It gives the same thing one more name. A real copy has to be made: `set(state["crates"])` makes a new set with the same things in it. (For a list, `list(...)` does it.)

![Above: three states that share one set, so all three show the crate at (4, 2). Below: each state has its own set, with (2, 2), (3, 2) and (4, 2)](undo.svg)

In words: without a copy, all the old states show where the crate is *now*, because there's only one set. With a copy for each state, each one shows where the crate was *then*. This is 3i again: a sync shows you the same mistake everywhere. A backup is a copy that nobody changes any more.

**5. Done?** The level is solved if there's a crate on every goal. The crates are a set, and the goals are a set. Two sets are equal (`==`) if the same things are in them, no matter in which order.

## Demo
**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see steps, a wall, and undo with copies.

```powershell
cd courses\trackL-gamesAndGraphics\L3_crates
py demo.py
```

[`demo.py`](demo.py) moves a robot through a small room. It collects keys. Read it, then run it. **You should see:**

```text
E is blocked. The robot stays at (1, 0)
S to (1, 1)   keys left: [(3, 2)]
S to (1, 2)   keys left: [(3, 2)]
E to (2, 2)   keys left: [(3, 2)]
E to (3, 2)   keys left: []
Undo, until we're back at the start:
  at (2, 2)   keys left: [(3, 2)]
  at (1, 2)   keys left: [(3, 2)]
  at (1, 1)   keys left: [(3, 2)]
  at (1, 0)   keys left: [(1, 1), (3, 2)]
```

* Undo brings the keys back, too. Nobody wrote code for "put the key back".
* If a step isn't possible, `step` gives back the *old* state, and nothing is added to the history.

Now change `set(state["keys"])` to `state["keys"]`, and run it again. Look at the last line: at the start, both keys should be there. That's the bug from the picture. (To start over: Discard changes.)

## More examples

Take these if one of the ideas is still foggy.

**1. A way as a list of steps.** Where does somebody end up?

```python
STEPS = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
x, y = 5, 5
for direction in ["up", "up", "left", "down"]:
    dx, dy = STEPS[direction]
    x, y = x + dx, y + dy
    print(direction, "->", (x, y))
```

```text
up -> (5, 4)
up -> (5, 3)
left -> (4, 3)
down -> (4, 4)
```

Up makes y *smaller*. If something goes the wrong way in your game, look at that first.

**2. The copy that isn't one, with a list.** A price list before and after a sale:

```python
prices = [10, 20, 30]
old = prices
backup = list(prices)
prices[0] = 5
print("old:   ", old)
print("backup:", backup)
```

```text
old:    [5, 20, 30]
backup: [10, 20, 30]
```

`old = prices` looked like a backup. It was only a second label on the same box.

**3. Equal is not the same as "all in".** Three parcels have to go to three shelves:

```python
shelves = {"A1", "A2", "B1"}
print({"B1", "A1", "A2"} == shelves)
print({"A1", "A2", "C9"} == shelves)
print({"A1", "A2"} == shelves)
```

```text
True
False
False
```

The order doesn't matter. But a wrong one makes it `False`, and so does a missing one.

**4. Undo in an office program.** A text editor keeps its history as a list of texts, just like your game. Somebody types "Dear Kim", then deletes everything by mistake, then presses undo once:

```python
history = [""]
for text in ["Dear", "Dear Kim", ""]:
    history.append(text)
history.pop()
print(repr(history[-1]), "with", len(history), "states left")
```

```text
'Dear Kim' with 3 states left
```

(`repr` shows a text with its quotes, so that you can see an empty one.)

**5. Now you.** The player stands at (2, 3) and wants to go right. There's a crate at (3, 3), and another one at (4, 3). There are no walls near. Is it possible? And is it possible if the second crate is at (5, 3)?

<details><summary>Answer</summary>

No: the place in front has a crate, and the place behind it, (4, 3), has one, too. With the second crate at (5, 3), it's possible: (4, 3) is free then. After the step, the player is at (3, 3), and the two crates are side by side at (4, 3) and (5, 3). The next step to the right would be a no.

</details>

## Your turn
Open [`crates.py`](crates.py), and write the five functions. What `level` and `state` look like stands at the top of the file.

```powershell
py play.py
```

Arrow keys: walk. **U**: undo. **R**: start the level again. **N**: next level. There are four.

| You've written | What the game does then |
|---|---|
| nothing yet | you see the first room, and an arrow key gives you a line about `move` |
| `next_place`, `can_move`, `move` | you walk and push |
| `is_solved` | a yellow banner when you're done |
| `undo` | U takes back a step. Try it right after a push! |

Then go back with `cd ..\..\..`, and check: `py check.py L3`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| up and down are swapped | y grows downwards | use `DIRECTIONS`, and don't change it |
| after U the player is back, but the crate isn't | the states share one set of crates | `set(state["crates"])`, and change only the copy |
| two crates move at once, or one goes into the wall | only the place in front was checked | look at the place *behind* the crate for walls and for crates |
| there are more and more crates | the new place was added, but the old one is still in the set | `discard` the old place first |
| `IndexError: list index out of range` after U | the history is empty | the first state always stays |
| `TypeError: 'NoneType' object is not subscriptable` | `move` gave back nothing | `return` on both ways: the new state, or the old one |
| `can't open file '...play.py'` | the terminal is in another folder | `cd` into this lesson's folder |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Work out the first two in your head, before you run anything. Save, then check from the main course folder: `py check.py L3`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Somebody says: "My undo key moves the player back, but the crates stay where they are." What did they forget?

<details><summary>One good answer</summary>To copy the crates. All the states have the same set, so a push changes the past as well. The player is a tuple, and that's a new one each time, so the player goes back correctly. Each state needs its own copy of the set.</details>

## Stop point
✅ Good place to stop, or carry on with [L4: mines](../L4_mines/README.md).

## Optional challenge
Build a level of your own. `LEVELS` at the top of [`play.py`](play.py) shows how: each level is a picture made of signs. Then ask somebody to solve it. Careful: a crate in a corner can never come out again. (Not graded.)

---
← [L2: an opponent that never loses](../L2_never_loses/README.md) · Next: **[L4: mines →](../L4_mines/README.md)**
