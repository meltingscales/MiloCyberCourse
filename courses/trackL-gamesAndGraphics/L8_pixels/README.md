# L8: Pixels

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L8: Pixels**

**Time:** 75–120 min · **Before you start:** [5i: lists](../../course5-pythonFromZero/5i_lists/README.md), [5j: for loops](../../course5-pythonFromZero/5j_for_loops/README.md) and [5m: return](../../course5-pythonFromZero/5m_return_values/README.md)

**Ready?** Can you write a function that returns a list with the numbers 1 to 5, made with a loop? If not, reread [5j](../../course5-pythonFromZero/5j_for_loops/README.md) first. You don't need L1 to L7 for this lesson: the graphics half of the track starts here.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5j: which numbers does <code>range(4)</code> give, and how many are they?
   <details><summary>Answer</summary>0, 1, 2 and 3. Four numbers, and the 4 itself isn't one of them.</details>
2. From 5o: why would you put three numbers into a tuple, and not into three variables?
   <details><summary>Answer</summary>They belong together and make one thing, like a place or a color. You can hand it over as one value, and unpack it when you need the parts.</details>
3. From 0b: does the extension change what's inside a file?
   <details><summary>Answer</summary>No. It only says which program should open it. The content stays the same, whatever the name says.</details>

## Why it matters
Every window, film and game that you see is a list of colored dots, calculated again many times per second. In this half of the track, you build that from the bottom: today dots and lines, and at the end you walk through a 3D world of your own. You'll also write a picture file byte by byte. People who look into suspicious files do the same thing the other way round.

![A night sky with curves made of straight lines, and a small house in the middle](scene.png)

In words: that's what your four functions draw at the end of this lesson. All of it is straight lines and single dots, also the curves in the corners.

## You will be able to
- store a picture as a list of rows, and change one dot in it
- draw a straight line between any two points
- say what's in a picture file, byte by byte

## New words
- **[pixel](../../course0-computerFoundations/GLOSSARY.md#pixel)**: one dot of a picture. It has exactly one color.
- **[frame](../../course0-computerFoundations/GLOSSARY.md#frame-games)**: one whole picture, ready to be shown. A game makes a new one many times per second.
- **[bitmap (BMP)](../../course0-computerFoundations/GLOSSARY.md#bitmap-bmp)**: a picture file that simply lists the color of each pixel.

## The idea

**1. A picture is a list of rows.** And a row is a list of colors. A color is a tuple with three numbers: how much red, green and blue light, each from 0 (none) to 255 (full). `(0, 0, 0)` is black, `(255, 255, 255)` is white, and `(255, 200, 0)` is a warm yellow.

![A grid of 9 columns and 5 rows. frame[2] is the whole third row, frame[2][5] is one pixel in it](grid.svg)

In words: `frame[2]` opens the outer list, and gives you a row. `frame[2][5]` takes the pixel in column 5 of that row. So the **row comes first**: `frame[y][x]`. That's the opposite of how you say "x and y", and it's the most common mistake of all.
And there's a second surprise: row 0 is at the *top*. y grows **downwards**, as when you read a page.

In `pixels.py`, two lines above the functions give these kinds of values a name: `Color = tuple[int, int, int]` (a tuple with three whole numbers) and `Picture = list[list[Color]]` (a list of rows, and each row is a list of colors). So `frame: Picture` is a [type hint](../../course0-computerFoundations/GLOSSARY.md#type-hint) as in 5m, only easier to read. The other lessons do this, too: when a hint has a name that you don't know, look for it at the top of the file.

Making such a list needs a loop inside a loop. The outer one makes the rows, the inner one fills a row:

```python
table = []
for y in range(2):              # for each row ...
    row = []                    # ... begin a new, empty list
    for x in range(3):
        row.append(x * 10 + y)
    table.append(row)
print(table)
```

```text
[[0, 10, 20], [1, 11, 21]]
```

**2. Each row needs a list of its own.** It's tempting to make one row and use it again and again. But then all rows *are* the same list, only with several names, and a dot in one of them shows up in all of them. The demo shows it. That's why `row = []` stands *inside* of the outer loop.

**3. Outside of the picture, nothing happens.** A line may begin outside of the window. Then your function should quietly do nothing. Too big an index stops Python with an `IndexError`, so you'd notice that. But an index below 0 is dangerous, because Python has a meaning for it: `-1` is the last one (5i). The dot would come in again on the other side. So check all four borders *before* you write.

**4. A line is a walk in small steps.** From (10, 5) to (22, 8): you have to go 12 to the right and 3 down. Take the longer way as the number of steps, 12. Then no pixel is left out. After step `i`, you've done `i / 12` of the way, in x *and* in y:

| step | part of the way | x | y | rounded |
|---|---|---|---|---|
| 0 | 0/12 | 10 | 5 | (10, 5) |
| 3 | 3/12 | 13 | 5.75 | (13, 6) |
| 6 | 6/12 | 16 | 6.5 | (16, 6) |
| 12 | 12/12 | 22 | 8 | (22, 8) |

There's no half pixel, so you round. (Python rounds 6.5 to 6: exactly in the middle, it takes the even number. For a line, that doesn't matter.) And with 12 steps, you visit **13** pixels: the start counts, too. It's the fence with 12 gaps and 13 posts.
`abs(...)` gives a number without its sign, so `abs(3 - 10)` is 7. You need it, because a line may also go to the left or up.

**5. A picture file is a header, and then bytes.** Each number from 0 to 255 fits into one [byte](../../course0-computerFoundations/GLOSSARY.md#byte). That's no accident: it's why colors stop at 255. A BMP file looks like this:

![A picture with 2 x 2 pixels, and the file: a header with 54 bytes, the bottom row, the top row. After each row there are two zeros](file.svg)

In words: first come 54 bytes that describe the picture. That's the **header**. The first two are the letters `BM`, and by them a program recognizes the file. This is 0b again: the *name* says `.bmp`, but the *inside* decides. Then come the pixels, in an order that needs some getting used to:
* the **bottom** row first, and the top row last
* for each pixel **blue, green, red**, and not red, green, blue
* each row is filled up with zeros until its length can be divided by 4

This isn't logical, it's from the 1980s. File formats are full of such decisions, and all you can do is follow them exactly.
The header is written for you in `bmp_header`. Numbers above 255 need several bytes there, and the *smallest* part comes first ("little-endian"). The demo shows how 300 becomes `44, 1, 0, 0`: that's 44 + 1 * 256.

One thought for later: a header is only a *claim*. It can say "1000 x 1000 pixels", and then the file ends after ten. A program that believes it and reads on has a problem, and more than one security hole began exactly there. The workbench of this track checks it when it loads a picture.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see rows and columns, the trap with the shared row, and numbers as bytes.

```powershell
cd courses\trackL-gamesAndGraphics\L8_pixels
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
.....*
..##..
.####.
rows: 3  columns: 6

Three rows that are really one:
.....*
.....*
.....*

A walk from x = 10 to x = 22, in 4 steps:
  step 0: 0% of the way, x = 10.0
  step 1: 25% of the way, x = 13.0
  step 2: 50% of the way, x = 16.0
  step 3: 75% of the way, x = 19.0
  step 4: 100% of the way, x = 22.0

The same number as bytes in a file:
       7 -> [7, 0, 0, 0]
     300 -> [44, 1, 0, 0]
   70000 -> [112, 17, 1, 0]
```

Now change `wrong = [row, row, row]` into `wrong = [["."] * 6, ["."] * 6, ["."] * 6]`. How many stars are there now, and why? (To start over: Discard changes.)

## More examples

Four small pieces, from easy to a surprise. Skip them if you want to start.

**1. Count a color.** Two loops, one inside of the other, are also how you *read* a picture:

```python
W, R = (255, 255, 255), (200, 0, 0)
flag = [[R, W, R],
        [W, W, W],
        [R, W, R]]
red = 0
for row in flag:
    for color in row:
        if color == R:
            red = red + 1
print(red, "red pixels of", len(flag) * len(flag[0]))
```

```text
4 red pixels of 9
```

If you only need the values, and not their places, you don't need `range`.

**2. A line by hand.** From x = 2 to x = 7, while y goes from 9 down to 7. Watch where the rounding jumps:

```python
for i in range(5 + 1):
    x = 2 + (7 - 2) * i / 5
    y = 9 + (7 - 9) * i / 5
    print(round(x), round(y), f"(y was {y:.1f})")
```

```text
2 9 (y was 9.0)
3 9 (y was 8.6)
4 8 (y was 8.2)
5 8 (y was 7.8)
6 7 (y was 7.4)
7 7 (y was 7.0)
```

`7 - 9` is below 0, and so y gets smaller by itself. You don't need a special case for lines that go up.

**3. What kind of file is it, really?** The first bytes tell you. Here are the beginnings of three files that somebody sent you:

```python
starts = {"holiday.bmp": b"BM\x36\x00", "invoice.bmp": b"MZ\x90\x00", "cat.bmp": b"\x89PNG"}
for name, first in starts.items():
    print(name, list(first[:2]), first[:2] == b"BM")
```

```text
holiday.bmp [66, 77] True
invoice.bmp [77, 90] False
cat.bmp [137, 80] False
```

Only the first one is a BMP. `MZ` is how Windows *programs* begin, so `invoice.bmp` is an `.exe` with a harmless name. (`b"..."` is a text made of bytes, and `\x36` is one byte, written in [hex](../../course0-computerFoundations/GLOSSARY.md#hexadecimal-hex).) Malware analysts look at these first bytes before anything else.

**4. Now you.** A picture is 6 pixels wide and 10 high. How many bytes does the BMP file have, with its header?

<details><summary>Answer</summary>

One row has 6 * 3 = 18 bytes. 18 can't be divided by 4, so two zeros follow: 20. Ten rows are 200 bytes, and with the header it's **254**.

</details>

## Your turn

Write the four functions in [`pixels.py`](pixels.py). The exact rules are in the text under each `def`. Replace the line with `raise NotImplementedError("FILLMEIN")` by your own lines.

1. `new_frame(width, height, color)`: two loops, as in part 1.
2. `set_pixel(frame, x, y, color)`: one `if` with all four borders, and then one line.
3. `draw_line(frame, x0, y0, x1, y1, color)`: the walk from part 4. Don't forget the line that's only one pixel: 0 steps, and you can't divide by 0.
4. `bmp_pixels(frame)`: the order from part 5. Begin with `data = bytearray()`. That's a list for bytes: `data.append(200)` puts one more at the end, and `bytes(data)` at the end makes it final. `reversed(frame)` gives you the rows from the last to the first.

After each function, check from the main course folder: `py check.py L8`. The others stay on TODO, and that's fine.

**Then draw.** When all four are right, go into this folder, and start:

```powershell
py play.py
```

It's a small paint program. Drag the mouse to draw, press 1 to 7 for the colors, C to clear, and B to save your picture as `my_picture.bmp`. Double-click that file in the File Explorer: Windows opens it, and you've written every byte of it.
Is a function still missing? Then `play.py` says in one line which one, and stops. Esc closes the window. (The window itself is made in [`canvas.py`](../canvas.py), one folder up. You don't have to read it.)

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| a dot appears in every row | all rows are the same list | make the new, empty `row` inside of the outer loop |
| `IndexError: list index out of range` | x and y are swapped, or a border is missing | `frame[y][x]`, and check `y` with `len(frame)`, `x` with `len(frame[0])` |
| a line leaves on the left and comes in again on the right | an index below 0 | check `0 <= x`, too |
| steep lines have holes | the steps only count the way in x | take the longer way of the two: `max(...)` |
| `my_picture.bmp` is upside down, or blue is red | the order in the file | the bottom row first, and blue, green, red |
| `can't open file '...play.py'` | the terminal is in another folder | `cd courses\trackL-gamesAndGraphics\L8_pixels` |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py L8`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How can a screen show a slanted line, when it only has square dots in rows and columns?

<details><summary>One good answer</summary>It can't, really. The program walks from one end to the other in small steps, one pixel at a time in the longer direction, and rounds the other number to the nearest row or column. So the line is a staircase. With enough pixels, your eye doesn't see the steps.</details>

## Stop point
✅ Good place to stop, or carry on with [L9: Textures](../L9_textures/README.md).

## Optional challenge
Hide a message in a picture. Change each red value to an even number (`red // 2 * 2`), and then add 1 where the next bit of your message is a 1. Nobody can see a difference of 1 in 255, but a program can read it back with `red % 2`. This is called *steganography*, and it's one reason why "it's only a picture" isn't an argument. (Not graded.)

---
← [L20: A saved game that you can't trust](../L20_save_file/README.md) · Next: **[L9: Textures →](../L9_textures/README.md)**
