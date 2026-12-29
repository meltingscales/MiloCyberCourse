# L12: A planet

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L12: A planet**

**Time:** 75–120 min · **Before you start:** [L11: A cube with textures](../L11_textured_cube/README.md)

**Ready?** Can you say what x, y and z of a point mean, and where your eye is? If not, reread part 1 of [L10](../L10_wire_cube/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L11: the three weights of a pixel are 0.4, 0.8 and -0.2. What does that tell you?
   <details><summary>Answer</summary>The pixel is outside of the triangle, because one weight is below 0.</details>
2. From L9: a texture is a map of the world. What is at u = 0.5, v = 0?
   <details><summary>Answer</summary>The middle of the top edge. On most maps, that's the north pole.</details>
3. From 5m: a function sometimes has no answer, like "how far is it to the ball" when you look past it. What can it return?
   <details><summary>Answer</summary><code>None</code>. Whoever calls it has to check for that before calculating with the result.</details>

## Why it matters
You could build a ball from triangles, as in L11, but you'd need hundreds. Today you go the other way round: you send a ray from your eye through each pixel, and ask what it hits. That's called *ray tracing*. Animated films are made with it, and newer graphics cards have special parts for it. For a ball, it takes five lines.

![A planet with green continents and blue seas in front of stars. The left side is in the sun, the right side fades into the night](scene.png)

In words: it's a flat map, `world.bmp`, wrapped around a ball that doesn't exist. There's only a formula that says where it would be. The dark side comes from a second formula.

## You will be able to
- say with one number how much two directions agree
- calculate where a ray hits a ball
- put a map on a ball, and light it with a sun

## New words
- **[ray](../../course0-computerFoundations/GLOSSARY.md#ray)**: a straight line that starts at one point and flies in one direction.
- **[dot product](../../course0-computerFoundations/GLOSSARY.md#dot-product)**: one number that says how much two arrows point the same way.

## The idea

**1. One ray for each pixel.** Think of the screen as a window with a fine grid of wires. Look through one of the little squares: what's behind it? That's the color of this pixel. So the program does it 16,000 times: a ray from your eye, through the square, and on into the world. If it hits nothing, it's the sky.
A direction is an arrow, written like a point: (0, 0, 1) means "straight ahead", and (0.6, 0, 0.8) means "ahead, and a good bit to the right".

**2. Do two arrows agree? The dot product.** Multiply x by x, y by y and z by z, and add the three up. One number comes out:

```python
a = (2, 3, 1)
b = (4, -1, 5)
print(2 * 4, 3 * -1, 1 * 5, "together", 2 * 4 + 3 * -1 + 1 * 5)
```

```text
8 -3 5 together 10
```

If both arrows have length 1, this number is easy to read:

| Dot product | The two arrows |
|---|---|
| 1 | point exactly the same way |
| 0 | stand at a right angle |
| -1 | point opposite ways |

In between, it changes smoothly: at 60 degrees, it's 0.5. It's the cosine from L10, but you get it without knowing the angle.

**3. Length 1.** So arrows should have length 1. How long is an arrow? For (5, 12, 0), draw it on squared paper: 5 to the right, 12 up. Then the slanted line has length 13, because 5 * 5 + 12 * 12 is 169, and that's 13 * 13. (This is the rule of Pythagoras for a triangle with a right angle.) In space, z * z is added, too.
And that's the dot product of the arrow with itself! So the length is `math.sqrt(dot(a, a))`. (`math.sqrt` is the square root: which number, times itself, gives 169?) Divide each part by the length, and the arrow still points the same way, with length 1: (0.38, 0.92, 0), rounded.

**4. Does the ray hit the ball?** A ball is all the points that are exactly `radius` away from its center. Here's a ray from the side:

![A ray flies from your eye to the right and passes the center of a ball. A right triangle has the sides radius, beside and half](ray.svg)

In words: the ray flies on until it's nearest to the center. The way until there is called **along**. There, it passes the center at the distance **beside**. If beside is more than the radius, the ray misses. If not, it entered the ball a bit earlier, by the piece called **half**.

Both come out of the dot product. If the direction has length 1, `dot(direction, center)` *is* the way along. The triangle eye, center and nearest point has a right angle, so Pythagoras gives beside, squared: `dot(center, center) - along * along`. Leave it squared, and compare it with `radius * radius`. That saves a root.
Then the colored triangle in the picture: `half * half + beside * beside = radius * radius`. Now you know the first and the last, so you get `half`, and the hit is at `along - half`.
(There's a second hit at `along + half`, where the ray comes out again. You can't see that one, it's the back.)

**5. From the place on the ball to the place on the map.** You know where the ray hits. Now you need the arrow from the center to this place, with length 1. It's called the *normal*, and it points straight out of the ball, like a flagpole on a planet.

![A globe with lines of longitude and latitude, and a flat map with the same lines. The same point is marked on both](map.svg)

In words: on every globe, there are two kinds of lines. How far around it are you? That's u. How far down from the north pole? That's v. The equator is at v = 0.5.

Two functions turn an arrow into angles. `math.asin(y)` is the sine backwards: you know how high the tip of the hand is, and it tells you the angle. `math.atan2(x, -z)` tells you the direction on a compass, seen from above. Both answer in Python's own unit, in which a full circle is `2 * math.pi`. So divide by that, and you get a number from 0 to 1. The formulas are in the task. You only have to write them down correctly.
On the left and right edge of the map, the same line meets again. That's why a good map of a planet repeats without a seam, like the tiles in L9.

**6. Light is a dot product, too.** At noon, the sun is straight above you, and it's bright. In the evening, the same light comes in at a flat angle, and is spread over more ground. So the brightness is how much the normal and the direction to the sun agree: 1 at noon, 0 at sunset. Below 0, the place looks away from the sun. It's night there, and night can't be darker than dark. So take the bigger one of the number and 0.05, to leave a little starlight. Then `shade` from L9 does the rest.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see the dot product as light, in numbers and then as a ball made of letters.

```powershell
cd courses\trackL-gamesAndGraphics\L12_planet
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
A lamp shines from the right. How much light does a wall get that looks ...
  to the lamp      1.00
  a bit past it    0.87
  half past it     0.50
  to the side      0.00
  away from it    -1.00

                *
         %@@@%%%%###*++=
      %@@@@@@@@%%%###**+=-:
    %@@@@@@@@@@%%%###**+==-:.
   %@@@@@@@@@@%%%%##**++==-:.
  %@@@@@@@@@@%%%###***++==-:.
 #%%@@@@@@%%%%%###***++==-::.
 #%%%%%%%%%%####***+++==--:..
+*############***+++==--::..
 +**#####*****++++==---::.
 =++******+++++===---::..
  ===+++++=====---:::..
   :----------::::..
    ..:::::::....
```

Now change `-0.5 * x` into `0.5 * x`. Where does the lamp stand now? (To start over: Discard changes.)

## More examples

Skip them if you want to start.

**1. Is somebody in front of a guard?** In many games, a guard only sees what's ahead of them. The dot product decides:

```python
looks = (1, 0)
for name, way in (("Kim", (3, 1)), ("Sam", (0, 5)), ("Ada", (-2, 2))):
    number = looks[0] * way[0] + looks[1] * way[1]
    print(name, number, "seen" if number > 0 else "not seen")
```

```text
Kim 3 seen
Sam 0 not seen
Ada -2 not seen
```

Sam stands exactly to the side, and the number is 0. To know *how much* ahead somebody is, you'd make the arrows 1 long first.

**2. Hit or miss, without a root.** A ball with radius 2 has its center at (3, 0, 4). You look straight ahead, so the direction is (0, 0, 1):

```python
along = 0 * 3 + 0 * 0 + 1 * 4
beside_squared = (3 * 3 + 0 * 0 + 4 * 4) - along * along
print("along", along, "  beside, squared:", beside_squared, "  radius, squared:", 2 * 2)
print("hit" if beside_squared <= 2 * 2 else "miss")
```

```text
along 4   beside, squared: 9   radius, squared: 4
miss
```

The ray passes the center at a distance of 3 (3 * 3 is 9), and the ball only reaches 2.

**3. A number that's a hair too big.** After several calculations, a value that should be 1 can be slightly more. Some functions then refuse to work:

```python
import math

y = 1.0000000000000002
print(math.asin(min(y, 1)))
try:
    print(math.asin(y))
except ValueError:
    print("asin only takes numbers from -1 to 1")
```

```text
1.5707963267948966
asin only takes numbers from -1 to 1
```

It happens for one pixel out of thousands, exactly at the pole. `min` and `max` bring the value back. (1.57 is a quarter of a full circle: 90 degrees.)

**4. Now you.** A place on the planet has the normal (0, 1, 0), and the sun is in the direction (0.6, 0.8, 0). How bright is it there? And at (0, -1, 0)?

<details><summary>Answer</summary>

The north pole gets 0 * 0.6 + 1 * 0.8 + 0 * 0 = <b>0.8</b>. At the south pole it would be -0.8, so it's night, and <code>light</code> gives <b>0.05</b>.

</details>

## Your turn

Write the five functions in [`planet.py`](planet.py). The exact rules are under each `def`.

1. `dot(a, b)`: one line.
2. `unit(a)`: the length first, then divide each part.
3. `hit_ball(direction, center, radius)`: calculate `along` and `beside`, check for a miss, and return the distance.
4. `to_uv(normal)`: bring `y` back into -1 to 1, then the two formulas. `y = min(max(y, -1), 1)` does it.
5. `light(normal, to_sun)`: one line with `max`.

Check from the main course folder: `py check.py L12`.

**Then travel.** In this folder: `py play.py`. The arrows move the sun, Space brings you to the next planet, and + and - change how fast it turns. The title says how many pictures per second you get. The trick behind this speed: the ball itself never moves, so all the rays are calculated once, at the start. Only the map slides around it, and the light is new each time.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| only stars, no planet | `hit_ball` always returns `None` | compare `beside` with `radius * radius`, and not with `radius` |
| `ValueError: expected a nonnegative input` | the root of a negative number | check for the miss *before* `math.sqrt` |
| the continents are mirrored | the sign in `atan2` | it's `math.atan2(x, -z)`, in this order |
| north is at the bottom | the sign in v | `0.5 - math.asin(y) / math.pi` |
| the night side glows in strange colors | the brightness is below 0 | `max(..., 0.05)` |
| `Not written yet: the function shade` | this window uses your files from L8 and L9 | finish those first |
| `can't open file '...play.py'` | the terminal is in another folder | `cd courses\trackL-gamesAndGraphics\L12_planet` |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py L12`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

There's no ball anywhere in your program. Why do you see one?

<details><summary>One good answer</summary>For each pixel, a formula says if a ray through it would hit a ball, and where. From that place, I get the spot on the map and its color, and how directly the sun shines on it. Pixels that miss stay black. The round shape and the shadow come out of the calculation, although only a flat map is stored.</details>

## Stop point
✅ Good place to stop, or carry on with [L13: A maze in 3D, part 1](../L13_maze_rays/README.md).

## Optional challenge
Give the planet an ocean that shines: where the color of the map is mostly blue and `light` is above 0.95, add some white. Or paint your own planet in Paint, twice as wide as high, and load it in `play.py`. (Not graded.)

---
← [L11: A cube with textures](../L11_textured_cube/README.md) · Next: **[L13: A maze in 3D, part 1 →](../L13_maze_rays/README.md)**
