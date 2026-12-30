# L22: Digger: which block do you mean?

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L22: Digger: which block do you mean?**

**Time:** 75–120 min · **Before you start:** [L18: Jump](../L18_jump/README.md) and [L21: Hills from one number](../L21_hills/README.md)

**Ready?** Can you say what `math.cos` and `math.sin` give you for an angle? (How much of an arrow of length 1 goes to the side, and how much goes up.) If not, reread the part about the clock hand in [L10](../L10_wire_cube/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L21: a world is a dictionary, and there's no key (4, 9) in it. What's at that place?
   <details><summary>Answer</summary>Air. Only blocks are stored, and <code>world.get((4, 9), "air")</code> says "air" for everything that's missing.</details>
2. From L18: your body begins at x = 6.8 and is 0.7 wide. Which columns does it touch?
   <details><summary>Answer</summary>6 and 7, because it ends at 7.5. <code>math.floor</code> of both ends gives the first and the last one.</details>
3. From L13: why does the ray jump from line to line, and not in tiny steps?
   <details><summary>Answer</summary>A wall can only begin at a line of the grid. So it's enough to look there. That's faster, and it never jumps over a corner.</details>
4. From L6: how do you test if two boxes overlap?
   <details><summary>Answer</summary>In each direction, both have to begin before the other one ends. They overlap only if that's true for left and right <b>and</b> for up and down.</details>

## Why it matters
You point at something, and the program has to find out what you mean. It happens with each click in a 3D program, when a robot reaches for a box, and in every game where you dig and build. You take the ray that painted the maze in L13, and ask it another question: not "how far is the wall?", but "**which** block is it, and from which side do I look at it?" After that, you're ready for L16.

![A hill from the side with gems in it. A small yellow player stands in a cave and aims at a red brick on the right](finished.svg)

In words: the yellow player has dug a shaft and a small cave. The thin line is the way the arm points. The block with the white frame is the one you'd dig. The green frame is the place where a new block would go.

## You will be able to
- work with a height that grows upwards, and draw it on a screen that counts downwards
- find the block that somebody points at, and the free place in front of it
- decide if a block may be put somewhere
- say what changes with a third direction

## New words
- **[reach](../../course0-computerFoundations/GLOSSARY.md#reach-games)**: how far a ray may fly before the program gives up.

You know the others: **[ray](../../course0-computerFoundations/GLOSSARY.md#ray)** from L12, **[ray casting](../../course0-computerFoundations/GLOSSARY.md#ray-casting)** from L13, and **[sine and cosine](../../course0-computerFoundations/GLOSSARY.md#sine-and-cosine)** from L6.

## The idea

**1. Now y grows up.** On a screen, row 0 is at the top, and y grows down. All your games worked like this, and the mazes, too. For a world with hills, that's awkward: "5 blocks high" should be y = 5. So here, **y is the height**, as it was for the cube in L10. In L16, it's the same:

![The same blocks twice. On the left, y counts from 0 at the bottom to 4 at the top. On the right, the rows count from 0 at the top to 4 at the bottom](up.svg)

In words: the blocks are the same. On the left, the numbers are those of the world. On the right, they're those of the screen. The red block has one block below it, so its height is 1. Counted from the top, there are three rows above it, so it's in row 3.

The two views meet in only one place of the program, where it paints. The highest row of 5 is number 4, so you take the height away from that:

```python
ROWS = 5
for y in (0, 1, 4):
    print("height", y, "-> row", ROWS - 1 - y)
```

```text
height 0 -> row 4
height 1 -> row 3
height 4 -> row 0
```

`play.py` does this for you, in `place_on_screen`. In your functions, you never think about the screen. What else turns around? A jump is now *above* 0, and falling is *below* 0. "Under your feet" is y - 1.

**2. An arrow from an angle.** It's the clock hand from L10. At 0 degrees it points to the right, and the more degrees, the farther it turns to the left, over the top. The cosine is the way to the right, the sine the way up. Because y grows up now, you don't need a minus.

```python
import math

for angle in (0, 60, 180, 270):
    turned = math.radians(angle)
    print(angle, "->", round(math.cos(turned), 2), "to the right,", round(math.sin(turned), 2), "up")
```

```text
0 -> 1.0 to the right, 0.0 up
60 -> 0.5 to the right, 0.87 up
180 -> -1.0 to the right, 0.0 up
270 -> -0.0 to the right, -1.0 up
```

The arrow is always 1 long. That's why the ray can count its way in blocks.

**3. The ray, with two changes.** You wrote it in L13: find the next line in x and the next line in y, go to the nearer one, and look into the cell behind it. That stays. But:

* **The world is a dictionary now.** "Is there a wall?" becomes "is this place in the world?".
* **There's no wall around everything.** In the maze, the ray always hit something. Here you can look into the sky, and then it would fly forever. So it gets a [reach](../../course0-computerFoundations/GLOSSARY.md#reach-games), `far`. If it's farther than that, the answer is `None`: nothing there. Your arm isn't endless anyway.

A function that gives back "a hit or nothing" has the type `Hit | None`. Whoever calls it has to ask first: `if hit is None`.

**4. The block, and the place in front of it.** To dig, you need the block that the ray met. To build, you need the **last free place before it**. That's what the `side` is for:

![A ray flies from the eye to the right and slightly down. It crosses blue and red points on the lines, and meets a red block from the left. The place to the left of it is green](front.svg)

In words: the ray has met the block (6, 2). The last line was an x line, so it came in through the left or the right side. It flew to the right, so it was the left one. The place before it is one to the left: (5, 2). y stays as it is.

So only **one** of the two numbers changes, the one of the `side`, and it goes one step *against* the direction of the flight.

May you build there? Not outside of the world, and not where something is. And there's a third rule that people forget: not where **you** are. Otherwise you'd be stuck in your own wall. Your body is a box, and a block is a box, too, from x to x + 1. So this is `overlap` from L6 again. If the two only touch, it's allowed. That's how you build a tower: jump, and put a block under your feet.

**5. Getting ready for three directions: the nearest of three.** In L16, the world has a depth, too: x to the east, **y up**, and z to the north. A place has three numbers, and a ray crosses three kinds of lines. In the loop, only one thing changes. The question was: is the next x line nearer, or the next y line? Now it's: which of the *three* is the nearest?

With two numbers, one comparison was enough. With three, it isn't:

```python
anna, ben, cleo = 14, 17, 11        # seconds for a race. Who's first?
print("anna before ben: ", anna < ben)
print("anna before cleo:", anna < cleo)
print("anna before both:", anna < ben and anna < cleo)
```

```text
anna before ben:  True
anna before cleo: False
anna before both: False
```

Anna was faster than Ben, but she didn't win. To be the first, you have to be before **both**. If you know that it isn't Anna, then only Ben and Cleo are left, and *one* comparison is enough for them.

**6. Getting ready for three directions: an arrow from two angles.** A searchlight can turn to the sides, and it can be lifted. So you need two angles, and you use them **one after the other**:

![On the left, the beam from the side: 10 long, lifted by 50 degrees, 7.7 goes up, and 6.4 is left for the ground. On the right, the same 6.4 from above, turned by 30 degrees: 5.6 to the east and 3.2 to the north](mast.svg)

In words: first look from the side. A beam of 10 meters, lifted by 50 degrees, goes up by 10 x sin(50) = 7.7. For the ground, 10 x cos(50) = 6.4 is left. That's its shadow, if the sun stands right above it. Now look from above. You only see the shadow, and it's 6.4 long. It's turned by 30 degrees, so 6.4 x cos(30) = 5.6 goes to the east and 6.4 x sin(30) = 3.2 to the north.

The usual mistake is to take 10 for the second step, and not 6.4. Then the beam would be longer than 10. Think of the ends: a beam that points straight up has nothing left for the ground, no matter how you turn it.

**This comes back in [L16](../L16_milocraft/README.md)**: your eye looks along an arrow from two angles, a ray finds the block that you mean, and you dig it, or build in front of it. There you use one more number in each step.

## Demo
**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see a shelf where y grows up, a ray that names its lines, and an arrow in space.

```powershell
cd courses\trackL-gamesAndGraphics\L22_digger
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
The shelf. y grows up, so the highest row is printed first:
  y = 3   .....#.
  y = 2   .......
  y = 1   ....#..
  y = 0   .#..#..
An arm of length 1, and y grows up:
    0 degrees:  dx =  1.00   dy =  0.00
   30 degrees:  dx =  0.87   dy =  0.50
   90 degrees:  dx =  0.00   dy =  1.00
  150 degrees:  dx = -0.87   dy =  0.50
  -90 degrees:  dx =  0.00   dy = -1.00
From (2.5, 2.5) with dx = 0.8 and dy = -0.6. The lines on the way:
  after 0.62: line x = 3, into cell (3, 2): nothing
  after 0.83: line y = 2, into cell (3, 1): nothing
  after 1.88: line x = 4, into cell (4, 1): box
A crane with an arm of 20 meters, lifted by 60 degrees. The arm turns, seen from above:
  its end is 17.3 up, and 10.0 is left for the ground
  turned by  0:  east 10.0   north  0.0   and still 17.3 up
  turned by 30:  east  8.7   north  5.0   and still 17.3 up
  turned by 90:  east  0.0   north 10.0   and still 17.3 up
```

* The shelf is printed from y = 3 down to y = 0. That's the turning around of part 1, in one `range`.
* The robot arm met the box after 1.88. The last line was x = 4, and it flew to the right. So the place in front of the box is (3, 1), and that's the cell it was in before.
* The crane turns, but the end of its arm stays at the same height.

## More examples

The same ideas in other places. Skip them if you want to start.

**1. A house with numbers from the bottom.** The elevator shows floor 0 at the bottom, but the list of names at the door begins at the top:

```python
floors = ["Milo", "Kim", "Lee", "shop"]     # as on the sign: from the top down
for floor in (0, 1, 3):
    print("floor", floor, "->", floors[len(floors) - 1 - floor])
```

```text
floor 0 -> shop
floor 1 -> Lee
floor 3 -> Milo
```

**2. Something, or None.** Which bus comes within the next 10 minutes?

```python
def next_bus(minutes: list[int], longest: int) -> int | None:
    for wait in minutes:
        if wait <= longest:
            return wait
    return None

for plan in ([25, 40], [4, 19]):
    bus = next_bus(plan, 10)
    if bus is None:
        print("nothing is near enough, so walk")
    else:
        print("wait", bus, "minutes")
```

```text
nothing is near enough, so walk
wait 4 minutes
```

If you calculate with the answer before you've asked for `None`, you get a `TypeError`.

**3. Touching isn't overlapping.** Two meetings in the same room:

```python
def clash(start_a: float, end_a: float, start_b: float, end_b: float) -> bool:
    return start_a < end_b and start_b < end_a

print(clash(9, 10, 9.5, 11))
print(clash(9, 10, 10, 11))
```

```text
True
False
```

One ends at 10, and the next one begins at 10. That's fine. With `<=`, it would be a clash.

**The next four are small steps towards L16.** Read them now or when you're there.

**4. A shape in three directions.** With three numbers in the key, you need three loops. This is a wooden box, 3 wide, 2 high and 2 deep, with a chest in it:

```python
box = {}
for x in (4, 5, 6):
    for y in (0, 1):
        for z in (8, 9):
            box[(x, y, z)] = "wood"
print(len(box), "blocks,", box[(5, 1, 9)])
box[(5, 1, 9)] = "chest"
print(len(box), "blocks,", box[(5, 1, 9)])
```

```text
12 blocks, wood
12 blocks, chest
```

There are still 12 blocks: a place has only one entry, and **what's written last wins**. If the chest came first, the loops would write wood over it.

**5. Measured from the middle.** In L18, x was the left edge of the body. Often it's the middle, and then the body reaches equally far to both sides. This robot is 1.5 high, and reaches 0.25 to each side:

```python
import math

SOFT = ("air", "smoke")             # it can be inside of these
world = {(6, 3, 3): "smoke", (5, 2, 3): "crate"}
x, y, z = 5.9, 2.0, 3.5
for column in range(math.floor(x - 0.25), math.floor(x + 0.25) + 1):
    for depth in range(math.floor(z - 0.25), math.floor(z + 0.25) + 1):
        for height in range(math.floor(y), math.floor(y + 1.5) + 1):
            block = world.get((column, height, depth), "air")
            print((column, height, depth), block, block in SOFT)
```

```text
(5, 2, 3) crate False
(5, 3, 3) air True
(6, 2, 3) air True
(6, 3, 3) smoke True
```

It touches two columns, one row in the depth, and two heights: 2 x 1 x 2 = 4 places. One of them isn't soft, so there's no room.

**6. Falling, when y grows up.** The signs turn around. Gravity is taken *away*, and the limit is a number below 0. "Not less than -9" is `max`:

```python
speed = 3
for look in range(4):
    speed = max(speed - 10 * 0.5, -9)
    print(speed, end="  ")
print()
```

```text
-2.0  -7.0  -9  -9  
```

**7. A picture on a wall.** In a picture, v counts from the top (L9). In the world, y counts from the bottom. So take 1 minus the decimals:

```python
for y in (6.1, 6.5, 6.9):
    print("height", y, "->", round(y % 1, 2), "above the lower edge, so v =", round(1 - y % 1, 2))
```

```text
height 6.1 -> 0.1 above the lower edge, so v = 0.9
height 6.5 -> 0.5 above the lower edge, so v = 0.5
height 6.9 -> 0.9 above the lower edge, so v = 0.1
```

**8. Now you.** A drone flies 200 meters, and climbs with a lift of 30 degrees to the north (turn = 90). sin(30) is 0.5 and cos(30) is 0.87. How high is it, how far north, and how far east?

<details><summary>Answer</summary>

200 x 0.5 = <b>100</b> meters high. 200 x 0.87 = 174 are left for the ground. It's turned exactly to the north, so all <b>174</b> go to the north, and <b>0</b> to the east.

</details>

## Your turn
Open [`digger.py`](digger.py), and write the six functions. The exact rules are under each `def`. Then:

```powershell
py play.py
```

| Key | |
|---|---|
| A, D | run |
| W or space | jump |
| left, right | turn your arm |
| F, E | dig, build |
| click, right click | aim there and dig, aim there and build |
| N | a new world |

| You've written | What the game does then |
|---|---|
| nothing | you can run and jump. The line at the bottom says which function is missing |
| `aim` and `look` | you see your ray, and the block that it meets gets a frame. You can dig |
| `in_front` | there's a second frame, where a new block would go |
| `may_build` | you can build. Now get all five gems, also the one in the sky |
| `nearest` and `beam` | nothing new in this game. You'll need them in L16, and the grader looks at them |

For `look`, open your `rays.py` from L13 next to it. Start with a copy of your loop, and change it where part 3 says so. Go back with `cd ..\..\..`, and check: `py check.py L22`.

You have 5 bricks at the start, and get another one for each block that you dig.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the ray goes up when you aim down | a minus from the screen is left over | y grows up here, so `dy` is just the sine |
| the ray points in wild directions | the angle is in degrees | `math.radians` first |
| the grader says that a line runs too long | the ray never stops in the sky | compare the distance with `far` in each round |
| `ZeroDivisionError` | a step in a direction that's 0 | the nearer line is never `math.inf`, so check which one you take |
| the new block is behind the old one | the wrong sign in `in_front` | you came from where you flew away: dx above 0 means `x - 1` |
| you can't put a block under your feet | touching counts as overlapping | `<`, and not `<=` |
| the beam is too long | both angles are used with the whole length | the second step only shares out what's left for the ground |
| `can't open file '...play.py'` | the terminal is in another folder | `cd courses\trackL-gamesAndGraphics\L22_digger` |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Work out the first one in your head, before you run anything. Save, then check from the main course folder: `py check.py L22`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You click on a block to put another one next to it. How does the program know where the new one goes?

<details><summary>One good answer</summary>It sends a ray from my eye in the direction of the click. The ray goes from line to line, until it's in a place that's in the world, or until it's too far. It remembers which kind of line it crossed last. The new block goes to the last free place before that: one step back in this one direction, against the flight. But only if it's inside the world, if there's air, and if I'm not standing there myself.</details>

## Stop point
✅ Good place to stop. Next is the project: [L16, MiloCraft](../L16_milocraft/README.md). You've now written most of its ideas once, in small.

## Optional challenge
Make the arm longer or shorter: `FAR` in [`play.py`](play.py). Or give the ray a third direction already: write `look3` in a file of your own, with `nearest` in the loop, and a world whose keys have three numbers. Test it with one single block. (Not graded, and L16 will ask you for it anyway.)

---
← [L21: Hills from one number](../L21_hills/README.md) · Next: **[L16: MiloCraft →](../L16_milocraft/README.md)**
