# L4: Mines: neighbors, edges, and an area that opens

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L4: Mines: neighbors, edges, and an area that opens**

**Time:** 60–90 min · **Before you start:** [L3: crates](../L3_crates/README.md)

**Ready?** Can you say which place is one to the left and one up from `(4, 2)`? If not, look at the table in [L3](../L3_crates/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L3: two names, <code>a</code> and <code>b = a</code>, for a set. Somebody adds something to <code>b</code>. What about <code>a</code>?
   <details><summary>Answer</summary>It's in there, too. <code>=</code> doesn't copy: both names mean the same set. <code>set(a)</code> makes a copy.</details>
2. From L1: why is <code>board[-1]</code> more dangerous than <code>board[99]</code>?
   <details><summary>Answer</summary>99 stops the program, so you notice. -1 is silently the last entry, so the program goes on with something wrong.</details>
3. From 5k: what has to happen in a <code>while</code> loop so that it ends some day?
   <details><summary>Answer</summary>Something in it has to change the answer to the question, for example a list that gets shorter. Or there's a <code>break</code>.</details>

## Why it matters
"What's around me?" is a question for maps, pictures, and spreadsheets. And it's always wrong at the edges first. The second idea of this lesson is bigger: how something spreads, from one place to the next. That's how the mines game opens a whole area with one click. It's also how you find out which computers an attacker can reach from the first one.

![The game after one click: a large open area with numbers at its border, and four flags](finished.svg)

In words: one click opened this whole area. A number says how many mines are around a cell. Where nothing stands, it's zero. The rest is thinking: where must a mine be?

## You will be able to
- visit all cells around a cell, without falling off the board
- use a loop in a loop
- follow something that spreads, with a to-do list
- make chance testable

## New words
- **[flood fill](../../course0-computerFoundations/GLOSSARY.md#flood-fill)**: start at one cell, and go on to the neighbors, and their neighbors, until a border stops you.

## The idea

**1. A loop in a loop.** The eight cells around `(x, y)` have an x that's one smaller, the same, or one bigger, and the same for y. That's three times three. For that, you put one loop into another:

```python
for dy in (-1, 0, 1):
    for dx in (-1, 0, 1):
        print((dx, dy), end=" ")
    print("next row")
```

```text
(-1, -1) (0, -1) (1, -1) next row
(-1, 0) (0, 0) (1, 0) next row
(-1, 1) (0, 1) (1, 1) next row
```

For *each* round of the outer loop, the inner one runs from start to end. So the line in the middle runs 3 x 3 = 9 times. (`end=" "` makes `print` stay in the same line.) One of the nine is `(0, 0)`, the cell itself. It isn't its own neighbor.

You need the same pattern to go through a whole board: `for y in range(height):`, and in it `for x in range(width):`.

**2. The edges.** Not every cell has eight neighbors:

![A cell in the middle has 8 neighbors, one at the edge 5, one in the corner 3](around.svg)

In words: on a board that's 5 wide, x goes from 0 to 4. So a neighbor counts only if its x is at least 0 **and** smaller than the width, and the same for y with the height. This is the border from 5g, four times at once. The last column is `width - 1`, so it's `x < width`, and not `<=`.

You can always test such a rule with three cells: one in the middle, one at an edge, one in a corner.

**3. The number of a cell** is how many of its neighbors are in the set `mines`. With the function from part 2, that's 5j's counting loop.

**4. Opening an area: a to-do list.** If a cell has the number 0, no mine is near, so all its neighbors can open as well. If one of *those* has a 0, its neighbors open, too, and so on. How far? You can't know before. So keep a list of cells that you still have to look at:

1. Put the first cell on the list, and mark it as open.
2. As long as there's something on the list: take one cell from it.
3. If its number is 0, look at each neighbor. If it isn't open yet: open it, **and** put it on the list.

![Four moments: at the start one cell is on the list, then 5, then 6, and at the end none, and the area is open](flood.svg)

In words: yellow cells are open, but nobody has looked at their neighbors yet. White ones are done. The list grows and shrinks. When it's empty, everything that can open is open. The cells with a 1 opened, but they didn't pass it on, and so the mines stayed closed.

`while todo:` means "as long as the list isn't empty", because Python counts an empty list as false. `todo.pop()` takes the last one from the list and gives it to you.

The question "is it open already?" is the most important line. Two neighbors with a zero would otherwise put each other on the list forever.

This is called [flood fill](../../course0-computerFoundations/GLOSSARY.md#flood-fill). The paint bucket in a drawing program does the same. The zeros are the water, and the numbers are the walls. In a network, it's the other way round: there you *want* walls, so that a break-in doesn't flood everything: that's the segmentation from 2c.

**5. Chance, but fair.** The mines are hidden only *after* the first click, so nobody loses at once. `rng.sample(cells, 15)` picks 15 *different* things from a list. With 15 times `rng.choice`, you could get the same cell twice, and there would be too few mines.

`rng` (its hint is `random.Random`, a random generator) comes in from outside, as in 5u: the game gives a generator with real chance, and a test gives one with a fixed seed. (Once more, because it matters: `random` is right for games. For passwords and session ids, it's `secrets`.)

## Demo
**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** follow a to-do list, step by step.

```powershell
cd courses\trackL-gamesAndGraphics\L4_mines
py demo.py
```

[`demo.py`](demo.py) follows a rumor through an office. Everybody tells their friends, but dan and hana never pass anything on. Read it, then run it. **You should see:**

```text
ada tells everybody.   still on the list: ['ben', 'cleo']
cleo tells everybody.   still on the list: ['ben', 'eve', 'finn']
finn tells everybody.   still on the list: ['ben', 'eve', 'hana']
hana keeps quiet.   still on the list: ['ben', 'eve']
eve tells everybody.   still on the list: ['ben']
ben tells everybody.   still on the list: ['dan']
dan keeps quiet.   still on the list: []
7 have heard it: ['ada', 'ben', 'cleo', 'dan', 'eve', 'finn', 'hana']
They haven't: ['gus', 'ivo', 'kim', 'lou']
A row of 5 seats. Who sits next to whom?
  seat 0 has [1]
  seat 1 has [0, 2]
  seat 2 has [1, 3]
  seat 3 has [2, 4]
  seat 4 has [3]
```

* dan and hana are the cells with a number: they've heard it, but it ends there. So gus and ivo never hear it.
* kim and lou only know each other. No way leads to them.
* The seats are the board from part 2, with only one row.

Take out the line `if friend not in heard:` (and move the two lines under it to the left), and run it again. It never stops. Press `Ctrl+C`. (To start over: Discard changes.)

## More examples

Small pieces of the exercise with other data. Take what you need.

**1. A table with two loops.** Which rooms are there in a building with 2 floors and 3 rooms on each?

```python
rooms = []
for floor in range(2):
    for number in range(3):
        rooms.append((number, floor))
print(len(rooms), rooms)
```

```text
6 [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)]
```

The inner loop is finished for floor 0 before floor 1 begins.

**2. One beside the edge.** Somebody wrote `<=`:

```python
width = 4
for x in (-1, 0, 3, 4):
    print(x, "right:", 0 <= x and x < width, "  wrong:", 0 <= x and x <= width)
```

```text
-1 right: False   wrong: False
0 right: True   wrong: True
3 right: True   wrong: True
4 right: False   wrong: True
```

Only at 4 do the two differ. If you test in the middle of the board, you never see it. (Python also understands `0 <= x < width`, as you'd write it on paper.)

**3. `sample` or `choice`?** Three winners from five tickets:

```python
import random

rng = random.Random(0)
tickets = ["A", "B", "C", "D", "E"]
one_by_one = []
for _ in range(3):
    one_by_one.append(rng.choice(tickets))
print("three times choice:", len(set(one_by_one)), "different winners")
print("sample:            ", len(set(rng.sample(tickets, 3))), "different winners")
```

```text
three times choice: 2 different winners
sample:             3 different winners
```

`choice` puts the ticket back each time. `sample` doesn't.

**4. How far can an attacker get?** One laptop is infected. This says which computer may connect to which (made up):

```python
may_connect = {
    "laptop": ["printer", "files"],
    "printer": [],
    "files": ["backup", "laptop"],
    "backup": [],
    "payroll": ["files"],
}
reached = {"laptop"}
todo = ["laptop"]
while todo:
    computer = todo.pop()
    for other in may_connect[computer]:
        if other not in reached:
            reached.add(other)
            todo.append(other)
print("in danger:", sorted(reached))
```

```text
in danger: ['backup', 'files', 'laptop', 'printer']
```

It's the same loop as in the game. The laptop can't reach the backup directly, but the file server can. That's the line a defender would cut. (payroll is safe from this side: it may connect to files, but not the other way round.)

**5. Now you.** A board is one row with 6 cells, 0 to 5, and one mine at cell 4. You click on cell 1. Which cells open, and what do they show?

<details><summary>Answer</summary>

The cells 0, 1, 2 and 3. Cells 0, 1 and 2 have the number 0, so it goes on to the neighbors each time. Cell 3 opens with a 1, and stops there. The mine at 4 and cell 5 behind it stay closed: no way leads past the 1.

</details>

## Your turn
Open [`mines.py`](mines.py), and write the five functions.

```powershell
py play.py
```

Left button: open. Right button: a flag. (If your touchpad has no right button: **F** turns the flag mode on and off.) **N**: new game.

| You've written | What the game does then |
|---|---|
| nothing yet | a closed board. A click says which function is missing |
| `neighbors`, `count_mines`, `place_mines`, `open_cells` | the game runs |
| `is_won` | it notices that you've won |

You can't see much before the first four are done. So test each one by itself, as in 5s: write a line like `print(neighbors(0, 0, 5, 4))` at the bottom of your file, run the file with `py mines.py`, and take the line out later. Or ask the grader in between.

Then go back with `cd ..\..\..`, and check: `py check.py L4`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the window says `stopped after 10 seconds. Is there a loop that never ends?` | the same cells come onto the list again and again | only add cells that aren't in `opened` yet, and put them in both |
| only the cells right next to the click open | they were opened, but not put on the list | `todo.append(cell)` |
| the whole board opens, with the mines | cells with a number pass it on | only a 0 goes on |
| numbers at the edge are wrong | cells outside the board, or `<=` instead of `<` | test a corner: it has 3 neighbors |
| `TypeError: '...' object is not iterable` | `neighbors` gives back nothing, or one cell | give back a list, after both loops |
| `ValueError: Sample larger than population` | there are more mines than cells in your list | does your list have every cell of the board except the first one? |
| `can't open file '...play.py'` | the terminal is in another folder | `cd` into this lesson's folder |

If you've been at this for more than 180 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Work out the first two in your head, before you run anything. Save, then check from the main course folder: `py check.py L4`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Opening an area could go on forever. Why doesn't it?

<details><summary>One good answer</summary>Each cell comes onto the list only once, because I first ask if it's open already. The board has a limited number of cells. Each round takes one from the list, so at some point it's empty, and the loop ends.</details>

## Stop point
✅ Good place to stop, or carry on with [L5: falling blocks](../L5_falling_blocks/README.md).

## Optional challenge
Make the board bigger, or put more mines on it: the numbers are at the top of [`play.py`](play.py). At how many mines does it stop being fun? (Not graded.)

---
← [L3: crates](../L3_crates/README.md) · Next: **[L5: falling blocks →](../L5_falling_blocks/README.md)**
