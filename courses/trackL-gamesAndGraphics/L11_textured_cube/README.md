# L11: A cube with textures

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L11: A cube with textures**

**Time:** 90–150 min · **Before you start:** [L10: A cube of lines](../L10_wire_cube/README.md)

**Ready?** Can you calculate where (1, 0, 4) lands on a screen that's 100 wide, with zoom 80? If not, reread part 4 of [L10](../L10_wire_cube/README.md) first. (It's 70 in x.)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L10: a point moves away from you until it's five times as far. What happens to its place on the screen?
   <details><summary>Answer</summary>It's five times as close to the middle of the screen, because you divide by the distance.</details>
2. From L9: what does <code>pick(texture, 0.5, 1.0)</code> give you, and why no error?
   <details><summary>Answer</summary>A pixel in the middle of the TOP row. The picture repeats, so v = 1.0 is the beginning of the next copy, the same as v = 0.</details>
3. From 5m: why does <code>return None</code> at the top of a function save you an <code>else</code>?
   <details><summary>Answer</summary><code>return</code> ends the function at once. The lines below only run in the other cases.</details>

## Why it matters
A graphics card does, billions of times per second, what you write today: is this pixel in that triangle, and which piece of the picture belongs there? It has thousands of small calculators for it. You have Python, and it will still turn smoothly.

![A wooden crate, seen from above and from the front](scene.png)

In words: the cube of L10, with a texture on each side. It's one picture, `crate.bmp`, on six squares.

## You will be able to
- say if a point is inside of a triangle, and how close it is to each corner
- put a picture on a triangle, also when it's turned away from you
- explain why old games had walls that seemed to swim

## New words
- **[weights (in a triangle)](../../course0-computerFoundations/GLOSSARY.md#weights-in-a-triangle)**: three numbers that make 1 together. They say how much each corner counts at a certain point.
- **[back side](../../course0-computerFoundations/GLOSSARY.md#back-side)**: a side of an object that looks away from you. Nobody has to draw it.

## The idea

**1. Everything is triangles.** A square is two triangles. So is every wall. A face in an animated film is many thousands. Why triangles? Three points always lie flat, like a stool with three legs, which never wobbles. With four, one can stick out. So if you can fill *one* triangle, you can draw anything.

**2. On which side of the line?** You walk from a to b, and a friend stands at p. Is p on your left or on your right? This one calculation tells you:

```text
(b.x - a.x) * (p.y - a.y) - (b.y - a.y) * (p.x - a.x)
```

Above 0: on the right. Below 0: on the left. Exactly 0: on the line. (That's for the screen, where y grows downwards.) You don't have to know why it works, but test it: from (0, 0) to (10, 0) you walk to the right. (5, 3) is lower on the screen, so on your right-hand side. And `10 * 3 - 0 * 5` is 30, above 0.
The *size* of the number is useful, too: it's twice the area of the triangle a, b, p. You'll meet this function again in L15.

**3. Three weights.** Inside of a big triangle, p makes three small ones:

![A triangle with the corners a, b and c. The point p divides it into three smaller triangles. Each of them is the weight of the corner opposite to it](weights.svg)

In words: the small triangle *opposite* to a corner shows how much this corner counts. Come closer to a, and the triangle b, c, p grows. At a itself, it's the whole triangle, and the weight of a is 1. Divide each small area by the whole one, and the three weights make 1 together.
There's a bonus: outside of the triangle, one of the weights is below 0. So the same calculation also tells you if p belongs to the triangle at all.

One practical thing. On the line between two triangles, a weight should be 0, but a tiny rounding error can make it -0.0000000000001. Then *both* triangles say "not mine", and you see a thin crack in the cube. (It really happened when this lesson was written.) So "below 0" means `< -TINY`, and `TINY` is 0.000001.

**4. Mix with weights.** Each corner knows its place in the texture: its u and v from L9. In between, you mix. With the weights 0.5, 0.25 and 0.25, the u is `0.5 * u of a + 0.25 * u of b + 0.25 * u of c`. It's like an average grade, where the big exam counts double. Then `pick` gets the color. That's all of texture mapping.

**5. Which sides look at you?** You never see more than three sides of a cube. The others look away, and drawing them would be wasted work, or worse: they'd be painted over the front ones. The corners of each side are listed **clockwise, seen from outside**. If you see the side from behind, the same corners run the other way round, like a clock face through the glass of a tower. And you already have a test for that: `edge(a, b, c)` is above 0 for clockwise.

**6. Why the picture swims, and how to repair it.** With `mix`, you get this on the left:

![Two cubes with tiles. On the left, the lines of the tiles have a kink and the circle is bent. On the right, everything is straight](swimming.png)

In words: on the left, the tiles are bent along the diagonal, where the two triangles meet. When the cube turns, they seem to swim. On the right, they're straight.

What went wrong? Think of a long road that begins 2 m in front of you and ends 10 m away. On your photo of it, put your finger on the middle. Is that the place at 6 m? No! The far half of the road is squeezed together at the top of the photo. The middle of the *picture* is much closer to you, at 3.33 m. (The demo calculates it.) `mix` doesn't know that, because it only sees the flat screen.

The repair is one extra step: far corners count less. Divide each weight by the depth (the z) of its corner. Now they don't make 1 any more, so divide each by their sum. With these new weights, go on as before.
The first PlayStation (1994) had no time for this division. That's why the floors in its games are so famously wobbly.

```mermaid
flowchart LR
    P["a pixel"] --> W{"weights:<br>inside?"}
    W -->|"None"| X["leave it<br>as it is"]
    W -->|"three numbers"| D["divide by the depth,<br>make them 1 again"]
    D --> U["mix u and v"] --> C["pick the color"]
```

In words: for each pixel near the triangle, ask for the weights. If it's outside, leave it alone. If not, correct the weights with the depth, mix u and v, and pick the color. `play.py` does these steps in a loop, with your functions.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** mix two values, first the simple way, then with depth.

```powershell
cd courses\trackL-gamesAndGraphics\L11_textured_cube
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
Between two towns: 4 degrees in the first one, 12 in the second.
  0% of the way: 1 * 4 + 0 * 12 = 4
  25% of the way: 0.75 * 4 + 0.25 * 12 = 6.0
  50% of the way: 0.5 * 4 + 0.5 * 12 = 8.0
  100% of the way: 0 * 4 + 1 * 12 = 12

A road starts 2 m away from you and ends 10 m away. You look at the middle of its picture on the screen.
  quick:  6.0 m away
  weights divided by the depth: 0.25 and 0.05, together 0.30
  so that they make 1 again:    0.83 and 0.17
  right:  3.33 m away

Check: something at the height of 1 m, seen through a screen that enlarges 100 times:
  2 m away: 50 pixels
  10 m away: 10 pixels
  6 m away: 17 pixels
  3.33 m away: 30 pixels
  The middle between 50 and 10 pixels is 30. That's the place at 3.33 m, not the one at 6 m.
```

Now set `near, far = 5, 6`. Is the quick way still so wrong? What does that say about things that are flat in front of you, or far away? (To start over: Discard changes.)

## More examples

Skip them if you want to start.

**1. An area with the formula of part 2.** The triangle (0, 0), (6, 0), (0, 4) is half of a rectangle of 6 x 4, so its area is 12:

```python
a, b, p = (0, 0), (6, 0), (0, 4)
twice = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
print("twice the area:", twice, "  area:", twice / 2)
print("and from b to a:", (a[0] - b[0]) * (p[1] - b[1]) - (a[1] - b[1]) * (p[0] - b[0]))
```

```text
twice the area: 24   area: 12.0
and from b to a: -24
```

Walk the other way, and right becomes left. The size stays.

**2. Mix colors.** Weights work for anything that you can multiply. A point with the weights 0.6, 0.3 and 0.1 between red, yellow and blue:

```python
corners = [(255, 0, 0), (255, 255, 0), (0, 0, 255)]
weights = [0.6, 0.3, 0.1]
mixed = []
for part in range(3):
    total = 0
    for i in range(3):
        total = total + weights[i] * corners[i][part]
    mixed.append(round(total))
print(mixed)
```

```text
[230, 76, 26]
```

A strong orange with a trace of blue. This is the classic first picture of every graphics course: a triangle with a different color in each corner.

**3. The sum must be 1.** Somebody forgot the last step, and only divided by the depth. All three corners have u = 1, so the answer has to be 1, whatever the weights are:

```python
weights, depths = [0.2, 0.5, 0.3], [2, 4, 5]
smaller = [weights[i] / depths[i] for i in range(3)]
print("forgotten:", round(sum(part * 1 for part in smaller), 3))
print("right:    ", round(sum(part / sum(smaller) * 1 for part in smaller), 3))
```

```text
forgotten: 0.285
right:     1.0
```

A test with a case where you *know* the answer finds such a mistake in a second.

**4. Now you.** p lies exactly on the corner b. What are the three weights?

<details><summary>Answer</summary>

<b>0, 1, 0.</b> The triangle opposite to b is now the whole one, and the other two have no area left.

</details>

## Your turn

Write the five functions in [`triangles.py`](triangles.py). The exact rules are under each `def`. A point is a tuple, so its x is `a[0]`, and its y is `a[1]`.

1. `edge(a, b, p)`: the formula of part 2.
2. `weights(a, b, c, p)`: three times `edge`, divided by the whole. First check for a triangle without any area.
3. `faces_you(a, b, c)`: one line.
4. `mix(shares, uvs)`: a loop from 0 to 2, and two sums.
5. `mix_deep(shares, uvs, depths)`: make the new weights, then call `mix`.

Check from the main course folder: `py check.py L11`.

**Then look at it.** In this folder: `py play.py`. Arrows, + and -, and S work as in L10, and Space changes the picture. Take the tiles, go near, and press **D** a few times: that's `mix` against `mix_deep`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| nothing but the background | every weight test says "outside" | are the three `edge` calls in the right order? `edge(b, c, p)` belongs to a |
| you look into the cube, as into an open box | `faces_you` is the wrong way round | above 0 looks at you |
| a thin dark line across a side | a rounding error on the diagonal | compare with `-TINY`, and not with 0 |
| `ZeroDivisionError` in `weights` | the triangle has no area | `if whole == 0: return None` first |
| the picture is far too small, and repeated | the weights don't make 1 | divide by their sum in `mix_deep` |
| `Not written yet: the function pick` | this window uses your files from L8, L9 and L10 | finish those first |
| `can't open file '...play.py'` | the terminal is in another folder | `cd courses\trackL-gamesAndGraphics\L11_textured_cube` |

If you've been at this for more than 300 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py L11`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How does the computer know which color a pixel on the side of the crate gets?

<details><summary>One good answer</summary>It asks how close the pixel is to each of the three corners of a triangle, as three weights. Each corner knows its place in the picture, so the weights also give the place for this pixel. Because far corners look closer together than they are, the weights are first corrected with the distance. Then it takes the color at that place of the picture.</details>

## Stop point
✅ Good place to stop, or carry on with [L12: A planet](../L12_planet/README.md).

## Optional challenge
Give each side of the cube a picture of its own, for example the numbers of a dice, drawn in Paint as in L9. In `play.py`, look for the loop `for face in FACES`. (Not graded.)

---
← [L10: A cube of lines](../L10_wire_cube/README.md) · Next: **[L12: A planet →](../L12_planet/README.md)**
