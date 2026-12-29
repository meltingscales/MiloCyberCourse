# L9: Textures

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L9: Textures**

**Time:** 60–100 min · **Before you start:** [L8: Pixels](../L8_pixels/README.md)

**Ready?** Can you say what `picture[3][0]` is, in words? If not, look at the grid in [L8](../L8_pixels/README.md).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L8: you want the pixel in column 9 of row 4. What do you write: <code>frame[9][4]</code> or <code>frame[4][9]</code>?
   <details><summary>Answer</summary><code>frame[4][9]</code>. The outer list has the rows, so the row (y) comes first.</details>
2. From 5d: it's 200 minutes. Which two operators give you the full hours, and the minutes left over?
   <details><summary>Answer</summary><code>200 // 60</code> is 3 full hours, and <code>200 % 60</code> is 20 minutes. <code>%</code> throws away the full rounds.</details>
3. From 5f: what does <code>int(7.9)</code> give?
   <details><summary>Answer</summary>7. It cuts off, and doesn't round.</details>

## Why it matters
A game world of a few kilometers would need billions of pixels, if somebody had to paint them all. Instead there's one small picture of bricks, repeated a thousand times, and stretched to the size of the wall. Today you write the function that makes that possible. Everything in L11 to L15 calls it, thousands of times for each picture.

![A floor of tiles, turned a little. The pattern goes on in all directions](scene.png)

In words: this endless floor is one picture with 32 x 32 pixels, `tiles.bmp`. For each pixel on the screen, `pick` says which pixel of the small picture belongs there.

## You will be able to
- find the right pixel of a picture, whatever its size
- repeat a picture without an end, and make it bigger or smaller
- make a color lighter or darker

## New words
- **[texture](../../course0-computerFoundations/GLOSSARY.md#texture)**: a picture that gets put on something: a wall, a floor, a ball.
- **[u and v](../../course0-computerFoundations/GLOSSARY.md#u-and-v)**: a place in a texture, as two numbers from 0 to 1. u says how far from left to right, v how far from top to bottom.

## The idea

**1. Say "how far", and not "which pixel".** "The door is in the middle of the wall" is true for any wall. "The door is at 3 meters" only fits one. It's the same with textures: `u = 0.5` is the middle, whether the picture has 16 pixels or 2,000. So everybody who works with textures talks in **u** (from left to right) and **v** (from top to bottom), both from 0.0 to 1.0.

![A texture with 4 x 4 pixels, and a second copy of it on the right. u goes from 0 to 1 over the first one, and from 1 to 2 over the copy](uv.svg)

In words: the point at u = 0.6, v = 0.3 lies in column 2 of row 1. At u = 1.6 you're in the copy, in the same place.

**2. From u to the pixel: times the width, and cut off.** With 4 pixels, u = 0.6 is at 2.4. That's still inside of pixel 2, so cut off the decimals with `int`: 2. (Don't round! At 2.9 you're nearly at the end of pixel 2, but still in it.) It's called the *nearest pixel*, and it gives old games their blocky look.

**3. The picture never ends: `% 1`.** You know `%` from 5d: it throws away the full rounds, like a clock. `% 1` throws away the full *ones*, and leaves what's behind the point. 1.25, 7.25 and 100.25 all become 0.25.
In Python, that also works below 0: `-0.75 % 1` is 0.25, because the answer is never negative. (Some other languages do it differently, and programmers who switch fall into that trap.)
There's one tiny exception. A number that's almost 0, but a hair below it, like -0.000000000000000001, gives *exactly* 1.0, because the true answer has too many nines for a float. Then times the width is one too far: an `IndexError`, once in a million pixels, just when you show it to somebody. So take care of it: `min(..., width - 1)`.

**4. Another size.** To make a picture bigger or smaller, go through the pixels of the *new* one, and ask for each: where would you be in the old one? That's a u and a v, and `pick` does the rest.
Which u does the first of 2 new pixels have? It reaches from 0 to 0.5, and it should speak for its **middle**, 0.25. So it's `(x + 0.5) / width`. Without the `+ 0.5`, each pixel would speak for its left edge, and the picture would move over to one side:

```python
strip = ["red", "green", "blue", "gold"]
print([strip[int((x + 0.5) / 2 * 4)] for x in range(2)], "with the middle")
print([strip[int(x / 2 * 4)] for x in range(2)], "with the left edge")
```

```text
['green', 'gold'] with the middle
['red', 'blue'] with the left edge
```

With the left edge, red is there, at the very beginning, but nothing from the last quarter ever is. With the middle, one is left out at each end. That's fair. (`[... for x in range(2)]` is a short way to write a loop that fills a list.)

**5. Lighter and darker: times a number.** Half as bright is each of the three parts times 0.5. All three get the same factor, and so the *kind* of color stays. Then cut to whole numbers, and don't go above 255: a color can't be brighter than full. That's `min(..., 255)`.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see the same ideas on a texture with only one row.

```powershell
cd courses\trackL-gamesAndGraphics\L9_textures
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
The same u, on a strip with 4 pixels and on one with 10:
  u = 0.0   pixel 0 of 4   pixel 0 of 10
  u = 0.3   pixel 1 of 4   pixel 3 of 10
  u = 0.5   pixel 2 of 4   pixel 5 of 10
  u = 0.99  pixel 3 of 4   pixel 9 of 10

20 places on the screen, and u goes from 0 to 2.5:
  RRGGBBYYRRGGBBYYRRGG

What % 1 does:
   0.25 % 1 = 0.25
   1.25 % 1 = 0.25
   7.25 % 1 = 0.25
  -0.75 % 1 = 0.25

A gray of 180, darker and lighter:
  times 0   =   0   that fits into a color: 0
  times 0.5 =  90   that fits into a color: 90
  times 1   = 180   that fits into a color: 180
  times 1.4 = 251   that fits into a color: 251
  times 2   = 360   that fits into a color: 255
```

Now take away the `% 1` in the line with `strip[int(...)]`, and run it again. What does the message say, and why does it only happen after a while? (To start over: Discard changes.)

## More examples

Skip them if you want to start.

**1. The same place in three sizes.** A sign has its text at u = 0.35. In which column is that?

```python
for width in (10, 64, 640):
    print(f"{width:>4} pixels wide: column", int(0.35 * width))
```

```text
  10 pixels wide: column 3
  64 pixels wide: column 22
 640 pixels wide: column 224
```

That's why nobody writes down the column: it changes with each size.

**2. A checkered line.** Which cell are you in, and is its number even? Here each cell is 3 wide:

```python
line = ""
for x in range(14):
    line = line + ("#" if x // 3 % 2 == 0 else ".")
print(line)
```

```text
###...###...##
```

`x // 3` is the number of the cell, and `% 2` tells even from odd. (`"#" if ... else "."` is an `if` that fits into one line.) On a board, you add up the numbers of the column and the row *before* you ask for even or odd.

**3. Why the order matters.** Lighter first and then cut off, or the other way round? Twice as bright, and then half as bright again:

```python
color = 200
print("cut off in between:", int(min(color * 2, 255) * 0.5))
print("only at the end:   ", int(min(color * 2 * 0.5, 255)))
```

```text
cut off in between: 127
only at the end:    200
```

What's cut off is gone, and no later step brings it back. The sky in an overexposed photo stays white for the same reason.

**4. Now you.** A texture is 8 pixels wide. You ask for u = -0.1. Which column do you get?

<details><summary>Answer</summary>

<code>-0.1 % 1</code> is 0.9, and 0.9 * 8 = 7.2, so it's column <b>7</b>, the last one. That fits: a bit to the left of the edge is the end of the copy on the left.

</details>

## Your turn

Write the four functions in [`textures.py`](textures.py). The exact rules are under each `def`.

1. `checkerboard(width, height, cell, first, second)`: two loops as in L8, and the trick with even and odd from the second example.
2. `pick(texture, u, v)`: parts 2 and 3. The height is `len(texture)`, the width `len(texture[0])`.
3. `resize(texture, width, height)`: part 4. It's short, because `pick` does the work.
4. `shade(color, brightness)`: part 5. Unpack the color first: `red, green, blue = color`.

Check from the main course folder: `py check.py L9`.

**Then fly.** In this folder, start `py play.py`. The arrows move you over the floor, A and D turn it, + and - bring you nearer or farther, K and L make it darker or lighter, and Space takes the next picture. Get really close: those big squares are what "nearest pixel" means. This effect was the showpiece of many computer demos in the early 1990s.

**Is it slow?** The title of the window shows how many pictures per second you get. About 30 is the most that it tries, and 10 are enough to have fun. If it's less, open `play.py`, and set `WIDTH, HEIGHT = 120, 75`. That's half the pixels, so half the work. It works in all the lessons that follow. (Where there's a `ZOOM`, make that a quarter smaller, too.)

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `IndexError` in `pick`, but only sometimes | `% 1` is missing, or the tiny number below 0 | part 3: `% 1`, and `min(..., width - 1)` |
| the picture is tilted over: rows are columns | u and v are swapped | u belongs to x and the width, v to y and the height. Then `texture[y][x]` |
| the checkerboard has stripes | only x or only y counts | add both cell numbers, then `% 2` |
| strange colors when it gets lighter | a part is above 255 | `min(..., 255)` for each of the three |
| `Not written yet: the function new_frame` | this lesson's window uses your file from L8 | finish [L8](../L8_pixels/README.md) first |
| `can't open file '...play.py'` | the terminal is in another folder | `cd courses\trackL-gamesAndGraphics\L9_textures` |

If you've been at this for more than 200 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py L9`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does a game say "u = 0.5", and not "pixel 32"?

<details><summary>One good answer</summary>Because 0.5 is the middle of every picture, whatever its size. The artist can deliver a sharper texture with four times as many pixels, and no wall in the game has to be changed. "Pixel 32" would only be the middle of one certain picture.</details>

## Stop point
✅ Good place to stop, or carry on with [L10: A cube of lines](../L10_wire_cube/README.md).

## Optional challenge
Make your own texture. Open Paint, set the size to 64 x 64 pixels, draw something whose left edge fits to its right edge, and save it as *BMP picture*, 24-bit, in this folder. Then change one name in `play.py`: `canvas.load("my_tiles.bmp")`. (Not graded.)

---
← [L8: Pixels](../L8_pixels/README.md) · Next: **[L10: A cube of lines →](../L10_wire_cube/README.md)**
