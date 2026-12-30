# L21: Hills from one number

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L21: Hills from one number**

**Time:** 60–90 min · **Before you start:** [L15: What DOOM did differently](../L15_doom/README.md)

**Ready?** Can you say what `19 // 8` and `19 % 8` give? (2 and 3: 8 fits into 19 two times, and 3 are left over.) If not, reread the part about `//` and `%` in [5d](../../course5-pythonFromZero/5d_operators/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L15: why did DOOM sort its walls before the game starts, and not while you play?
   <details><summary>Answer</summary>The sorting is slow, but it's needed only once. While you play, the program only reads the finished tree, and that's quick.</details>
2. From L11: a point in a triangle has three weights. What do they make together, and what does a big one mean?
   <details><summary>Answer</summary>Together they're 1. A big weight means that the point is near that corner, so that corner counts more.</details>
3. From 5q: what's a seed good for?
   <details><summary>Answer</summary>It's the start value for the random numbers. The same seed gives the same numbers again, so you can repeat what happened.</details>
4. From 5n: how do you look something up in a dictionary if it may be missing?
   <details><summary>Answer</summary>With <code>get</code>: <code>prices.get("tea", 0)</code> gives 0 if there's no tea in it, and no error.</details>

## Why it matters
Some games have worlds that are bigger than the Earth. Nobody has drawn them, and they don't fit on a disk. They're calculated from **one number** while you walk. The method is one line of arithmetic: the way from one number to another. The same line makes a photo bigger, lets a figure in a film move softly, and fills the gaps between two measurements.

![Hills from the side, with grass and one white top. Below them a map from above, with lakes, beaches, meadows and mountains](finished.svg)

In words: on top, you see hills from the side, made of blocks. Below, there's a map from above, with lakes, meadows and white mountains. Both come from the seed 7. With the seed 8, everything looks different.

## You will be able to
- make a list of random numbers that you can repeat
- calculate what lies between two numbers, and between four
- store a world in a dictionary, where only the blocks need room, and not the air

## New words
- **[interpolation](../../course0-computerFoundations/GLOSSARY.md#interpolation)**: calculating what lies between two known numbers. (Here it's called *mixing*.)

You know the others: **[seed](../../course0-computerFoundations/GLOSSARY.md#seed-random-numbers)** from 5q, and **[voxel](../../course0-computerFoundations/GLOSSARY.md#voxel)** is the technical word for a block in a world of blocks.

## The idea

**1. A few random numbers, from a seed.** If every column had its own random height, you'd get a comb, and no hills. So only a few places get one. Let's call them **posts**: there's one every 8 blocks. The ground between them follows later.

The numbers come from a generator with a [seed](../../course0-computerFoundations/GLOSSARY.md#seed-random-numbers), as in 5q. New is `uniform`. It gives a number *with decimals*, between two limits:

```python
import random

dice = random.Random(3)
for throw in range(3):
    print(round(dice.uniform(50, 60), 2))
```

```text
52.38
55.44
53.7
```

Run it as often as you like: it's always these three. The generator is made **once**, before the loop. If you make a new one in the loop, it starts from the beginning each time, and you get 52.38 three times.

**2. Between two posts.** One post is 4 high, the next one 9. How high is the ground in between? The nearer post should count more. That's what the weights in the triangle of L11 did. Here there are only two of them, and together they make 1:

![A row of columns. The three yellow ones are the posts, with the heights 4, 9 and 3. The green ones between them climb up and go down again](posts.svg)

In words: the yellow columns are the posts, with random heights. Column 2 is a quarter of the way from post 0 to post 1. So post 1 has the weight 0.25, and post 0 has the rest, 0.75. That gives 5.25, and `int` makes it 5 whole blocks.

This is called [interpolation](../../course0-computerFoundations/GLOSSARY.md#interpolation). For each column, you need two things:

* **Which post is on the left?** `x // gap` says how often the gap fits into x. The other post is simply the next one in the list.
* **Which part of the way have you gone?** `x % gap` says how many blocks you're past the post. Divided by the gap, it's a number from 0 to 1.

```python
gap = 10
for x in (0, 5, 27, 30):
    print("x =", x, "  post on the left:", x // gap, "  part of the way:", x % gap / gap)
```

```text
x = 0   post on the left: 0   part of the way: 0.0
x = 5   post on the left: 0   part of the way: 0.5
x = 27   post on the left: 2   part of the way: 0.7
x = 30   post on the left: 3   part of the way: 0.0
```

**3. Between four posts.** On a map that you see from above, posts stand in both directions. Then there are four around you. You don't need a new rule. You use the same one **three times**:

![A square with a post at each corner. A blue point on the upper edge, one on the lower edge, and a red one between the two](four.svg)

In words: mix the two posts above you, for the upper blue point: 9. Mix the two below you, with the same part, for the lower blue point: 6. Now you have two numbers, one above the other. Mix them with the part of the way *down*, and you get the red point: 8.

The posts are a list of lists, as in L4: `table[row][column]`. The row comes first, and it belongs to y.

**4. A world as a dictionary.** Up to now, a level was a list of texts, and each cell had its place in it, also an empty one. A world of blocks is mostly air. So only store what's there. The key is the **place**, a pair of numbers, and the value is the name:

```python
world = {(0, 0): "sand", (0, 1): "wood", (1, 0): "sand"}
print(world.get((0, 1), "air"))
print(world.get((5, 9), "air"))
print((1, 0) in world, (1, 1) in world)
```

```text
wood
air
True False
```

What isn't in it is air. That's a rule that *you* make, with the second value of `get`. The rule only works if air is really never stored. So if a block becomes air, you take its key out. That's what `pop` does:

```python
world = {(0, 0): "sand", (0, 1): "wood"}
print(world.pop((0, 1), None))
print(world.pop((0, 1), None))
print(world)
```

```text
wood
None
{(0, 0): 'sand'}
```

`pop` takes the key out, and gives you what stood there. The second value says what you get if there's no such key. Without it, the second `pop` would stop the program with a `KeyError`.

**y counts from the bottom here**: (3, 5) is the block in column 3 that has 5 blocks below it. That's handy for heights. The file `play.py` turns it around for the screen, and [L22](../L22_digger/README.md) explains how.

**This comes back in [L16](../L16_milocraft/README.md)**: a world as a dictionary, with three numbers in the key and not two. And the landscape there comes from a seed, with a mix of four posts.

## Demo
**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see numbers in between, a seed that repeats itself, and places as keys.

```powershell
cd courses\trackL-gamesAndGraphics\L21_hills
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
The temperature was measured every 6 hours. And in between?
   6 o'clock: 1.00 x 10 + 0.00 x 16 = 10.0
   8 o'clock: 0.67 x 10 + 0.33 x 16 = 12.0
   9 o'clock: 0.50 x 10 + 0.50 x 16 = 13.0
  11 o'clock: 0.17 x 10 + 0.83 x 16 = 15.0
  12 o'clock: 1.00 x 16 + 0.00 x 8 = 16.0
The same seed, the same numbers:
  seed 5: [12.5, 14.8, 15.9, 18.8]
  seed 6: [15.9, 16.4, 9.7, 5.2]
  seed 5: [12.5, 14.8, 15.9, 18.8]
A cinema. Only the taken seats are stored: (row, seat)
  row 1: ['free', 'Kim', 'Lee']
  row 2: ['free', 'Noor', 'free']
  Kim goes home: Kim
  and again:     nobody
  stored now:    {(1, 3): 'Lee', (2, 2): 'Noor'}
```

* At 6 o'clock, one weight is 1, and the other one is 0. So the measured number comes out as it was.
* At 12 o'clock, the first number is 16, and not 10. The program went on to the next pair.
* The first and the last seed are both 5, and so are their numbers. Change one to `7` and run it again. (To start over: Discard changes.)

## More examples

The same ideas in other places. Skip them if you want to start.

**1. From one color to another.** 200 is a light gray, and 40 a dark one. Five steps make a soft shadow:

```python
light, dark = 200, 40
for step in range(5):
    part = step / 4
    print(step, part, light * (1 - part) + dark * part)
```

```text
0 0.0 200.0
1 0.25 160.0
2 0.5 120.0
3 0.75 80.0
4 1.0 40.0
```

There are five steps, but the part is `step / 4`: from the first to the last, there are only four gaps. That's like the posts of a fence.

**2. One generator, or a new one each time.** The difference is where the line stands:

```python
import random

rng = random.Random(8)
print("made once:     ", [rng.randint(1, 6) for _ in range(5)])
print("new each time: ", [random.Random(8).randint(1, 6) for _ in range(5)])
```

```text
made once:      [2, 3, 4, 2, 2]
new each time:  [2, 2, 2, 2, 2]
```

**3. Lists with a star.** `*` repeats a list, and `+` puts two lists together:

```python
tower = ["stone"] * 3 + ["wood", "roof"]
print(tower)
print(len(tower), tower[0], tower[-1])
```

```text
['stone', 'stone', 'stone', 'wood', 'roof']
5 stone roof
```

**4. A whole table from one generator.** A loop in a loop makes the rows. The generator is made once, before both of them:

```python
import random

rng = random.Random(2)
table = []
for row in range(2):
    numbers = []
    for column in range(4):
        numbers.append(rng.randint(10, 99))
    table.append(numbers)
print(table)
print("row 1, column 2:", table[1][2])
```

```text
[[17, 21, 20, 56], [31, 95, 49, 42]]
row 1, column 2: 49
```

`numbers = []` stands *in* the outer loop, because each row needs a list of its own. In this lesson, `table_of` does this work for you. In L16, you do it.

**5. Now you.** The posts are 20 and 40 high, and 5 blocks apart. The first one stands at column 0. How high is the ground at column 2? Which weights do the posts have?

<details><summary>Answer</summary>

Two of five blocks are a part of 2 / 5 = 0.4. So the right post has 0.4, and the left one 0.6. 0.6 x 20 + 0.4 x 40 = 12 + 16 = <b>28</b>.

</details>

## Your turn
Open [`hills.py`](hills.py), and write the six functions. The exact rules are under each `def`. Then:

```powershell
py play.py
```

| Key | |
|---|---|
| right, left | the next seed, the one before |
| R | any seed |
| up, down | posts farther apart, closer together |
| click into the hills | take a block away |
| right click into the hills | put a brick |

| You've written | What you see then |
|---|---|
| nothing | an empty sky. The line at the bottom says which function is missing |
| `posts`, `mix`, `hill` and `layers` | the hills. Press **up** and **down**: with posts at every block, it's a comb |
| `map_height` | the map below them |
| `put` | you can take blocks away, and put bricks |

After each function, you can also ask the grader. Go back with `cd ..\..\..`, and check: `py check.py L21`.

Do you like a world? Write down its seed. With `py play.py 1234`, you start with the seed 1234.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the ground is completely flat | all posts are equal: a new generator in each round | make the generator before the loop |
| other hills after each start | the generator has no seed | `random.Random(seed)` |
| the hills jump at each post | the weights are swapped, or the part isn't divided by the gap | at part 0, it's all the left post |
| `IndexError: list index out of range` | you've used x as the number of a post | `x // gap` is the number of the post |
| the map has stripes | the mix of top and bottom is missing | three mixes, and the last one uses the part of y |
| `KeyError: (9, 4)` | there's no block at that place, so there's no such key | `get` with `"air"`, and `pop` with `None` |
| a removed block says "was air" at the first click | you asked after you had changed the world | ask first, and keep the answer in a variable |
| `can't open file '...play.py'` | the terminal is in another folder | `cd courses\trackL-gamesAndGraphics\L21_hills` |

If you've been at this for more than 180 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Work out the first two in your head, before you run anything. Save, then check from the main course folder: `py check.py L21`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How can a whole landscape come out of one number, and why does it have hills and no spikes?

<details><summary>One good answer</summary>The number is the seed of a random generator. The same seed gives the same heights each time. But only a few places get a random height, the posts. Everything between them is mixed from the nearest posts, and the nearer one counts more. So the ground goes slowly from one height to the next.</details>

## Stop point
✅ Good place to stop, or carry on with [L22: the digger](../L22_digger/README.md).

## Optional challenge
Real mountains have big shapes *and* small bumps. Make two lists of posts with two seeds: one with a gap of 14, and one with a gap of 4 whose heights are only between 0 and 2. Add the two heights in each column. That's how most games do it. (Do it in a copy of the file. Not graded.)

---
← [L15: What DOOM did differently](../L15_doom/README.md) · Next: **[L22: Digger →](../L22_digger/README.md)**
