# L14: A maze in 3D, part 2

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L14: A maze in 3D, part 2**

**Time:** 90–150 min · **Before you start:** [L13: A maze in 3D, part 1](../L13_maze_rays/README.md)

**Ready?** Can you say what `cast` returns, and what "x" and "y" mean there? If not, reread part 3 of [L13](../L13_maze_rays/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L13: why does the ray jump from grid line to grid line, and not in tiny steps?
   <details><summary>Answer</summary>Between two lines nothing can change. So a few jumps find the wall exactly, where tiny steps need hundreds of looks and still aren't exact.</details>
2. From L9: what's left of 7.25 after <code>% 1</code>, and what do you need that for?
   <details><summary>Answer</summary>0.25, the part behind the point. It says where you are inside of one copy of the texture.</details>
3. From 5i: a list has 160 places. What's the index of the last one?
   <details><summary>Answer</summary>159, because the first one is 0.</details>

## Why it matters
Yesterday's maze is orange. Today it gets bricks and stones, it gets darker in the distance, and there's something to find. You'll also write the few lines that decide if walking feels good or terrible. At the end you know enough to build a small game of your own.

![A narrow way between walls of rough stone. A blue crystal floats in front of the wall at the end. Behind it, bricks. Six small squares at the bottom](scene.png)

In words: these are the same rays as in L13. New are the pictures on the walls, the shading, and a crystal that stands in front of one wall, and disappears behind another one when you walk on. The six squares count the crystals that are still out there.

## You will be able to
- put a texture on a wall that a ray has hit
- let somebody slide along a wall, and not stick to it
- decide in which columns of the screen you can see a thing

## New words
- **[sprite](../../course0-computerFoundations/GLOSSARY.md#sprite)**: a flat picture that stands in the game world, and always turns its face to you.

## The idea

**1. Which part of the picture?** The ray hits a block at (6.0, 3.4). The block is 1 long, and the picture covers it once. The wall stands along y here (side "x"), so the decimals of y say how far along the wall you are: 0.4. That's u, and it's `% 1` from L9. On a wall of the other kind, the decimals of x count.

But each block has four sides, and you can stand on any of them. Walk around a sheet of glass with writing on it: from behind, it's mirrored. The same happens here, on two of the four sides. There you take `1 - u`. You notice it with the sign that says EXIT, and with bricks you'd never see it. That's a good reason to test with a picture that has letters in it.

**2. Farther is darker.** In a cave with a lamp in your hand, the near walls are bright. `1 - ahead / 12` gives 1 right in front of you, and 0 at a distance of 12. So that you still see something, it never goes below 0.15. It's a small trick, but without it you can hardly tell a near wall from a far one.

**3. Sliding along a wall.** You walk against a wall at an angle. The simplest rule says: "There's a wall, so the step is forbidden." Then you stick to every wall like glue. Every player hates that.

![On the left, a step to the right and up is refused as a whole. On the right, it's split in two halves: right is refused, up is allowed](slide.svg)

In words: split the step into its two halves. First try only x, then only y. The half that goes *into* the wall is refused, the half *along* it is allowed. So you slide.
One detail: test the second half from where you are *after* the first. If you test both from the old place, both can be fine on their own, and together they put you into a corner of a wall.
You're also not a point. The given function `room` checks the four corners of a small square around you. That keeps your nose out of the wall.

**4. Where is the crystal, seen from you?** The map says that it's at (7.5, 3.5). But that's not what you need. You need: how far is it **ahead** of me, and how far to the **right**?

![You and a crystal from above. The way to it is measured as a long piece ahead, in the direction where you look, and a short piece to the right](place.svg)

In words: turn the map until your view points up. Then read off the two numbers. Turning a point is L10, and the two formulas are in the task. The first is the dot product from L12: how much does the way to the crystal agree with the direction where you look?
Is `ahead` below 0? Then it's behind your back. Otherwise, `right / ahead` says how far from the middle of the screen it is, and `1 / ahead` how big. That's `project` once more, and `play.py` does it.

**5. In front of the wall, or behind it?** The crystal covers a few columns of the screen. For each column, you know from its ray how far ahead the wall is. So compare, **column by column**: if the crystal is nearer than the wall, paint it. If not, leave the wall. That's how it can peek out from behind a corner.
And if a part of it lies outside of the screen, leave those columns out. There's no column -3, and in Python it would be one on the right-hand side.

Now think of an online game, with other players in place of crystals. If the server sends everybody's place to your PC, and your PC hides those behind walls, then the hiding happens in a program that you control. A changed program simply skips the comparison. That's how "wallhacks" work. The repair is to decide on the server what each player may know, and to send nothing else. "Never trust what runs on the user's computer" is the same rule as in web applications. ([D2](../../trackD-webSecurity/D2_forms/README.md) is about that.)

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see the comparison per column, and a robot that slides.

```powershell
cd courses\trackL-gamesAndGraphics\L14_maze_textures
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
a wall and a pillar:   wwwwwwwwppppwwww
cat at 9:              wwwwwwwwppppwwww
dog at 4:              wwwwwwddppppddww
fly at 1:              wwwwwwffffffffww

A robot in a corridor: x may be 0 to 10, y may be 0 to 3.
  wants (1, 1), is now at (9, 2)
  wants (3, 1), is now at (9, 3)
  wants (3, 1), is now at (9, 3)
  wants (-2, 1), is now at (7, 3)

Darker with the distance: [1.0, 0.75, 0.5, 0.3, 0.3]
```

The dog is behind the pillar, but in front of the wall. Now put a bird at distance 2, exactly as far as the pillar. Do you see it there? Which sign in the program decides that? (To start over: Discard changes.)

## More examples

Skip them if you want to start.

**1. The mirrored sign.** Four letters on a wall. From behind, you'd read them with `1 - u`:

```python
sign = "EXIT"
places = (0.1, 0.3, 0.6, 0.9)
print("".join(sign[int(u * 4)] for u in places))
print("".join(sign[int((1 - u) * 4)] for u in places))
```

```text
EXIT
TIXE
```

If the first one is what you *see* on a wall that should read right, leave u. If it's the second one, turn it around.

**2. Two halves, tested from the wrong place.** A corner of a wall is at (1, 1), and you go from (0, 0) one step to the right and one down:

```python
walls = {(1, 1)}
x, y = 0, 0
right_is_free = (x + 1, y) not in walls
down_is_free = (x, y + 1) not in walls
print("both tested from the old place:", right_is_free, down_is_free)
x = x + 1
print("down, tested from the new place:", (x, y + 1) not in walls)
```

```text
both tested from the old place: True True
down, tested from the new place: False
```

Each half alone is fine. Both together would put you into the wall.

**3. Cut off what's outside.** A thing covers the columns -2 to 3, and the screen only has 0 to 5. `max` and `min` cut a range to size:

```python
first, last, width = -2, 3, 6
print(list(range(max(first, 0), min(last, width - 1) + 1)))
first, last = 4, 9
print(list(range(max(first, 0), min(last, width - 1) + 1)))
```

```text
[0, 1, 2, 3]
[4, 5]
```

The `+ 1` is there because `range` stops one before its second number.

**4. Now you.** You stand at (2, 2) and look to the right (view 0). A crystal is at (5, 1). What are `ahead` and `right`?

<details><summary>Answer</summary>

It's <b>3 ahead</b>. y grows downwards, so row 1 is above you on the map. If you look to the right, that's on your left: <b>right is -1</b>.

</details>

## Your turn

Write the five functions in [`walls.py`](walls.py). The exact rules are under each `def`. `room` at the end is given.

1. `wall_u(x, y, side, dx, dy)`: part 1. Two kinds of walls, and each can be mirrored.
2. `brightness(ahead)`: one line with `max`.
3. `slide(maze, x, y, step_x, step_y)`: two `if`s with `room`.
4. `place(x, y, view, thing_x, thing_y)`: the way first, then the two formulas.
5. `seen_columns(first, last, ahead, walls)`: a loop over the columns that are on the screen, with one comparison.

Check from the main course folder: `py check.py L14`.

**Then play.** In this folder: `py play.py`. Find the six crystals. The arrows walk and turn, A and D step to the side, M shows the map, and R starts again. Rub along the walls on purpose, and see how you slide. If it's slow, make the picture smaller, as in [L9](../L9_textures/README.md).

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the EXIT sign reads backwards on some sides | the mirrored case | `1 - u` for "x" with dx below 0, and for "y" with dy above 0 |
| the walls look like stripes along their whole length | the wrong decimals | side "x" needs the decimals of **y** |
| you stick to the walls | the step is tested as a whole | two `if`s, first x, then y |
| you're suddenly inside of a wall, at a corner | the second half is tested from the old place | use the new x |
| the crystal shines through walls | no comparison, or the wrong way round | `if ahead < walls[column]` |
| the crystal moves the wrong way when you turn | a sign in `right` | `way_y * cos - way_x * sin` |
| `can't open file '...play.py'` | the terminal is in another folder | `cd courses\trackL-gamesAndGraphics\L14_maze_textures` |

If you've been at this for more than 300 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py L14`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How does the game know that half of a crystal is hidden behind a corner?

<details><summary>One good answer</summary>For each column of the screen, it remembers how far ahead the wall is. When it paints the crystal, it compares in each of its columns. Where the crystal is nearer, it's painted over the wall. Where the wall is nearer, the wall stays. So the crystal is cut off exactly at the corner.</details>

## Stop point
✅ Good place to stop, or carry on with [L15: What DOOM did differently](../L15_doom/README.md).

## Optional challenge
Put your own texture on a wall. Draw a BMP with 64 x 64 pixels in Paint, load it in `play.py`, and give it a letter in `MAZE`. A poster with your name is a good test for the mirrored side. (Not graded.)

---
← [L13: A maze in 3D, part 1](../L13_maze_rays/README.md) · Next: **[L15: What DOOM did differently →](../L15_doom/README.md)**
