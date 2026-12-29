# C6g: Snake

[README](../../../README.md) › [Courses](../../README.md) › [trackC](../README.md) › **C6g: Snake**

**Time:** 75–120 min · **Before you start:** [C6b: tuples](../6b_tuples/README.md) and [C6d: the deque](../6d_doubly_linked/README.md)

**Ready?** Can you say which cell is above `(4, 2)`? If not, look at the grid in [C6b](../6b_tuples/README.md).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From C6d: a queue in a shop: at which ends of a deque do people come in and go out?
   <details><summary>Answer</summary>In at the back, out at the front. Both are O(1).</details>
2. From C6b: why can a tuple go into a set, and a list can't?
   <details><summary>Answer</summary>A set needs a hash that never changes. A tuple can't change, a list can.</details>
3. From 1e: a program opens a file by its plain name, like <code>clue.txt</code>. In which folder does it look?
   <details><summary>Answer</summary>In the current folder, the one that your terminal is in.</details>

## Why it matters
This is the first program where two structures work together: one is good at order, the other at questions. Nearly every bigger program is built like that. And you get to play it.

## You will be able to
- choose a structure for a job, and say why
- keep two structures in step
- make a game with luck in it testable

## New words
- **[seed](../../course0-computerFoundations/GLOSSARY.md#seed)**: the start value of a random generator. The same seed gives the same "random" numbers.

## The idea

**1. A step changes only the two ends.** The snake is a [deque](../../course0-computerFoundations/GLOSSARY.md#deque) of cells, with the head at the front:

![Before the step the head is at (3, 1). After one step down there is a new head at (3, 2), and the tail at (1, 2) is gone](step.svg)

In words: it looks as if the whole snake moves. But only a new head goes in at the front, and the tail goes out at the back. That's O(1), also for a snake with 1,000 cells. When it eats, the tail stays, and so the snake is one longer.
Python has a finished deque, so you don't need yours from C6d: `appendleft(x)` puts something in at the front, `pop()` takes out the last one. `body[0]` is the head, `body[-1]` is the tail.

**2. A set next to it for one question.** "Is there already snake in this cell?" With a deque, Python would have to look at one cell after the other. A set answers in one step (C6b). So the game keeps both: `body` for the order, and `occupied` for the question.
The price: whenever you change one of them, you have to change the other one too. If you forget it once, the snake crashes into a cell that looks empty. For a set, it's `add(cell)` and `discard(cell)`.

**3. A direction is a pair, too.** `DIRECTIONS["up"]` is `(0, -1)`: x stays, y gets one smaller. So a step is `(x + dx, y + dy)`, for all four directions with the same line, and without four `if`s.
Turning around on the spot isn't allowed, because the snake would bite its own neck. `OPPOSITE` tells you which direction that is.

**4. The order inside a step matters.** Look first, then move:

```mermaid
flowchart TD
    A["new head = head + direction"] --> C{"off the board,<br>or into the body?"}
    C -->|"yes"| X["game over,<br>nothing moves"]
    C -->|"no"| E{"is there food?"}
    E -->|"yes"| F["new head in, tail stays,<br>score + 1, new food"]
    E -->|"no"| M["new head in,<br>tail out"]
```

In words: first calculate where the head will be, then ask if that's a crash, and only then change anything.
There's one tricky case: the head goes into the cell where the tail is *now*. If the snake doesn't eat, the tail leaves in the same step, so there's room. If it eats, the tail stays. But then the new head is where the food is, and food is never placed on the snake.

**5. Luck that you can repeat.** How do you test a game with random food? With a [seed](../../course0-computerFoundations/GLOSSARY.md#seed): `random.Random(7)` is a dice cup of your own, and it falls the same way each time you start it with 7. The grader plays your game and the reference with the same seed, and compares every step.
That only works if both choose from the same list in the same order. That's why the free cells have to be **sorted** before `self.rng.choice(free)`: a set has no order that you could count on.
(For passwords and keys, a seed that somebody can guess would be a disaster. There you use Python's module `secrets`.)

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** use a deque and a set side by side, and repeat some luck.

```powershell
cd courses\trackC-dataStructures\6g_snake
py demo.py
```

[`demo.py`](demo.py) isn't a game: it's a small shop where only three people fit in. Read it, then run it. **You should see:**

```text
['ada'] newest: ada  oldest: ada
['ben', 'ada'] newest: ben  oldest: ada
['cleo', 'ben', 'ada'] newest: cleo  oldest: ada
ada leaves
['dan', 'cleo', 'ben'] newest: dan  oldest: ben
is ben inside? True
is ada inside? False
the robot is at (6, 3)
seed 7, twice the same? True
seed 7 and seed 8, the same? False
```

Now put a `#` in front of the line `names.discard(left)`. Which answer is wrong now? That's the most common mistake in this lesson. (To start over: Discard changes.)

## More examples

Small pieces that you'll need for the game, or that can go wrong. Skip them if you want to start.

**1. A deque from both sides.** Follow it step by step:

```python
from collections import deque

line = deque(["b", "c"])
line.appendleft("a")
print(list(line), line[0], line[-1])
gone = line.pop()
print(list(line), "gone:", gone)
```

```text
['a', 'b', 'c'] a c
['a', 'b'] gone: c
```

`appendleft` changes the front, `pop` changes the back. The middle never moves.

**2. A set can't count.** In the shop of the demo, ada comes in twice, for example with two bags. Then one of the two leaves:

```python
inside = ["ada", "ben", "ada"]
names = set(inside)
print(len(inside), len(names))
inside.pop()
names.discard("ada")
print("ada" in inside, "ada" in names)
```

```text
3 2
True False
```

The list still has an ada, and the set hasn't. A set only knows "there" or "not there", so it can only stand in for a list in which nothing comes twice. In Snake, that's true: no cell is in the body twice. But it has to be true *at every moment*, so think about which of the two you change first.

**3. The same dice, but another list.** Two programs use the same seed. One of them has its list in another order:

```python
import random

first = random.Random(5).choice(["ada", "ben", "cleo", "dan"])
second = random.Random(5).choice(["dan", "cleo", "ben", "ada"])
print(first == second)
third = random.Random(5).choice(sorted(["dan", "cleo", "ben", "ada"]))
print(first == third)
```

```text
False
True
```

The dice choose a *place*, not a name. The same place in another order is somebody else. So when you want to repeat something, the seed isn't enough: everything else has to be the same, too.

**4. Now you.** A robot stands at `(0, 2)` on a board that's 4 wide and 3 high. It goes up, up, and left. Is it still on the board?

<details><summary>Answer</summary>

No. Up makes y smaller: <code>(0, 1)</code>, then <code>(0, 0)</code>. Both are fine. Left makes x smaller: <code>(-1, 0)</code>, and that's off the board. In a Python list, index -1 wouldn't even give an error, it would be the last one. So you have to check it yourself, before the step.

</details>

## Your turn

Write the three methods in [`snake.py`](snake.py): `place_food`, `turn` and `step`. The rules are at the top of the file, exactly as the grader plays them. The rest is given.

Start with `place_food`: go through all cells of the board, and collect the free ones. Then `turn`. Before you write `step`, take squared paper, and play three steps with a snake of three cells.

Is the grader happy? Then play it: `py play_snake.py`, with the arrow keys, and R to start again. The window is made with `tkinter`, which comes with Python. You don't have to understand that file, but have a look: it only calls your `turn` and `step`, and draws `body`. The game knows nothing about the window, and that's why the grader can play it without one.

Then go back with `cd ..\..\..`, and check: `py check.py C6g`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the snake dies in an empty cell | a cell was taken from `body`, but not from `occupied` | change both, right after each other |
| it goes up when you press down | `y` grows downwards | use `DIRECTIONS`, and don't calculate it yourself |
| the food is somewhere else than in the reference | the free cells aren't sorted, or `choice` was called too often | one `self.rng.choice(sorted list)` per food |
| the snake dies when it follows its own tail | the exception in rule 4 | ask: is it the tail's cell, and am I not eating? |
| `No module named 'tkinter'` | on some Linux systems it's a package of its own | `sudo apt install python3-tk`. On Windows it's part of Python |
| `IndexError: Cannot choose from an empty sequence` | there's no free cell left: you've won | check that before `choice` |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py C6g`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

The snake is stored twice, in a deque and in a set. Isn't one of them enough?

<details><summary>One good answer</summary>Each one is good at something. The deque knows the order, so it knows which cell is the tail. The set can say in one step whether a cell is taken. With only one of them, one of the two jobs would be slow, or impossible. The price is that both have to be changed together.</details>

## Stop point
✅ Good place to stop, or carry on with [C1c: A function that calls itself](../1c_recursion/README.md).

## Optional challenge
Change `play_snake.py` so that the snake gets faster with each point. `TICK_MS` is the pause between two steps, in thousandths of a second. (Not graded.)

---
← [C6d: The deque](../6d_doubly_linked/README.md) · Next: **[C1c: A function that calls itself →](../1c_recursion/README.md)**
