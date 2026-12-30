# L16: MiloCraft, a small world of blocks (project)

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L16: MiloCraft**

**Time:** 4–8 hours, in several sittings · **Before you start:** [L6: Bricks](../L6_bricks/README.md), [L15: What DOOM did differently](../L15_doom/README.md), and the five lessons that lead here: [L18](../L18_jump/README.md), [L19](../L19_backpack/README.md), [L20](../L20_save_file/README.md), [L21](../L21_hills/README.md) and [L22](../L22_digger/README.md)

**Ready?** Can you say how `cast` in L13 finds the wall without tiny steps? If not, reread parts 2 and 3 of [L13](../L13_maze_rays/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L15: why does a level get sorted into a tree before the game starts, and not during the game?
   <details><summary>Answer</summary>The walls never move, so the work is needed only once. During the game, the program only has to ask on which side of each wall you are.</details>
2. From L13: a ray flies over a map with squares. When can it meet a wall for the first time?
   <details><summary>Answer</summary>Only where it crosses a line of the grid. So the program jumps from line to line, and always takes the nearer one of the next two.</details>
3. From L6: a ball flies with 200 pixels per second. How far does it fly in a tenth of a second?
   <details><summary>Answer</summary>20 pixels: speed times time.</details>
4. From 5n: you ask a dictionary for a key that isn't there. How do you get a value of your choice, and no error?
   <details><summary>Answer</summary>With <code>get</code>: <code>stock.get("pens", 0)</code> gives 0 if there are no pens in it.</details>
5. From L22: a ray flies to the right, and comes into a block through an x line. Which place is directly in front of the block?
   <details><summary>Answer</summary>The one to the left of it: x - 1. The ray came from there. Everything else stays the same.</details>
6. From L20: why does a function that checks a line of a file raise an error, and not give back <code>None</code>?
   <details><summary>Answer</summary>Something is wrong, and an error can't be forgotten. It also carries a message that says what's wrong.</details>

## Why it matters
This is the project of the track. You build a world out of blocks that you can walk through, dig in, and build on. Nearly everything in it is something that you've written before, in a small form. The new part is that it all has to work together. That's how most real software is made, too: small parts with clear tasks, each tested by itself.

![A house of bricks and boards with a lamp at a small lake. Green hills and trees behind it, a round robot in front of it, and a bag with five kinds of blocks at the bottom](scene.png)

In words: the finished game. Every block in this picture is one entry in a dictionary, and every pixel is one ray. The house was built with blocks that were dug or made. At the bottom, you see your bag.

*MiloCraft is an exercise in the spirit of a famous game with blocks. It has nothing to do with Mojang or Microsoft, and it uses none of their pictures.*

## You will be able to
- plan a bigger program as parts that can be tested one by one
- use a ray, a box and a dictionary to make a world that you can change
- change data "all or nothing", so that a failure in the middle does no damage
- read a file that you don't trust

## New words
- **[voxel](../../course0-computerFoundations/GLOSSARY.md#voxel)**: one small cube of a world that's made of cubes, as a pixel is one small square of a picture.
- **[stub](../../course0-computerFoundations/GLOSSARY.md#stub)**: a dull stand-in for a part that isn't finished yet, so that everything else can already run.

## How this project works

The window, the keys, the texts and the loop are given. Your work is 28 small functions in seven files. Each file is a **milestone**:

```mermaid
flowchart TD
    A["1 the world (L21)"] --> B["2 looking (L9, L13, L22)"] --> C["3 moving (L14, L18)"] --> D["4 digging and building (L22)"]
    D --> E["5 the bag (L19)"] --> F["6 the workshop (L19)"] --> G["7 saving (L20)"]
    G -.-> H["extras (L3, L4)"]
```

In words: the milestones in their order, and the lessons where you've written the same thing in a small form. If you're stuck, open your own file from that lesson next to this one. The order is a suggestion. You can test each one alone, but you see more if you go from top to bottom.

**The game runs from the first minute.** For every function that's missing, a stand-in plays. It's dull, but it works: the world is flat, you see it as a map, and you glide over it. Each function that you finish takes the place of its stand-in, and you see the difference at once:

![Four pictures: a flat green map, a map with hills, lakes and trees, the same place in 3D in plain colors, and the same with textures and light](stages.png)

In words: at the top left, nothing is written yet. At the top right, milestone 1 is done. Below it, you stand in the same world: on the left only with `direction` and `cast`, on the right with the whole milestone 2.

Start it now, and look around on the flat map:

```powershell
cd courses\trackL-gamesAndGraphics\L16_milocraft
py play.py
```

The terminal shows a list of the milestones, and which functions are missing. If one of your functions has a mistake, the list says so, its stand-in plays, and the game goes on. "runs" in this list only means that a function gives back something sensible. Whether it's *right*, is for the grader.

| Key | |
|---|---|
| W A S D | walk |
| arrows, or drag with the mouse | look around |
| space | jump, and swim |
| F, E | dig, build |
| 1 to 8, Tab | choose a slot of the bag |
| C | the workshop |
| M | the map |
| K, L | save, load |
| P, Esc | take a picture, close |

**Is it slow?** On a new, fast PC, one picture took about 10 thousandths of a second. A PC that's three times slower still gets about 20 pictures per second. If yours doesn't, start it with `py play.py small`. If it's quick, try `py play.py big`. The title of the window shows how many pictures per second you get.

## The idea

**1. A world out of one number.** Nobody draws the hills. They come from random numbers, and random numbers come from a seed (L21). The same seed always gives the same hills. So a whole world fits into one number, and `py play.py 1234` is another world than `py play.py 1235`. The world itself is a dictionary: the key is a place (x, y, z), the value is the name of the block. **y is the height** here, as in L10 and L12. Air isn't stored, so a place that isn't in the dictionary is air.

**2. Hills are mixed corners.** It's the map from L21, and the corners are its posts. With a new random height for every column, you'd get a field of needles. So only every eighth place gets a random height. Between those corners, you mix.

![A square of 8 by 8 blocks. The corners at the top are 10 and 6 high, the ones at the bottom 8 and 4. A place in the middle and a quarter of the way down has the height 7.5, so 7](corners.svg)

In words: first mix the two corners at the top, then the two at the bottom, and then these two results. It's the weights from L11 again: the nearer a corner is, the more it counts, and all weights together make 1.

**3. A body is a box, and time comes in slices.** Your body is a box, like the paddle and the bricks in L6. A place is free if no block is in your box. Each step has three parts, x, y and z, and you try them one after the other. That's `slide` from L14, with one more direction:

![Three pictures. A step to the right into a block is left out. The step up is allowed. In the next picture, above the block, the step to the right is free](walk.svg)

In words: you walk against a block and jump. The part to the right is refused, the part up isn't. Some pictures later, your feet are above the block, and the part to the right is free, too. That's all it takes to jump onto a block.

Falling is speed times time, and gravity changes the speed itself a bit in each slice of time. If you fall fast, one slice can be longer than a block. Then you'd fly through the floor without ever touching it. So `play.py` cuts each step into pieces of at most 0.1 blocks, and there's a highest speed.

**4. The ray finds two places.** In L13, a ray crossed x lines and y lines. Now there's a third kind, so you compare three numbers and not two. Everything else is the same. The ray tells you which block it hit, how far away it is, and through which side it came in.

![A ray from the eye crosses several lines and enters a block from the left. The free place directly before it is marked](front.svg)

In words: the block that you hit is the one that you **dig**. The free place in front of that side is where you **build**. The side "x" says that only x changes, and the direction of the ray says whether it's one more or one less: if it flies to the right, it came from the left.

**5. A bag has rules.** Each slot holds one kind of block, and at most 25 of it. A new block first looks for a slot with its own kind that still has room, then for an empty one, and otherwise it stays outside. If a slot runs empty, it becomes `None`, and never "0 stones". And after the last slot comes the first one again: that's the clock with `%`.

**6. All or nothing.** You make a lamp out of a crystal and two boards. The program takes the crystal and the boards out of the bag, and then sees that there's no room for the lamp. Now the crystal is gone, and there's no lamp. So work on a **copy**: take out, put in, and only if everything worked, the copy becomes the new bag. If anything fails, throw the copy away. The old bag never changed.
The hint `add: Callable[[Bag, str], bool]` is the one from L19: a function goes in here. It gets a bag and a text, and gives back `True` or `False`.
Banks work like this, too. If a transfer fails in the middle, the money must not be gone from one account without arriving in the other one. Databases have a word for it: *transaction*.

**7. A saved file is a message from a stranger.** The file is text, so that you can read it. It holds the seed, and only the blocks that are *different* from the world at the start, because everything else can be calculated again. That's why it's so small.
But anybody can open this file in an editor. Perhaps half of it is missing, or somebody has written 99999 lamps into it. So check each line before you believe it: the number of words, each number, each name. For anything else, there's a clear message, and the game goes on as it was. It's the same rule as for a web form ([D2](../../trackD-webSecurity/D2_forms/README.md) is about that).
Be honest about what this can do. The check finds nonsense. It can't find a lie that looks fine, like a few tiles that you never made. The file is on the player's own PC, and so is the program. In an online game, the bag has to be on the server.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see hills that come out of a seed, and why a fast fall needs small steps.

```powershell
cd courses\trackL-gamesAndGraphics\L16_milocraft
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
seed 1:
  ..........##.............................
  ........##############...................
  ......####################...............
  ...##########################.....#######
  .########################################
  #########################################
seed 2:
  ############............................#
  ##############........................###
  ################....................#####
  #################.................#######
  ###################.............#########
  #########################################
seed 1:
  ..........##.............................
  ........##############...................
  ......####################...............
  ...##########################.....#######
  .########################################
  #########################################

A stone falls from 6 blocks above the ground, and you look 10 times per second:
  height 6.00   speed -2.2   step -0.22
  height 5.78   speed -4.4   step -0.44
  height 5.34   speed -6.6   step -0.66
  height 4.68   speed -8.8   step -0.88
  height 3.80   speed -11.0   step -1.10
  height 2.70   speed -13.2   step -1.32
  height 1.38   speed -15.4   step -1.54
  height -0.16: that's IN the ground. The last step was too long.
```

The first world and the third one are the same, down to the last block. Now change `LONG = 10` to 5. What happens to the hills? And what does the stone do if you look 100 times per second (0.01 in place of 0.1)? (To start over: Discard changes.)

## More examples

Skip them if you want to start.

**1. A dictionary as a world.** `get` with "air" makes every place that isn't stored into air:

```python
world = {(0, 0, 0): "stone", (0, 1, 0): "grass"}
for y in range(4):
    print(y, world.get((0, y, 0), "air"))
world.pop((0, 1, 0), None)
world.pop((9, 9, 9), None)
print(len(world), "block left")
```

```text
0 stone
1 grass
2 air
3 air
1 block left
```

`pop` with `None` takes a key out if it's there, and does nothing if it isn't.

**2. A real copy?** A bag is a list of lists. `copy()` makes a new outer list, but the slots inside stay the same ones:

```python
bag = [["rope", 3], None]
quick = bag.copy()
quick[0][1] = 99
print("bag after changing the quick copy:", bag)

bag = [["rope", 3], None]
real = [None if slot is None else list(slot) for slot in bag]
real[0][1] = 99
print("bag after changing the real copy: ", bag)
```

```text
bag after changing the quick copy: [['rope', 99], None]
bag after changing the real copy:  [['rope', 3], None]
```

It's the trap of L8 again: three rows that are really one list. That's why `copy_bag` is given.

**3. A message that helps.** Something is wrong deep inside, and one place outside knows the number of the line:

```python
def age(text: str) -> int:
    if not text.isdecimal():
        raise ValueError(f"{text} isn't an age")
    return int(text)

for number, line in enumerate(["31", "4o", "27"], start=1):
    try:
        print(number, age(line))
    except ValueError as error:
        print(f"line {number}: {error}")
```

```text
1 31
line 2: 4o isn't an age
3 27
```

`enumerate(..., start=1)` counts along, so that you don't need a counter of your own.

**4. Now you.** You stand at x = 7.0, and your body reaches 0.3 to each side. Which columns of blocks do you touch? And at x = 7.5?

<details><summary>Answer</summary>

At 7.0, it's from 6.7 to 7.3, so the columns <b>6 and 7</b>. At 7.5, it's from 7.2 to 7.8: only column <b>7</b>. That's why `is_free` needs loops, and looking at one place isn't enough.

</details>

## Your turn

Work through one milestone, then start the game and look, then ask the grader from the main course folder: `py check.py L16`. It shows one line per milestone. The exact rules are under each `def`. **After each milestone is a good place to stop for the day.**

**Milestone 1: the world** ([`m1_world.py`](m1_world.py), 45–75 min). Parts 1 and 2. In small: [L21](../L21_hills/README.md), and for the tree, example 4 in [L22](../L22_digger/README.md).
Write `corner_heights`, `height_at`, `column`, `tree` and `set_block`.
*You'll see:* the flat map gets hills, beaches, lakes and trees. Try other seeds.

**Milestone 2: looking** ([`m2_look.py`](m2_look.py), 45–90 min). Part 4. In small: `look`, `nearest` and `beam` in [L22](../L22_digger/README.md), and its example 7 for `face_uv`.
Write `direction` and `cast` first. From then on, you stand *in* the world, in plain colors. `face_uv` puts the pictures on the blocks, and `light` makes the sides darker than the top.
*You'll see:* textures, and edges that you can tell apart. Compare it with the pictures above.

**Milestone 3: moving** ([`m3_move.py`](m3_move.py), 40–75 min). Part 3. In small: [L18](../L18_jump/README.md). y grows up now, so look at the examples 5 and 6 in [L22](../L22_digger/README.md), too.
Write `is_free`, `walk`, `is_standing` and `new_speed`. They only work together, so you glide until all four are there.
*You'll see:* you have weight. Walk, jump up a hill, and swim in a lake.

**Milestone 4: digging and building** ([`m4_dig.py`](m4_dig.py), 30–60 min). Part 4 again. In small: `in_front` and `may_build` in [L22](../L22_digger/README.md).
Write `place_in_front`, `dig`, `inside_you` and `can_build`.
*You'll see:* F takes a block away, E puts a stone there. You have endless stones as long as there's no bag. Dig down and find a crystal: they're near the bottom.

**Milestone 5: the bag** ([`m5_bag.py`](m5_bag.py), 25–45 min). Part 5. In small: `find_slot`, `put_in` and `take_away` in [L19](../L19_backpack/README.md). The round trip in `next_slot` is `around` from L7.
Write `add`, `take`, `count` and `next_slot`.
*You'll see:* the slots at the bottom. From now on, you can only build with what you've found.

**Milestone 6: the workshop** ([`m6_craft.py`](m6_craft.py), 30–60 min). Part 6. In small: `trade` in [L19](../L19_backpack/README.md). Here you may have to pay with several things.
Write `missing`, `take_out` and `craft`. `craft` gets your function `add` handed over, as a button in 5v gets the function that it should call.
*You'll see:* C opens the workshop. The first thing that you make will probably be boards.

![The workshop: four recipes. Boards can be made, and for the others, a red line says what's still missing](workshop.png)

In words: the red lines are the answers of your `missing`.

**Milestone 7: saving** ([`m7_save.py`](m7_save.py), 40–75 min). Part 7. In small: [L20](../L20_save_file/README.md). New here: two kinds of lines both begin with `bag`.
Write `changes`, `to_text`, `whole_number` and `read_line`.
*You'll see:* K saves into `my_world.txt`. Open the file in VS Code and read it. Then change something in it, press L in the game, and try to break your own check. (If you change milestone 1 later, the same seed gives another world, and an old file doesn't fit any more.)

**Then build something.** A house, a tower, a tunnel to the other lake. You've earned it.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `cast: it doesn't end` in the list | `while True` never gets to a `return` | check `distance > far` in each round, and make all three `next_...` grow |
| `ZeroDivisionError` in `cast` | a step in a direction that's 0 | you took the wrong one of the three: compare all of them |
| the world is upside down, or the grass hangs at the bottom of its blocks | v in the wrong direction | `1 - y % 1` |
| you stick to every wall | the step is tested as a whole | three `if`s, each from the place where you are by then |
| you sink into the ground up to your knees | `is_free` looks at one place only | loops from the feet to the top of the head, and from side to side |
| new blocks appear behind the one that you look at | the sign in `place_in_front` | flying to the right (above 0) means that you came from the left: - 1 |
| things disappear when the workshop says "no room" | `craft` changed the old bag | work on `copy_bag(bag)`, and return that |
| `can't open file '...play.py'` | the terminal is in another folder | `cd courses\trackL-gamesAndGraphics\L16_milocraft` |

If a milestone takes you more than twice its time, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py L16`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You press F, and a stone goes from the hill into your bag. What happens in the program, from the key to the picture?

<details><summary>One good answer</summary>The two angles of your view become a direction. A ray flies from your eye in this direction, from grid line to grid line, until it finds a place that's in the dictionary. If that's near enough, <code>dig</code> says what you get. The bag looks for a slot with room. Only if there is one, the place is taken out of the dictionary. For the next picture, a ray flies for every pixel again. Those that met the stone before now fly on, and find what was behind it.</details>

## Show it
This is a piece for your [portfolio](../../../guide/PORTFOLIO.md), and for your mentor.

1. Build something, stand in front of it, and press **P**. Rename `picture.png` to `my_world.png`, so that Git takes it along and the next picture doesn't replace it.
2. Write three sentences: what the program does, which parts you wrote (seven files, 28 functions), and which one was the hardest.
3. Show your mentor one function in the game. For example: "Without this line, you'd fall through the floor." Then take the line out, and let them see it.

Say honestly what was given: the window, the texts on the screen and the loop. That makes the rest more believable, not less.

## Stop point
✅ You've written a world. Take a break before you go on.

## Optional challenge
Three functions in [`m8_extras.py`](m8_extras.py) bring the world to life. They aren't graded, but the game uses them at once:

* `flow`: water runs down, and into every tunnel that you dig next to a lake (L4's flood).
* `daylight`: it gets dark, and only lamps and crystals stay bright.
* `friend_step`: the little robot follows you (L3's directions).

More ideas of your own: paint a new block in Paint (16 x 16 pixels, in the folder `pictures`), and add it and a recipe in `block_kinds.py`. Let a lamp light up the blocks around it. Or build a bigger world, and find out which part of the program gets slow first. (Not graded.)

---
← [L22: Digger](../L22_digger/README.md) · Next: **[L17: The assessment →](../L17_assessment/README.md)**
