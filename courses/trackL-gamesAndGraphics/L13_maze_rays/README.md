# L13: A maze in 3D, part 1

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L13: A maze in 3D, part 1**

**Time:** 90–150 min · **Before you start:** [L12: A planet](../L12_planet/README.md)

**Ready?** Can you write a `while True` loop that ends with a `return`? If not, reread [5k](../../course5-pythonFromZero/5k_while_loops/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L12: you send a ray through a pixel. What do you want to know from it?
   <details><summary>Answer</summary>What it hits first, and how far away that is. Then you know the color of the pixel.</details>
2. From L10: a tree is 2 m away, and an equally high one 6 m. How much smaller does the second one look?
   <details><summary>Answer</summary>Three times smaller, because you divide by the distance.</details>
3. From 5k: which mistake makes a <code>while</code> loop run forever?
   <details><summary>Answer</summary>Nothing in the loop changes the answer to its question, or the <code>break</code> or <code>return</code> is never reached.</details>

## Why it matters
In 1992, *Wolfenstein 3D* let people run through a building in 3D, on office PCs that were thousands of times slower than yours. It wasn't real 3D. It was a flat map and one clever idea: **one ray for each column of the screen**, and not for each pixel. That's 160 rays, and not 16,000. Today you write exactly this, and then you walk through your own maze.

![A view into a hall with orange walls. In the corner, a small map shows the maze from above, with yellow lines where the rays fly](scene.png)

In words: on the left at the top is the whole truth, a flat map of `#` and `.`. The yellow lines are the rays. All the rest of the picture is made from their lengths.

## You will be able to
- follow a ray through a grid, from line to line
- turn a distance into the height of a wall
- explain the fisheye effect, and repair it

## New words
- **[ray casting](../../course0-computerFoundations/GLOSSARY.md#ray-casting)**: sending one ray through a flat map for each column of the screen.
- **[fisheye](../../course0-computerFoundations/GLOSSARY.md#fisheye)**: straight lines look bent, as through the peephole in a door.

## The idea

**1. One ray for each column.** In this maze, all walls have the same height, and they all stand upright. So in one column of the screen there's always the same order: sky, wall, floor. The only question is: *how high is the piece of wall?* And that depends only on how far away it is. So one ray per column is enough, and it can stay on the flat map.
The map is a list of texts. The place (2.5, 1.2) is in column 2 of row 1. `math.floor` finds the cell. (Below 0, `int` would be wrong: `int(-0.3)` is 0, and that's inside of the map. `math.floor(-0.3)` is -1.) As in L8, y grows **downwards**, and the row comes first: `maze[row][column]`.

**2. How far to the next line?** You could fly in tiny steps, and look after each one if you're in a wall. The demo does that, and it needs 1,656 looks for one ray to be exact. Here's the better idea: between two grid lines, *nothing can change*. So jump from line to line.

You're at x = 2.25, and dx is 0.5. (While you fly 1, x changes by 0.5.) The next x line is at 3, so 0.75 away. You need `0.75 / 0.5 = 1.5`.
If you fly to the left, dx is below 0. Then the next line is at 2: `(2 - 2.25) / -0.5 = 0.5`. Minus divided by minus is plus, so the way is above 0, as it should be.
And if dx is 0, you fly along the lines and never cross one. The answer is `math.inf`: infinity. It's a real number for Python, and it's bigger than any other.

After the first line, the rest is easy. All x lines are the same distance apart, `1 / abs(dx)`. The same goes for the y lines and dy.

**3. From cell to cell.** Now there are two kinds of lines. You keep two numbers: how far to the next x line, and how far to the next y line. The *nearer* one comes first:

![A ray crosses the grid. It meets lines in the order x, y, x, x, y, x, and after six jumps it's in a wall](steps.svg)

In words: the ray crosses an x line (blue, 1), then a y line (red, 2), then two x lines, and so on. After each crossing, it's in a new cell. At crossing 6, the new cell is a wall.

```mermaid
flowchart TD
    A["next_x, next_y:<br>how far to the next lines"] --> B{"which one is nearer?"}
    B -->|"x"| C["column + 1 or - 1<br>next_x grows by 1 / abs(dx)"]
    B -->|"y"| D["row + 1 or - 1<br>next_y grows by 1 / abs(dy)"]
    C --> E{"is the new cell<br>a wall?"}
    D --> E
    E -->|"no"| B
    E -->|"yes"| F["return distance and side"]
```

In words: choose the nearer line, go into the next cell, and set the next line of this kind. If the new cell is a wall, you're done. If not, choose again.
Remember also *which kind* of line was the last one, "x" or "y". The window paints the two kinds in different shades, and suddenly you see the corners.

**4. Near is high.** The piece of wall is `zoom / distance` pixels high. That's `project` from L10 once more. Twice as near is twice as high.

**5. The fisheye.** If you take the length of the ray itself, you get the picture on the left:

![Two pictures of the same straight wall. On the left it's bent, and lower at the sides. On the right it's straight](fisheye.png)

In words: on the left, a straight wall bulges in the middle. On the right, it's straight, as it should be.

You stand in front of a long, straight wall. The ray in the middle hits it after 3. A ray to the side has a longer way, although the wall is just as far *ahead* of you:

![Rays to a straight wall, seen from above. The middle one is 3.00 long, the one that is turned by 35 degrees is 3.66 long. 3.66 times cos(35) is 3.00](ahead.svg)

In words: what counts for the height is how far the wall is ahead of you, and not how far the ray has flown. It's the cosine again: on L10's clock hand, "how far to the right" is now "how far ahead". So multiply the length by the cosine of the angle between the ray and the middle.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see what tiny steps cost, and that lines come at regular distances.

```powershell
cd courses\trackL-gamesAndGraphics\L13_maze_rays
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
Start at (1.5, 1.5), 25 degrees down to the right.
  steps of 0.5: wall after 2.000, looked 4 times
  steps of 0.1: wall after 1.700, looked 17 times
  steps of 0.001: wall after 1.656, looked 1656 times

The lines of the grid, the ones that stand upright (x = 2, 3, 4, ...):
  x = 2 after 0.552
  x = 3 after 1.655
  x = 4 after 2.758
  x = 5 after 3.862
From one to the next, it's always 1.103.

A long straight wall, 3 in front of you. How far is it along a ray that's turned aside?
   0 degrees: 3.00   times cos: 3.00
  15 degrees: 3.11   times cos: 3.00
  30 degrees: 3.46   times cos: 3.00
```

The tiny steps find the wall after 1.656, and the line x = 3 is at 1.655. It's the same place, and the jumps only needed three crossings (x = 2, then a y line, then x = 3). Now change the angle to 65, and find the line that stops the ray this time. (To start over: Discard changes.)

## More examples

Skip them if you want to start.

**1. When do two buses come at the same time?** One comes every 6 minutes, the other every 10. It's the same loop: always take the one that comes first.

```python
red, blue = 6, 10
for i in range(6):
    if red < blue:
        print(f"minute {red}: red")
        red = red + 6
    else:
        print(f"minute {blue}: blue")
        blue = blue + 10
```

```text
minute 6: red
minute 10: blue
minute 12: red
minute 18: red
minute 20: blue
minute 24: red
```

At minute 30, both come. The `else` takes blue first, and red has to wait one round. For a ray, that's the case where it flies exactly through a corner.

**2. Infinity is a good number to start with.** Nothing is bigger, so any real way wins:

```python
import math

next_x, next_y = math.inf, 2.5
print(min(next_x, next_y), next_x > 1000000, next_x + 1)
```

```text
2.5 True inf
```

**3. Test the edge of the world.** A list of texts has an end on each side, and `[-1]` is a trap again (L8):

```python
maze = ["###", "#.#", "###"]
for column, row in ((1, 1), (0, 1), (-2, 1), (3, 1)):
    inside = 0 <= row < len(maze) and 0 <= column < len(maze[row])
    print((column, row), maze[row][column] if inside else "outside")
```

```text
(1, 1) .
(0, 1) #
(-2, 1) outside
(3, 1) outside
```

Without the check, column -2 would be `.`, floor in the middle of nowhere. A ray that escapes there never comes back, and the program hangs.

**4. Now you.** A ray starts at x = 1.5 with dx = 0.25. After how much does it cross the lines x = 2 and x = 3?

<details><summary>Answer</summary>

(2 - 1.5) / 0.25 = <b>2</b>. From one line to the next, it's 1 / 0.25 = 4, so x = 3 comes at <b>6</b>.

</details>

## Your turn

Write the five functions in [`rays.py`](rays.py). The exact rules are under each `def`.

1. `is_wall(maze, x, y)`: `math.floor` first, then the check for outside, and only then look into the map.
2. `to_next_line(position, direction)`: three cases, three `return`s.
3. `cast(maze, x, y, dx, dy)`: this is the big one. Follow the diagram. Write the two cases, "x" and "y", one after the other. They're mirror images.
4. `straighten(distance, angle)`: one line.
5. `wall_height(ahead, zoom)`: one line.

Test `cast` by hand first, in a maze that you can overlook. Put this at the end of the file, run it, and delete it again:

```text
print(cast(["#####", "#...#", "#####"], 1.5, 1.5, 1, 0))      should be (2.5, 'x')
```

Check from the main course folder: `py check.py L13`.

**Then walk.** In this folder: `py play.py`. The arrows walk and turn, M shows or hides the map, and F switches the fisheye on. The window has a list of texts called `MAZE`. Change it, and walk through your own building.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `it didn't end after 8 seconds` | the ray never finds a wall | outside has to count as wall, and `next_x` has to grow after each crossing |
| walls in the wrong places, as if the map was tilted | row and column are swapped | `maze[row][column]` |
| single columns that are far too high or low | the distance is taken *after* `next_x` has grown | take the distance first, then add |
| `ZeroDivisionError` in `cast` | the farther line was taken | `if next_x < next_y` takes x |
| you see everything through a peephole | the fisheye | `straighten`, with `math.radians` |
| `Not written yet: the function new_frame` | this window uses your file from L8 | finish [L8](../L8_pixels/README.md) first |
| `can't open file '...play.py'` | the terminal is in another folder | `cd courses\trackL-gamesAndGraphics\L13_maze_rays` |

If you've been at this for more than 300 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py L13`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How can 160 numbers be enough for a picture with 16,000 pixels?

<details><summary>One good answer</summary>All walls have the same height and stand upright. So in each column there's only one unknown: how far away the wall is. One ray per column finds that on the flat map, by jumping from grid line to grid line. The distance gives the height, and above it is sky, below it is floor.</details>

## Stop point
✅ Good place to stop, or carry on with [L14: A maze in 3D, part 2](../L14_maze_textures/README.md).

## Optional challenge
Make the walls darker, the farther away they are, before L14 shows you its way. In `play.py`, look for `COLORS`: at that place you know the distance, and you have `shade` from L9. (Not graded.)

---
← [L12: A planet](../L12_planet/README.md) · Next: **[L14: A maze in 3D, part 2 →](../L14_maze_textures/README.md)**
