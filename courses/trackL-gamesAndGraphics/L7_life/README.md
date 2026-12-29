# L7: Life: four rules that make machines

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L7: Life: four rules that make machines**

**Time:** 45–75 min · **Before you start:** [L6: bricks](../L6_bricks/README.md)

**Ready?** Can you write the function from [L4](../L4_mines/README.md) that gives the eight cells around a cell? You need nearly the same one here.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L6: the ball flies with 120 pixels per second, and the last picture was half a second ago. How far has it moved?
   <details><summary>Answer</summary>60 pixels: speed times time.</details>
2. From L4: how many neighbors has a cell in a corner, and why isn't it 8?
   <details><summary>Answer</summary>3. The other five would be outside of the board.</details>
3. From 5d: what's <code>17 % 5</code>, and what does it mean?
   <details><summary>Answer</summary>2. It's what's left over, if you take 5 away from 17 as often as possible.</details>

## Why it matters
Nobody plays this game. You put some cells on a board, press Space, and watch. The rules fit into four lines, and still things appear that nobody put in: patterns that blink, that walk, and even one that builds other patterns. So something can look clever or alive, without anybody having planned it. It's a good thing to remember when you look at a complicated system, or at an AI.

![Groups of green cells at the top, and three small ones that fly away to the bottom right](finished.svg)

In words: at the top there's a "glider gun", 100 generations after the start. It's made of 36 cells. Every 30 generations, a small pattern comes out of it, a glider, and flies off to the bottom right. (The mathematician John Conway invented these rules in 1970. It's called *the Game of Life*.)

## You will be able to
- calculate a whole new board from an old one, without mixing them up
- use `%` to connect the right edge with the left one
- write down rules exactly, and test each border of them

## New words
- **[cellular automaton](../../course0-computerFoundations/GLOSSARY.md#cellular-automaton)**: a board of cells, where each cell looks at its neighbors, and all change at the same time.
- **[wrap-around](../../course0-computerFoundations/GLOSSARY.md#wrap-around)**: what goes out on one side comes in on the other.

## The idea

**1. The rules.** A cell is alive or dead. Count its living neighbors, among the eight around it. Then:

| Now | Living neighbors | Next generation |
|---|---|---|
| alive | 0 or 1 | dies: too lonely |
| alive | 2 or 3 | lives on |
| alive | 4 or more | dies: too crowded |
| dead | exactly 3 | comes to life |
| dead | any other number | stays dead |

![Four examples: 1 neighbor, dies. 2 neighbors, lives on. 4 neighbors, dies. Empty with 3 neighbors, comes to life](rules.svg)

In words: the cell in the middle, with the red border, is the one we ask about. With 1 or 4 neighbors it dies, and with 2 it lives on. The empty one on the right has 3, so something starts to live there.

In Python, "2 or 3" is a trap: `count == 2 or 3` doesn't mean what it says in English. Python reads it as "is `count == 2`? Or is `3`?", and 3 counts as true (5p). So it's always true. Write `count == 2 or count == 3`, or `count in (2, 3)`.

**2. All at the same time.** Every cell looks at the *old* board. If you change the board while you're still counting, the cells further down count some new neighbors and some old ones, and the pattern falls apart. So build a **new** set, and leave the old one alone until you're done. (You know that from L3, there for another reason. New from old, without touching the old, is one of the most useful habits in programming.)

The board here is a set with the places of the living cells. Everything that's not in it is dead. An empty board is `set()`.

**3. A board without an edge.** Here, the right edge is connected to the left one, and the bottom to the top. `%` does that (5d). On a board that's 6 wide:

* the column after 5 would be 6, and `6 % 6` is 0: the first one again
* the column before 0 would be -1, and `-1 % 6` is 5: the last one. (In Python, the result of `%` is never negative here. In some other languages, it is.)

![A board 6 wide and 4 high. The cell (5, 1) at the right edge has three of its neighbors in column 0](wrap.svg)

In words: the cell `(5, 1)` is at the right edge. Three of its neighbors are in column 0, at the other side. So every cell has eight neighbors, and you don't need any of the `if`s from L4. This is called [wrap-around](../../course0-computerFoundations/GLOSSARY.md#wrap-around). Clocks do it, too: four hours after 22 it's 2.

**4. A pattern from a picture.** Nobody wants to type `[(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)]`. It's nicer to draw it:

```python
glider = [".#.",
          "..#",
          "###"]
print(glider[1][2])         # the row 1, and in it the sign 2: a #
```

A text is a row of signs, and `glider[y][x]` finds one of them, as in L5. Your last function goes through all of them and collects the places with a `#`. `left` and `top` say where on the board the pattern should be.

## Demo
**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see how a tiny rule makes a big picture.

```powershell
cd courses\trackL-gamesAndGraphics\L7_life
py demo.py
```

[`demo.py`](demo.py) has a world that's only one row of 32 cells. The rule: a cell lives if *exactly one* of its two neighbors lived. Each line is one generation. Read it, then run it. **You should see:**

```text
next to cell 0: 31 and 1
next to cell 31: 30 and 0
                #
               # #
              #   #
             # # # #
            #       #
           # #     # #
          #   #   #   #
         # # # # # # # #
        #               #
       # #             # #
      #   #           #   #
     # # # #         # # # #
    #       #       #       #
   # #     # #     # #     # #
  #   #   #   #   #   #   #   #
 # # # # # # # # # # # # # # # #
generation 16: 0 alive
```

* It begins with one single cell. Nowhere in the program does it say "triangle".
* In the last line, every free cell has two living neighbors, and every living one has none. So nothing survives.
* `next_row` fills a new set. Change `new = set()` to `new = alive`, and run it again: the picture is gone. (To start over: Discard changes.)

## More examples

Four short ones, and one for paper.

**1. Once around the clock.** `%` with hours:

```python
for hour, later in ((9, 5), (22, 4), (1, -3)):
    print(hour, "o'clock and", later, "hours:", (hour + later) % 24)
```

```text
9 o'clock and 5 hours: 14
22 o'clock and 4 hours: 2
1 o'clock and -3 hours: 22
```

**2. "2 or 3" isn't a question.** Who gets a discount: people with 5 or 10 stamps?

```python
for stamps in (4, 5, 10):
    wrong = bool(stamps == 5 or 10)
    right = stamps in (5, 10)
    print(stamps, "wrong:", wrong, " right:", right)
```

```text
4 wrong: True  right: False
5 wrong: True  right: True
10 wrong: True  right: True
```

With the first way, everybody gets it. If you test only with 5 and 10, you never notice.

**3. Old and new mixed up.** Everybody in a row passes their ball to the right, all at the same time. Three people, and one ball:

```python
def pass_on(row: list[str], target: list) -> list:
    for n in range(len(row)):
        target[n] = row[n - 1]
    return target

start = ["ball", "-", "-"]
print("into a new list:  ", pass_on(start, [None, None, None]))
print("into the same one:", pass_on(start, start))
```

```text
into a new list:   ['-', 'ball', '-']
into the same one: ['-', '-', '-']
```

In the second case, the first person has already given the ball away (and got nothing) before the second one looks. The ball is gone. (`row[0 - 1]` is the last one: that's a wrap-around that lists give you for free.)

**4. Rules, tested at their borders.** A fan in a server room goes on at 30 degrees, and once it's on, it stays on down to 25:

```python
def fan_on(is_on: bool, degrees: int) -> bool:
    if is_on:
        return degrees >= 25
    return degrees >= 30

for is_on in (True, False):
    for degrees in (24, 25, 29, 30):
        print(is_on, degrees, "->", fan_on(is_on, degrees))
```

```text
True 24 -> False
True 25 -> True
True 29 -> True
True 30 -> True
False 24 -> False
False 25 -> False
False 29 -> False
False 30 -> True
```

It's built like the rules of Life: what happens depends on the state now, *and* on a number. A loop in a loop prints the whole table, and then you can read it, line by line.

**5. Now you.** Three living cells in a row: `(1, 1)`, `(2, 1)`, `(3, 1)`. What does the next generation look like?

<details><summary>Answer</summary>

`(2, 0)`, `(2, 1)`, `(2, 2)`: now they stand on top of each other. The two at the ends have only 1 neighbor, and die. The middle one has 2, and lives on. Above and below the middle, a dead cell has exactly 3 neighbors, and comes to life. One generation later, they lie again. That's the "blinker".

</details>

## Your turn
Open [`life.py`](life.py), and write the five functions.

```powershell
py play.py
```

Click: a cell comes to life, or dies. **Space**: run and stop. **S**: one step. **R**: chance. **C**: clear. **1** to **4**: patterns.

| You've written | What you can do then |
|---|---|
| nothing yet | click cells |
| `around`, `count_alive`, `lives_next`, `next_generation` | draw three in a row, and press S |
| `cells_from_picture` | the patterns: 1 has some small ones, 2 a glider, 3 five cells that keep the board busy for more than a thousand generations, 4 the glider gun |

Then go back with `cd ..\..\..`, and check: `py check.py L7`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| everything stays alive, and it only gets more | `count == 2 or 3` | `count in (2, 3)` |
| a row of three doesn't blink, but falls apart | you change the board while you count | build a new `set()` |
| nothing new ever comes to life | you only look at the living cells | dead cells can come to life: go through the whole board |
| a glider breaks at the edge | the `%` is missing | `(x + dx) % width` |
| a single cell stays alive | it counts itself as a neighbor | leave out `(0, 0)` |
| `IndexError` in `cells_from_picture` | `rows[x][y]` | first the row, then the sign: `rows[y][x]` |
| it's slow | that's normal: 2,400 cells with 8 neighbors each | see the challenge |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Work out the first two in your head, before you run anything. Save, then check from the main course folder: `py check.py L7`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does the next generation need a set of its own?

<details><summary>One good answer</summary>All cells change at the same time, so each one has to count the old neighbors. If I write into the old set, the next cell sees some that are already new. Then the result depends on where I start, and the rules don't hold any more.</details>

## Stop point
✅ You've finished the games. Look back: a board, moves, chance, movement and rules, in seven programs that you can show to somebody.

The second half of this track is about pictures: how a computer draws a line, a sphere, and a world that you walk through. It starts with [L8](../L8_pixels/README.md).

## Optional challenge
Most of the board is empty, and still your program looks at every cell. Which cells can be alive in the next generation at all? Only the living ones and their neighbors. Collect those first, and check only them. The result must stay the same. `py check.py L7` tells you if it does. (Not graded extra.)

---
← [L6: bricks](../L6_bricks/README.md) · Next: **[L8: pixels →](../L8_pixels/README.md)**
