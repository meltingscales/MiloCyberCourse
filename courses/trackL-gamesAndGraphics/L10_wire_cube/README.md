# L10: A cube of lines

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L10: A cube of lines**

**Time:** 75–120 min · **Before you start:** [L9: Textures](../L9_textures/README.md)

**Ready?** Can you write a function that returns two values, and unpack them? If not, reread [5o](../../course5-pythonFromZero/5o_tuples_sets/README.md) first. You need no school maths beyond plus, minus, times and divided by: sine and cosine are explained here from zero.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L9: what do u = 0 and u = 1 mean for a picture that's 500 pixels wide?
   <details><summary>Answer</summary>The left edge and the right edge. u says how far you are, as a part of the whole width.</details>
2. From L8: a line goes 7 to the right and 20 down. How many steps does it need, and why?
   <details><summary>Answer</summary>20, the longer way. With only 7 steps, there would be holes in it.</details>
3. From 5o: a function ends with <code>return x, y</code>. What does it return, exactly?
   <details><summary>Answer</summary>One tuple with two values. You can unpack it with <code>a, b = ...</code>.</details>

## Why it matters
The screen is flat. Depth is an illusion, and you're about to find out how little it takes: a point gets a third number, and at the end you divide by it. Two formulas, and 12 lines start to look like a box that you could touch. Car navigation, architecture programs and films use the same two.

![A cube made of 12 lines, seen from slightly above. The near edges are light, the far ones dark](scene.png)

In words: a cube of lines, as `play.py` shows it. It's flat, only lines from L8. But your brain insists that it's a box.

## You will be able to
- describe a place in space with three numbers
- turn a point by any angle
- calculate where on the screen a point in space appears

## New words
- **[sine and cosine](../../course0-computerFoundations/GLOSSARY.md#sine-and-cosine)**: how far up and how far to the right the tip of a hand with length 1 is, when it's turned by an angle.
- **[perspective](../../course0-computerFoundations/GLOSSARY.md#perspective)**: what's far away looks smaller.

## The idea

**1. A place in space has three numbers.** x goes to the right and y goes **up**, as in a school book. (Only the *screen* counts downwards, and we turn that around at the very end.) The new one is z: how far away from you. Your eye is at (0, 0, 0). So `(1, 2, 5)` is one step to the right, two up and five ahead. As a tuple, it stays together.

**2. Turning: the hand of a clock.** Imagine a hand of length 1 that points to the right. Now it turns, against the clock. How far to the right is its tip, and how far up?

![A circle with a hand turned by 35 degrees. The way to the right is called cos, the way up is called sin. A table shows both for some angles](circle.svg)

In words: these two numbers have names. The way to the right is the **cosine** (`cos`), the way up is the **sine** (`sin`). At 0 degrees, the tip is all the way to the right: 1 and 0. At 90 degrees it's at the top: 0 and 1. In between, you'd have to measure. Or you ask Python, and that's all you need to know about them:

```python
import math

angle = math.radians(30)
print(round(math.cos(angle), 2), round(math.sin(angle), 2))
```

```text
0.87 0.5
```

`math.radians` is there because Python measures angles in another unit, in which a full circle is 6.28 (that's 2 times pi), and not 360. Forget it, and you get no error, only nonsense.

And how do you turn any point (a, b)? Its a turns like the hand, and its b turns like a second hand that begins at the top. Add up both, and you get:

```text
new a = a * cos - b * sin
new b = a * sin + b * cos
```

Try it with (1, 0) and 90 degrees: `1 * 0 - 0 * 1 = 0` and `1 * 1 + 0 * 0 = 1`. So (0, 1): from the right to the top. That's correct.
Careful: *both* lines need the **old** a. If you store the new a under the same name, the second line calculates with the wrong one.

**3. Turning in space is turning two of the three numbers.** On a merry-go-round, you go around the pole in the middle. Your height stays the same, only right/left and near/far change. The pole is the y axis, and so `turn_y` leaves y alone and turns x and z. For a wheel that rolls away from you, the axle is the x axis: x stays, and y and z change. One flat `turn` does it all.

**4. Far is small: divide by z.** Hold your thumb in front of a house, and it's as big as the house. What counts isn't how big something is, but how big *compared to the distance*:

![Two trees of the same height. The far one is twice as far away, and on the screen it's half as high](eye.svg)

In words: a line goes from each treetop to your eye, and on its way through the screen. For the tree that's twice as far away, that's half as high up. Three times as far: a third. So the place on the screen is x / z and y / z. That's **perspective**, all of it.
These are small numbers, and a screen has many pixels. So they get multiplied by a `zoom`, and moved to the middle of the screen:

```text
screen x = width / 2  + zoom * x / z
screen y = height / 2 - zoom * y / z
```

The minus is the turnaround from part 1: up in space is a *smaller* row on the screen.
And what if z is 0 or less? Then the point is in your eye, or behind your back. The formula would still give a number, but a wrong one (or a division by 0). So return `None`: "you can't see that one".

**5. A cube is 8 corners and 12 edges.** The corners are easy: each of the three numbers is -1 or 1, in all combinations. And the edges? Look at two corners, like (1, 1, **-1**) and (1, 1, **1**). Only one number is different, so you get from one to the other by going straight along one direction. That's an edge. If two numbers are different, it's a diagonal across a side. So a program can *find* the edges, and nobody has to type a list of 12 pairs, with a mistake in it.
To compare each corner with each other one exactly once, let the second loop begin after the first: `for j in range(i + 1, len(corners))`.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see cosine and sine as places, and perspective as numbers.

```powershell
cd courses\trackL-gamesAndGraphics\L10_wire_cube
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
A hand of length 10 turns. How far to the right is its tip, how far up?
    0 degrees: right  10.00   up   0.00
   30 degrees: right   8.66   up   5.00
   45 degrees: right   7.07   up   7.07
   90 degrees: right   0.00   up  10.00
  135 degrees: right  -7.07   up   7.07
  180 degrees: right -10.00   up   0.00

Without math.radians, Python thinks of another unit:
  math.sin(90) = 0.894   math.sin(math.radians(90)) = 1.000

Lamp posts, each 4 meters high. On the screen:
   2 m away: 200 pixels  ########################################
   4 m away: 100 pixels  ####################
   8 m away:  50 pixels  ##########
  16 m away:  25 pixels  #####
```

Now add a fifth lamp post, at 1 m. How many pixels do you expect? (To start over: Discard changes.)

## More examples

Skip them if you want to start.

**1. Half way around.** A point at (3, 1) turns by 180 degrees. There, cos is -1 and sin is 0:

```python
cos, sin = -1, 0
a, b = 3, 1
print(a * cos - b * sin, a * sin + b * cos)
```

```text
-3 -1
```

It's on the opposite side, exactly as far from the middle as before. Turning never changes how far away a point is.

**2. A tiny number that should be 0.** Try the quarter turn with real sine and cosine:

```python
import math

turned = math.cos(math.radians(90))
print(turned == 0, abs(turned) < 0.000001, round(turned, 6))
```

```text
False True 0.0
```

Python's cos of 90 degrees is about 0.00000000000000006, because a float can't hold pi exactly. So never compare such results with `==`. Ask if they're *nearly* the same. The grader does that, too.

**3. Railway tracks.** Two rails, one meter to the left and one to the right, always at the same distance. Where are they on a screen that's 100 wide?

```python
for z in (1, 2, 5, 20, 100):
    left, right = 50 + 40 * -1 / z, 50 + 40 * 1 / z
    print(f"{z:>3} m: {left:5.1f} {right:5.1f}   gap {right - left:.1f}")
```

```text
  1 m:  10.0  90.0   gap 80.0
  2 m:  30.0  70.0   gap 40.0
  5 m:  42.0  58.0   gap 16.0
 20 m:  48.0  52.0   gap 4.0
100 m:  49.6  50.4   gap 0.8
```

They come together in the middle, but they never quite meet. That's the vanishing point that painters worked out in the 15th century, with string and a frame.

**4. Now you.** A sheet of paper has the corners (0, 0, 0), (3, 0, 0), (3, 2, 0) and (0, 2, 0). With the rule from part 5: how many edges, and is (0, 0, 0) joined to (3, 2, 0)?

<details><summary>Answer</summary>

<b>Four</b> edges. (0, 0, 0) and (3, 2, 0) are different in two numbers, so that's the diagonal, and not an edge.

</details>

## Your turn

Write the five functions in [`wire.py`](wire.py). The exact rules are under each `def`.

1. `turn(a, b, angle)`: the two lines of part 2.
2. `turn_y(point, angle)`: unpack the point, call `turn` with two of the numbers, and put it together again. The order counts.
3. `turn_x(point, angle)`: the same with the other two.
4. `project(point, width, height, zoom)`: part 4, with the `None` first.
5. `edges(corners)`: two loops, and in the middle, count how many of the three numbers are different.

Check from the main course folder: `py check.py L10`.

**Then turn it.** In this folder: `py play.py`. The arrows turn the cube, + and - bring it nearer, S stops it, and Space changes the shape. Look at it for a while without touching anything. Does it suddenly seem to turn the other way round? With lines alone, your brain can't be sure which side is in front. In L11, you take away its doubts.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the cube shrinks and grows strangely while it turns | the second line of `turn` uses the new a | calculate both first, then return both |
| it spins wildly at the smallest touch | radians and degrees | `math.sin(math.radians(angle))` |
| it's upside down | the minus in the screen's y | `height / 2 - zoom * y / z` |
| `ZeroDivisionError` | z is 0 | the check for `z < 0.1` comes before the division |
| too many lines, also across the sides | an edge has *exactly* one difference | count, and compare with `== 1` |
| `TypeError: 'NoneType' object ...` | a function has no `return` | each of the five has to return something |
| `can't open file '...play.py'` | the terminal is in another folder | `cd courses\trackL-gamesAndGraphics\L10_wire_cube` |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py L10`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How does a flat screen make you see a cube?

<details><summary>One good answer</summary>Each corner has three numbers, and the third one says how far away it is. For the screen, you divide the first two by the third. So the back of the cube is drawn smaller than the front, just as your eye knows it from real boxes. When it turns as well, the brain can't help seeing depth.</details>

## Stop point
✅ Good place to stop, or carry on with [L11: A cube with textures](../L11_textured_cube/README.md).

## Optional challenge
Add a shape of your own to `play.py`: a list of points, and a list of pairs. The first letter of your name works well: draw it on squared paper, once with z = -0.3 and once with z = 0.3, and join the two. (Not graded.)

---
← [L9: Textures](../L9_textures/README.md) · Next: **[L11: A cube with textures →](../L11_textured_cube/README.md)**
