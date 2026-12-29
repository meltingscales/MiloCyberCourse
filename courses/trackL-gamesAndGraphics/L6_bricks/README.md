# L6: Bricks: speed, bouncing, and angles

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L6: Bricks: speed, bouncing, and angles**

**Time:** 75–120 min · **Before you start:** [L5: falling blocks](../L5_falling_blocks/README.md)

**Ready?** Can you say what `min(4, 9)`, `max(4, 9)` and `abs(-4)` are? (4, 9, and 4: `abs` takes the minus away.) And that y grows downwards on a screen? Then you're ready.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L5: what's the trap in <code>[row] * 3</code>?
   <details><summary>Answer</summary>It's the same row three times. If you change a cell in one, it changes in all of them.</details>
2. From L3: which directions are <code>(0, -1)</code> and <code>(1, 0)</code>?
   <details><summary>Answer</summary>Up, because y counts from the top, and right.</details>
3. From 5v: what does <code>mainloop</code> do, and who calls the function behind a button?
   <details><summary>Answer</summary>It waits for something to happen, and calls the right function then. So the window calls it, not your code.</details>

## Why it matters
So far, everything jumped from cell to cell. Now something *flies*. For that, every action game uses the same three ideas: speed times time, "do these two boxes overlap?", and an angle. The same mathematics steers robots, shows maps, and calculates where a satellite will be.

![Rows of colored bricks with some gaps, the ball under them, and the paddle at the bottom](finished.svg)

In words: the ball flies, bounces off the walls, and takes bricks away. You keep it in the game with the paddle. Where it hits the paddle decides where it goes. (The first famous game like this was *Breakout*, in 1976.)

## You will be able to
- move something evenly, on fast and on slow computers
- find out if two boxes overlap, and from which side
- turn an angle into a direction, with sine and cosine

## New words
- **[frame](../../course0-computerFoundations/GLOSSARY.md#frame-games)**: one picture of a game. About 60 of them in a second look like movement.
- **[velocity](../../course0-computerFoundations/GLOSSARY.md#velocity)**: how fast something moves, and where to. Here it's two numbers: `vx` and `vy`, in pixels per second.

## The idea

**1. Speed times time.** A game draws one [frame](../../course0-computerFoundations/GLOSSARY.md#frame-games) after the other, and moves everything a little in between. How far? "Two pixels per picture" is a bad answer: a fast computer shows more pictures, so the ball would be faster there. Old games really had that problem.

The good answer is the one from the road: distance = speed x time. If you drive 60 km per hour for half an hour, you get 30 km. If the ball flies 200 pixels per second, and the last picture was 0.02 seconds ago, it's now 200 x 0.02 = 4 pixels further. A slower computer has fewer pictures, but takes bigger steps. After one second, both are in the same place.

There are two numbers, one for each direction: `vx` is the speed to the right, and `vy` the speed down. If `vx` is negative, it goes to the left. If `vy` is negative, it goes up. The two together are the [velocity](../../course0-computerFoundations/GLOSSARY.md#velocity).

**2. Bouncing.** At the left wall, a ball that flew to the left now has to fly to the right. So `vx` changes its sign: `vx = -vx`. That works, most of the time. But the ball is often already a bit *outside* when you notice it:

![Left, with vx = -vx: the ball is still outside at the next picture, so it turns to the left again. Right, with abs: it goes on to the right](sticks.svg)

In words: in the first picture, the ball turns to the right, and moves a bit. In the second one it's still a little outside. So it turns around *again*, to the left. It shakes in the wall, and doesn't come out. The repair: don't say "the other way", say "**to the right**". `abs(vx)` is never negative, so it always flies to the right, no matter how often you ask. For the right wall, you want the opposite: `-abs(vx)`.

**3. Do two boxes overlap?** Everything here is a box: `(left, top, width, height)`. Its right side is `left + width`, and its bottom is `top + height`. It's hard to say when two boxes overlap. It's easy to say when they *don't*: if one is completely to the left of the other, or completely above it. So they overlap if none of these four is true:

* a's right side isn't further than b's left side
* b's right side isn't further than a's left side
* a's bottom isn't further than b's top
* b's bottom isn't further than a's top

![Three pairs of boxes. Side by side: False. Touching: False. With a shared piece: True](overlap.svg)

In words: if they only touch, that's not an overlap. Only the third pair shares a piece (dark green).

**4. From which side?** The ball has hit a brick. Does it turn left and right, or up and down? Look at the shared piece. If the ball came from above or below, the piece is flat and wide. If it came from the side, it's narrow and high. So calculate the width and the height of the piece:

* it goes from the bigger one of the two left sides to the smaller one of the two right sides: `min(right sides) - max(left sides)`
* it's the same for top and bottom.

**5. From an angle to a direction.** On the paddle, you want to aim: in the middle, the ball flies straight up, and at the edges up to 60 degrees to the side. But the ball needs `vx` and `vy`, and not an angle. That's what [sine and cosine](../../course0-computerFoundations/GLOSSARY.md#sine-and-cosine) are for. Think of an arrow with the length 1:

![Left: an arrow with the length 1, 40 degrees away from straight up. It goes 0.64 to the right (sin) and 0.77 up (cos). Right: the paddle with five arrows, from 60 degrees left to 60 degrees right](angles.svg)

In words: the arrow is turned by 40 degrees, away from straight up. How far does its tip go to the right? That's the **sine**: 0.64. How far up? That's the **cosine**: 0.77. You don't have to know how Python calculates them. You only have to know what you get: **how much of the arrow goes to the side, and how much goes up.**

* 0 degrees: nothing to the side (sine 0), everything up (cosine 1).
* 90 degrees: everything to the side (sine 1), nothing up (cosine 0).
* A negative angle goes to the left: the sine is negative then.

If the ball should fly with 300 pixels per second, the arrow is 300 long, so you multiply both by 300. And "up" is negative on a screen, so `vy` gets a minus.

One more thing: `math.sin` doesn't want degrees. It wants *radians*, another unit for angles, like miles and kilometers. `math.radians(40)` converts. If you forget it, you get no error, but directions that look like chance.

## Demo
**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see "speed x time", `abs`, and sine and cosine as numbers.

```powershell
cd courses\trackL-gamesAndGraphics\L6_bricks
py demo.py
```

[`demo.py`](demo.py) moves a lift. Read it, then run it. **You should see:**

```text
Both computers run for one second.
  fast: 100 pictures.   2 per picture: 200   speed x time: 40
  slow: 20 pictures.   2 per picture: 40   speed x time: 40
The lift at the top (y = 0) and the bottom (y = 30):
  y = 30, vy = 40
  y = 40, vy = -40
  y = 30, vy = -40
  y = 20, vy = -40
  y = 10, vy = -40
  y = 0, vy = -40
An arrow with the length 1, turned away from straight up:
   0 degrees:  to the right 0.00   up 1.00
  20 degrees:  to the right 0.34   up 0.94
  45 degrees:  to the right 0.71   up 0.71
  70 degrees:  to the right 0.94   up 0.34
  90 degrees:  to the right 1.00   up 0.00
```

* With "2 per picture", the fast computer is five times as fast. With speed x time, both arrive at 40.
* At 45 degrees, both are 0.71, and not 0.5. The arrow is a diagonal, and that's longer than one of its sides.
* 20 and 70 degrees have the same numbers, the other way round.

## More examples

The same ideas in other places.

**1. How far, how long?** A download has 90 MB left, and gets 12 MB per second. How much is left, second by second?

```python
left, speed = 90, 12
for seconds in (1, 2.5, 7.5):
    print("after", seconds, "s:", left - speed * seconds, "MB left")
```

```text
after 1 s: 78 MB left
after 2.5 s: 60.0 MB left
after 7.5 s: 0.0 MB left
```

Speed x time works for everything that goes evenly. (Whole numbers stay whole here. With 2.5 they become numbers with a point, 5b.)

**2. Overlapping appointments.** That's part 3 with only one direction. A meeting goes from `start` to `end`:

```python
def at_the_same_time(a: tuple[int, int], b: tuple[int, int]) -> bool:
    a_start, a_end = a
    b_start, b_end = b
    return a_start < b_end and b_start < a_end

print(at_the_same_time((9, 11), (10, 12)))
print(at_the_same_time((9, 11), (11, 12)))
print(at_the_same_time((9, 17), (12, 13)))
```

```text
True
False
True
```

The second pair only touches: one ends when the other begins. In the third pair, one is completely inside the other, and that's an overlap, too. Every calendar app has this line in it.

**3. How long do they share?** The same appointments, with `min` and `max`:

```python
a, b = (9, 11), (10, 14)
print("shared from", max(a[0], b[0]), "to", min(a[1], b[1]))
print("hours:", min(a[1], b[1]) - max(a[0], b[0]))
```

```text
shared from 10 to 11
hours: 1
```

The shared piece starts at the *later* start, and stops at the *earlier* end.

**4. Degrees that aren't degrees.** What should be "straight to the side" (90 degrees):

```python
import math
print("with radians:   ", round(math.sin(math.radians(90)), 2))
print("without radians:", round(math.sin(90), 2))
```

```text
with radians:    1.0
without radians: 0.89
```

0.89 doesn't look wrong at all. That's why this mistake lives so long. Test with 0 and 90, where you know the answer.

**5. Now you.** The ball is the box `(100, 50, 10, 10)`, and a brick is `(106, 40, 60, 30)`. Do they overlap? How wide and how high is the shared piece? So did the ball come from the side?

<details><summary>Answer</summary>

Yes. From left to right, the shared piece goes from 106 (the bigger left side) to 110 (the smaller right side): 4 wide. From top to bottom it goes from 50 to 60: 10 high. It's narrow and high, so the ball came from the side, and `vx` has to turn around.

</details>

## Your turn
Open [`bricks.py`](bricks.py), and write the five functions.

```powershell
py play.py
```

Space: start. Left and right (or A and D): the paddle. **N**: new game.

| You've written | What the game does then |
|---|---|
| `fly` and `bounce_walls` | the ball flies through everything, and bounces off the walls. (It's slow, because it stops at the missing `overlap` in every picture.) |
| `overlap` and `hit_side` | bricks disappear. At the paddle, `off_the_paddle` is missing |
| `off_the_paddle` | you can aim |

Then go back with `cd ..\..\..`, and check: `py check.py L6`. Numbers with a point don't have to be exact to the last place. The grader allows a tiny difference.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the ball shakes in the wall | the sign changes again and again | part 2: `abs(vx)`, and `-abs(vx)` on the right |
| the ball flies downwards from the paddle | the minus at `vy` is missing | up is negative |
| it flies off in strange directions | degrees went into `math.sin` | `math.radians(...)` first |
| it always flies straight up, or always 60 degrees | the place on the paddle isn't between -1 and 1 | compare the ball's middle with the paddle's *middle*, and divide by *half* its width |
| bricks disappear although the ball isn't near | one of the four questions in `overlap` is wrong | draw two boxes, and test all four sides |
| the ball goes through a whole row like a drill | `hit_side` mixes up width and height | narrow and high means: from the side |
| `NameError: name 'math' is not defined` | the `import` at the top is gone | `import math` |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Work out the first two in your head, before you run anything. Save, then check from the main course folder: `py check.py L6`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What do sine and cosine do in this game? Explain it without a formula.

<details><summary>One good answer</summary>I know at which angle the ball should fly, but I can only move it to the side and up or down. Sine says how much of the flight goes to the side, and cosine how much goes up. I multiply both by the speed.</details>

## Stop point
✅ Good place to stop, or carry on with [L7: life](../L7_life/README.md). It's a short one.

## Optional challenge
In [`play.py`](play.py), find the ball's speed, and make it a little faster with every brick. When does it become too hard? (Not graded.)

---
← [L5: falling blocks](../L5_falling_blocks/README.md) · Next: **[L7: life →](../L7_life/README.md)**
