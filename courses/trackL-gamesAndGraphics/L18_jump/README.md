# L18: Jump: gravity and solid ground

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L18: Jump: gravity and solid ground**

**Time:** 60–90 min · **Before you start:** [L6: Bricks](../L6_bricks/README.md)

**Ready?** Can you say what `math.floor(3.8)` gives, and why `range(2, 5)` has no 5 in it? (3, the whole number below. And a range stops *before* its end.) If the second one isn't clear, reread the table in [5j](../../course5-pythonFromZero/5j_for_loops/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L6: why does a game move things by speed times time, and not by a fixed number of pixels for each picture?
   <details><summary>Answer</summary>A fast computer shows more pictures per second. With a fixed number per picture, everything would be faster there. With speed times time, it's the same everywhere.</details>
2. From L3: the player wants to go one step to the right. What does the program look at before it moves the player?
   <details><summary>Answer</summary>At the place where the player would be then. If there's a wall, the step isn't done.</details>
3. From 5j: you need the numbers 4, 5 and 6 in a <code>for</code> loop. How do you write the range?
   <details><summary>Answer</summary><code>range(4, 7)</code>. The end isn't included, so it's one more than the last number.</details>

## Why it matters
In L6, the ball flew straight on until it hit something. Here you get **weight**: you run, jump, and land on things. Every game in which somebody jumps works like this. And "check the whole way, not only where you arrive" is a rule that helps far beyond games: a machine that looks at a sensor only once per second misses everything that happens in between.

![A level from the side: ground with two pits, small islands with coins, a flag at the top on the right, and the player in the middle of a jump](finished.svg)

In words: you run over the ground, jump over the pits and onto the islands, and collect the coins. When you have all of them, the flag turns red, and you can finish the level.

## You will be able to
- make something fall as real things do, faster and faster
- find all cells of a grid that a body touches
- walk, fall and land without getting stuck in a wall
- explain why something can fly through a wall, and prevent it

## New words
- **[gravity (games)](../../course0-computerFoundations/GLOSSARY.md#gravity-games)**: a number that's added to the speed all the time, so that things fall faster and faster.
- **[tunneling (games)](../../course0-computerFoundations/GLOSSARY.md#tunneling-games)**: something fast jumps over a thin wall between two pictures, and never touches it.

## The idea

**1. Gravity changes the speed.** In L6, the speed changed the place: `y + vy * seconds`. That's still true. Now there's a second step before it: [gravity](../../course0-computerFoundations/GLOSSARY.md#gravity-games) changes the *speed*, in the same way. If the speed grows by 10 in each second, it grows by 10 x 0.2 = 2 in a fifth of a second.

```python
speed = -4
for look in range(5):
    print(speed, end="  ")
    speed = speed + 10 * 0.2
print()
```

```text
-4  -2.0  0.0  2.0  4.0  
```

**y grows down here**, as in L3 to L7. So a speed above 0 means *down*, and a jump starts with a speed *below* 0. Look at the five numbers again: up fast, up slowly, still for a moment, down slowly, down fast. That's a whole jump. Nobody had to program the top of it.

In real life, the air stops you from getting faster and faster. A game does that with a highest speed. `min(speed, 15)` gives the *smaller* one of the two, so never more than 15.

**2. A body touches more than one cell.** The player in L3 was always in exactly one cell. Now you can stand anywhere, also half on one cell and half on the next. Then both of them have to be free:

![Three times the same body on a grid. It touches one cell, two cells side by side, or four cells](cells.svg)

In words: on the left, the body fits into one cell. In the middle, it reaches from 4.6 to 5.3, so it's in the columns 4 and 5. On the right, it's also between two rows, and it touches four cells.

You get the numbers in one direction like this: where does the body begin, and where does it end? Take the whole number below, for both. Everything between them is touched, too:

```python
import math

begin, long = 11.4, 2.8
first = math.floor(begin)
last = math.floor(begin + long)
print(first, last, list(range(first, last + 1)))
```

```text
11 14 [11, 12, 13, 14]
```

The **+ 1** is there because a range stops before its end. Without it, 14 would be missing. `list(...)` makes a real list out of the range, so that you can print it and look at it.
And why not `int`? Left of the level, x is below 0. `int(-0.3)` is 0, and that's inside. `math.floor(-0.3)` is -1, one column outside, and that's true.

For a whole body, you need the columns *and* the rows, so it's a loop in a loop, as in L4. If you find something in **one** of the cells, the answer is no, at once. Only after *all* of them, it's yes. So the `return True` stands after the loops, and not in them.

**3. A step in two parts, and solid ground.** You run to the right and fall at the same time. There's a wall on your right. If you refuse the whole step, you hang in the air at the wall, as if you were glued to it. So take the step apart:

1. First only sideways. Is there room? Then go.
2. Then only down (or up), from the place where you are *now*. Is there room? Then go.

At the wall, part 1 is refused, and part 2 isn't. So you slide down. On the ground, it's the other way round: down is refused, and to the side is fine. That's why you can run on it. "Solid ground" is nothing else than a place where the way down is always refused.

When may you jump? Only if you **stand** on something. How do you know that? Ask the same question for a place that's a tiny bit lower. If there's no room for you there, something is under your feet.

**4. Steps that are too long.** You fall with 15 cells per second. On a slow computer with 5 pictures per second, that's 15 x 0.2 = 3 cells for each picture. The game only looks at the place where you *arrive*:

![On the left, one long step from above the floor to below it. On the right, short steps that stop on the floor](slices.svg)

In words: on the left, there's room before the step, and there's room after it. The floor is in between, and nobody has looked there. On the right, the same way is cut into short pieces. One of them would end in the floor, so it's refused, and you stand.

This is called [tunneling](../../course0-computerFoundations/GLOSSARY.md#tunneling-games). The repair is in `play.py`: it cuts each way into pieces of at most 0.05 cells, and calls your `step` for each of them. The highest speed from part 1 helps, too, because it limits the number of pieces. With the key **B** you can switch the repair off, and fall through the floor.

**This comes back in [L16](../L16_milocraft/README.md)**, where you walk through a world of blocks. Your body, the touched cells and the step in parts are the same there, with one more direction. One thing is turned around: in L16, y grows **up**. Then a jump is above 0, falling is below 0, and the highest speed becomes a *lowest* number. The ideas stay the same, only the signs change. [L22](../L22_digger/README.md) shows you that in small.

## Demo
**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see a speed that grows, a car on several parking spaces, and a parcel that misses the floor.

```powershell
cd courses\trackL-gamesAndGraphics\L18_jump
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
A parcel falls. y counts down from the top, in meters. We look 5 times per second.
  after 0.0 s:  y =  0.00   speed =  0.0
  after 0.2 s:  y =  0.40   speed =  2.0
  after 0.4 s:  y =  1.20   speed =  4.0
  after 0.6 s:  y =  2.40   speed =  6.0
  after 0.8 s:  y =  4.00   speed =  8.0
  after 1.0 s:  y =  6.00   speed = 10.0
Parking spaces are 1 wide: number 4 goes from 4 to 5. Which ones does this car stand on?
  from 4.1 to 4.9: the spaces [4]
  from 4.6 to 5.4: the spaces [4, 5]
  from 4.6 to 6.3: the spaces [4, 5, 6]
There's a floor between y = 6 and y = 7. The parcel falls with 20 meters per second.
  a look every 0.2 s: now it's at y = 8.5, and has never touched the floor
  a look every 0.02 s: stopped at y = 6.1
```

* The speed grows evenly, by 2 each time. The way doesn't: 0.4, then 0.8, then 1.2. That's what falling looks like.
* The long car in the third line touches the space 5 without beginning or ending there. A look at both ends isn't enough.
* The parcel went from 4.5 to 8.5 in one step of 4. Change `0.2` in the last part to `0.1`, and see where it stops. (To start over: Discard changes.)

## More examples

The same ideas in other places. Skip them if you want to start.

**1. A limit with min.** A bath tub gets 25 liters per minute, and holds 140:

```python
liters = 60
for minute in range(1, 6):
    liters = min(liters + 25, 140)
    print("minute", minute, "->", liters)
```

```text
minute 1 -> 85
minute 2 -> 110
minute 3 -> 135
minute 4 -> 140
minute 5 -> 140
```

`min` for "not more than", `max` for "not less than". Many people mix them up. Test with a number that's clearly too big.

**2. Which days does a hotel guest need?** Somebody arrives on day 3 at noon (3.5) and stays for 2.75 days:

```python
import math

arrives, stays = 3.5, 2.75
first, last = math.floor(arrives), math.floor(arrives + stays)
print("with + 1:   ", list(range(first, last + 1)))
print("without + 1:", list(range(first, last)))
```

```text
with + 1:    [3, 4, 5, 6]
without + 1: [3, 4, 5]
```

Without the + 1, the room would be given to somebody else on the last day.

**3. One "no" is enough.** Four people want to sit together. Are all of these seats free?

```python
def all_free(rows: list[str], wanted_rows: list[int], wanted_seats: list[int]) -> bool:
    for row in wanted_rows:
        for seat in wanted_seats:
            if rows[row][seat] == "x":
                return False
    return True

cinema = ["..x...", "......", "x....."]
print(all_free(cinema, [0, 1], [3, 4]))
print(all_free(cinema, [0, 1], [2, 3]))
print(all_free(cinema, [1, 2], [0, 1]))
```

```text
True
False
False
```

`return False` leaves both loops at once. If `return True` was *in* the loop, the function would only look at the first seat, and then say yes.

**4. Now you.** A body begins at y = 8.3 and is 0.9 high. Which rows does it touch? And if it begins at y = 8.05?

<details><summary>Answer</summary>

From 8.3 to 9.2: the rows <b>8 and 9</b>. From 8.05 to 8.95: only row <b>8</b>. So you can stand in a passage that's one cell high, if you're in the right place.

</details>

## Your turn
Open [`jump.py`](jump.py), and write the five functions. The exact rules are under each `def`. Then:

```powershell
py play.py
```

| Key | |
|---|---|
| left, right (or A, D) | run |
| space | jump |
| R, N | from the start, next level |
| C | show the cells that you touch |
| B | bad steps: 5 long ones per second, without the repair |

| You've written | What the game does then |
|---|---|
| nothing | you see the level, and the line at the bottom says which function is missing |
| `fall`, `cells`, `has_room` and `step` | you fall, land and run. **C** shows the cells that you touch |
| `on_ground` | you can jump. Now it's a game |

They need each other, so you see something only when four of them are there. The grader tests them one after the other, so ask it earlier. Go back with `cd ..\..\..`, and check: `py check.py L18`.

**When it works, press B**, and jump around a bit on the islands. Sooner or later, you fall through one. That's part 4, live.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| you fall through everything | `cells` leaves out the last cell, so nobody looks at your feet | `last + 1` in the range |
| you stick to walls in the air | the step is tested as a whole | two `if`s: first x, then y |
| you walk half into a wall | only one cell is looked at | loop over `cells(x, WIDE)` and `cells(y, HIGH)` |
| there's room everywhere | `return True` is in the loop, so only the first cell counts | it belongs after both loops, one level to the left |
| you fall up | the sign: y grows down here | gravity is *added* |
| `IndexError: list index out of range` | you've jumped or fallen out of the level | ask `0 <= row < len(level)` first, and then look into the level |
| `can't open file '...play.py'` | the terminal is in another folder | `cd courses\trackL-gamesAndGraphics\L18_jump` |

If you've been at this for more than 180 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Work out the first one in your head, before you run anything. Save, then check from the main course folder: `py check.py L18`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You run off the edge of an island. What happens in the program until you stand on the ground below?

<details><summary>One good answer</summary>In each picture, gravity adds a bit to my speed, and the speed times the time gives the way down. It's cut into short pieces. For each piece, the program asks for all cells that my body would touch if there's room. As long as I stood on the island, the answer was no. Now it's yes, so I fall, faster and faster. When my feet would be in the ground, the piece is refused, and my speed goes back to 0. Then I stand.</details>

## Stop point
✅ Good place to stop, or carry on with [L19: the backpack](../L19_backpack/README.md).

## Optional challenge
In [`play.py`](play.py), the levels are lists of texts. Build one of your own, with 12 texts of 26 characters. How far and how high can you jump? Test it, or calculate it: `JUMP` is 12, and gravity takes 30 away per second. Or change `GRAVITY` in `jump.py` to 10, and you're on the moon. (Change it back before you ask the grader. Not graded.)

---
← [L7: life](../L7_life/README.md) · Next: **[L19: Backpack →](../L19_backpack/README.md)**
