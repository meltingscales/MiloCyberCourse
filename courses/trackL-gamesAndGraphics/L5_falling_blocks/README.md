# L5: Falling blocks: turn, fit, and clear the row

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L5: Falling blocks: turn, fit, and clear the row**

**Time:** 75–120 min · **Before you start:** [L4: mines](../L4_mines/README.md)

**Ready?** Can you write a loop in a loop that visits every cell of a board? If not, look at part 1 in [L4](../L4_mines/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L4: a board is 12 wide. Which question decides if a cell with the column x is on it?
   <details><summary>Answer</summary>Is x at least 0, and smaller than 12? 12 itself is already outside, because the last column is 11.</details>
2. From L3: why does <code>move</code> make a new state, and not change the old one?
   <details><summary>Answer</summary>Because the old one is in the history. If it changes, there's nothing left to go back to.</details>
3. From 5n: how do you look something up in a dictionary, if the key might not be there?
   <details><summary>Answer</summary>With <code>.get(key, something)</code>, or by asking <code>in</code> first. <code>[...]</code> alone stops with a <code>KeyError</code>.</details>

## Why it matters
A spreadsheet, a photo, a seating plan and the page of a game: all of these are tables with rows and columns. In this lesson, you work with a table as a program does it, and one line of arithmetic turns a picture by 90 degrees. The photo app on your phone does the same with twelve million points.

![The game in the middle: some rows at the bottom, a block on its way down, the next one on the right, and 700 points](finished.svg)

In words: blocks fall into a well. You move and turn them. A row that's completely full disappears, and gives points. If there's no room for a new block, it's over. (You may know it as *Tetris*, which was written in Moscow in 1984.)

## You will be able to
- read and change a cell in a list of lists
- turn a shape with one line of arithmetic, and check it on paper
- use one question ("does it fit?") for every kind of movement

## New words
- **[list of lists](../../course0-computerFoundations/GLOSSARY.md#list-of-lists)**: a list whose entries are lists. The simplest way to store a table.
- **[collision](../../course0-computerFoundations/GLOSSARY.md#collision-games)**: two things want to be in the same place.

## The idea

**1. The well is a list of rows.** Each row is a list of texts: `""` is an empty cell, and `"blue"` is a cell with something blue in it. So you need two numbers:

```python
well = [["", "", ""],
        ["", "red", ""],
        ["blue", "red", ""]]
row = well[1]               # the second row: ["", "red", ""]
print(row[1])               # red
print(well[1][1])           # the same in one line
print(well[2][0])           # blue
```

`well[y][x]`: first the row, then the place in it. So y comes **first**, although we write places as `(x, y)`. This is the mistake that everybody makes here, and more than once.

`len(well)` is the height, and `len(well[0])` is the width.

**2. A block is four cells.** A list of four pairs, for example `[(0, 0), (0, 1), (1, 1), (2, 1)]`. Moving it means adding the same step to all four. That's L3's step, in a loop.

**3. Does it fit?** Every movement in this game is made in the same way: make the new cells, ask if they fit, and take them only if they do. They don't fit if one of them is

* left or right of the well, or below it,
* or on a cell that isn't empty.

What about above it? A new block may stick out at the top while you turn it, so that's fine. But then you can't look into the well: `well[-1]` is no error. It's the last row, at the *bottom* (5i). So ask "is y at least 0?" first.

And when has a block landed? If it doesn't fit one row further down. No other rule is needed.

**4. Full rows.** A row is full if there's no `""` in it: `"" not in row`. The full ones disappear, and the ones above fall down. That sounds like a lot of moving. It's easier to build a new well: collect the rows that are *not* full, and put as many empty rows on top as are missing.

And there's a trap with the empty rows. `[""] * 3` is a row with three empty cells, and that's fine. But if you make *one* row and put it into the well twice, both places have the same list:

![Left: both places of the well lead to the same row, so a color shows up in both. Right: each place leads to a row of its own](rows.svg)

In words: on the left, there's one row with two names. If you color a cell in it, you see it twice. On the right, there are two rows. This is L3's trap again: no copy, only one more way to the same list. So make a new list for each row, in the loop: `rows.insert(0, [""] * width)`. (`insert(0, ...)` puts something at the start of a list.)

**5. A quarter turn.** Think of the block in a small box. Its size is 3 here, so rows and columns are 0, 1 and 2. Turn it to the right. What was the top row becomes the right column, and what was the left column becomes the top row:

![A shape in a 3 by 3 box, before and after the turn. (0, 0) goes to (2, 0), and (0, 1) goes to (1, 0)](turn.svg)

In words: each cell keeps its color, so you can follow it. `(0, 0)` goes to `(2, 0)`, `(0, 1)` goes to `(1, 0)`, `(1, 1)` stays, and `(2, 1)` goes to `(1, 2)`. The rule: **the new x is `size - 1 - y`, and the new y is the old x.** Why "- 1"? The last column in a box of 3 is 2.

You don't have to believe it. Take the four cells, calculate, and compare with the picture. Such a rule is quickly wrong by one, or turns to the left. A paper with four cells finds that in a minute. And if you turn four times, everything must be where it was.

## Demo
**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see a table, the trap with the shared row, and a mirror.

```powershell
cd courses\trackL-gamesAndGraphics\L5_falling_blocks
py demo.py
```

[`demo.py`](demo.py) has a shelf with three rows and four places. Read it, then run it. **You should see:**

```text
row 1, column 3: jar
  .    .    .    .
  cup  .    pot  jar
  box  box  tin  lid
Which rows have a free place?
  row 0 True
  row 1 True
  row 2 False
shelf[-1] is the last row: ['box', 'box', 'tin', 'lid']
Two new rows, made the wrong way:
  .    cup  .
  .    cup  .
Two new rows, made the right way:
  .    cup  .
  .    .    .
A shape, as in a mirror (left and right change places):
  [(0, 0), (0, 1), (1, 1)] becomes [(1, 0), (1, 1), (0, 1)]
```

* "The wrong way" puts one cup on a shelf, and it's on both.
* The mirror is `(1 - x, y)`: x goes from the other side, and y stays. A turn is nearly the same, but x and y also change places.

## More examples

Take these for practice with tables, or go on to your part.

**1. Going through a table.** How many seats are taken in each row of a small cinema?

```python
seats = [["", "ada", "ben"], ["", "", ""], ["cleo", "", "dan"]]
for y in range(len(seats)):
    taken = 0
    for x in range(len(seats[y])):
        if seats[y][x] != "":
            taken = taken + 1
    print("row", y, "has", taken)
```

```text
row 0 has 2
row 1 has 0
row 2 has 2
```

**2. x and y mixed up.** The table here is 4 wide and 2 high:

```python
table = [["a", "b", "c", "d"], ["e", "f", "g", "h"]]
x, y = 3, 1
print(table[y][x])
try:
    print(table[x][y])
except IndexError as error:
    print("IndexError:", error)
```

```text
h
IndexError: list index out of range
```

Here you're lucky: the program stops. In a table that's as wide as it's high, you'd get a wrong cell, and no message.

**3. Keep the good ones.** Take out the days on which nobody came, and fill up at the front, so that there are still five numbers:

```python
visitors = [12, 0, 7, 0, 3]
kept = []
for number in visitors:
    if number != 0:
        kept.append(number)
print(kept)
while len(kept) < 5:
    kept.insert(0, "-")
print(kept)
```

```text
[12, 7, 3]
['-', '-', 12, 7, 3]
```

This is `clear_rows` with numbers in place of rows.

**4. A table by hand, and by `*`.** A company plans two shifts with three desks each:

```python
plan = [["free"] * 3] * 2
plan[0][0] = "ada"
print(plan)
plan = [["free"] * 3 for _ in range(2)]
plan[0][0] = "ada"
print(plan)
```

```text
[['ada', 'free', 'free'], ['ada', 'free', 'free']]
[['ada', 'free', 'free'], ['free', 'free', 'free']]
```

In the first plan, Ada works both shifts. The second one makes a new row in each round. (`[... for _ in range(2)]` is a loop that builds a list, written in one line. You can use a normal loop with `append`, too.)

**5. Now you.** The block `[(0, 0), (1, 0), (2, 0), (1, 1)]` looks like a T, in a box of size 3. Turn it to the right on paper. Which four cells do you get?

<details><summary>Answer</summary>

`(2, 0)`, `(2, 1)`, `(2, 2)` and `(1, 1)`. The bar was at the top, and now it's on the right. The middle stayed where it was, and the foot of the T now points to the left.

</details>

## Your turn
Open [`blocks.py`](blocks.py), and write the six functions, in the order they stand there.

```powershell
py play.py
```

Left and right: move. Up: turn. Down: faster. Space: drop. **P**: pause. **N**: new game.

| You've written | What the game does then |
|---|---|
| `moved` and `fits` | a block falls, and you can move it. At the bottom, `land` is missing |
| `land`, `clear_rows` and `points` | blocks pile up, full rows disappear, and you get points |
| `turn` | now it's the real game |

Until everything is there, the game stops now and then, and says which function it needed. For `turn`, take a paper first.

Then go back with `cd ..\..\..`, and check: `py check.py L5`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `IndexError: list index out of range` | `well[x][y]`, or a cell outside the well | `well[y][x]`, and ask about the border first |
| a block stops in the air, or won't turn at the top | with y = -1 you looked at the bottom row | a cell above the well is fine: only look into the well if y is at least 0 |
| one color shows up in many rows at once | the empty rows are all the same list | part 4: a new `[""] * width` in each round |
| only one of two full rows disappears | you remove rows from the list that you're going through (5j) | collect the others in a new list |
| it turns to the left, or jumps | the minus stands at the wrong number, or the "- 1" is missing | check with the picture: `(0, 0)` must go to `(2, 0)` |
| blocks overlap | `fits` doesn't look at the color, or only at the first cell | all four, and `return True` only after the loop |
| the level goes up, but not the points | `points` doesn't use the level | read the example in the file |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Work out the first two in your head, before you run anything. Save, then check from the main course folder: `py check.py L5`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

The game has falling, moving to the side and turning. Why is one function, `fits`, enough for all three?

<details><summary>One good answer</summary>Each time, I first make the new cells, and nothing has changed yet. Then I ask if these four cells are free. It doesn't matter how they came about. If the answer is no, I throw them away, and the block stays as it was.</details>

## Stop point
✅ Good place to stop, or carry on with [L6: bricks](../L6_bricks/README.md). If you want one more game that moves from cell to cell: in [C6g](../../trackC-dataStructures/6g_snake/README.md) you build Snake.

## Optional challenge
Close to a wall, a block often can't turn. Real games then try to push it one column to the left or right. That's a change in [`play.py`](play.py): find the place where it calls `turn`, and try the two other columns, if the first one doesn't fit. (Not graded.)

---
← [L4: mines](../L4_mines/README.md) · Next: **[L6: bricks →](../L6_bricks/README.md)**
