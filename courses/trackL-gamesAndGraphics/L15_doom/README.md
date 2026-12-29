# L15: What DOOM did differently

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L15: What DOOM did differently**

**Time:** 90–150 min · **Before you start:** [L14: A maze in 3D, part 2](../L14_maze_textures/README.md)

**Ready?** Can you say on which side of a line a point is, with `edge` from L11? If not, reread part 2 of [L11](../L11_textured_cube/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L14: how did you decide if a crystal is in front of a wall?
   <details><summary>Answer</summary>In each column of the screen, compare how far ahead the crystal is with how far ahead the wall is. The nearer one is painted.</details>
2. From L11: <code>edge(a, b, p)</code> gives a number below 0. What do you know about p?
   <details><summary>Answer</summary>It's on the left of the line, when you walk from a to b (on a screen or map where y grows downwards).</details>
3. From 5s: how do you attack a task that's too big for one function?
   <details><summary>Answer</summary>Split it into small steps with one job each. Write one, test it, and only then write the next one.</details>

## Why it matters
In December 1993, *DOOM* came out, and suddenly there were rooms of any shape, slanted walls, stairs and windows. The rays of L13 can't do that well: they live on a grid. DOOM's idea was to sort the walls *before* the game starts, so cleverly that it's right from **every** place where you could ever stand. The sorting is called a BSP tree. It's one of the nicest ideas in computer graphics, and you write it in four short functions.

![A place with stone blocks and a wooden crate that stand at odd angles, and a small map of it](scene.png)

In words: none of these walls has to fit to a grid. On the map, the outer wall is nearly round, and the blocks in it are turned any way you like.

## You will be able to
- say why it matters in which order you paint
- cut a wall in two, exactly on a line
- sort walls once, and use that from any place

## New words
- **[painter's algorithm](../../course0-computerFoundations/GLOSSARY.md#painters-algorithm)**: paint what's far first, and what's near over it.
- **[BSP tree](../../course0-computerFoundations/GLOSSARY.md#bsp-tree)**: a tree in which each wall divides the rest into "in front of me" and "behind me".

## The idea

**1. What rays on a grid can't do.** The maze of L13 has square blocks, and that's what makes it fast: the next line is always at a whole number. A wall that stands at an angle has no such lines. You'd have to test each ray against each wall of the whole map. DOOM's levels have hundreds of them, and the computers of 1993 had no time for that.

**2. Paint what's far first.** So forget the rays. Take the walls one after the other, and put each one on the screen with `project` from L10. But what if two of them overlap? A painter has a simple answer: first the mountains, then the house, then the tree in front of it. What's near covers what's far, all by itself.

![Two pictures of the same place. On the left, walls that are behind others are painted over them. On the right, the order is right](order.png)

In words: on the left, the walls were painted as they come in the list, not sorted at all. You look right *into* the wooden crate, and a stone block is in front of it, although it stands far behind. On the right, the far ones came first.

And how do you sort by distance? It's harder than it sounds. A long wall has a near end and a far end, and with two such walls it isn't clear which one is "nearer". And you'd have to sort again for each picture.

**3. One wall cuts the world in two.** Here comes the idea. Make a wall longer in your mind, in both directions, without an end. Now every other thing is on one side of this line or on the other:

![Walls from above. The line of wall A divides the map. B is in front of it, D behind, and C is cut into C1 and C2](cut.svg)

In words: you're in front of wall A. Everything behind A's line can never hide something that's in front of it. So without knowing a single distance, you know: first D and C1, then A itself, then B and C2.
If you stood behind A, it would be exactly the other way round.

Which side is the front? We agree on this: walk along the wall from its start to its end, and the front is on your **right**. The number from `edge` in L11 tells you: above 0 is right, so in front. The function `side` is `edge` once more, with one addition: tiny rounding errors count as exactly 0.

**4. A wall that's on both sides gets cut.** C crosses the line. So cut it there, into two walls, and each half has a clear side. Where exactly? Its two ends have the numbers s and e from `side`. They say how far each end is from the line, with different signs. Say, s = 3 and e = -7. On the way from start to end, the number falls by 10 in all, from 3 to -7. After 3 of these 10, it's 0, and that's the line. So the cut is at 3/10 of the way: `s / (s - e)`. (Minus a minus is plus: 3 - -7 = 10.)

**5. Do it again on each side: the tree.** In front of A, there are several walls again. So take the first of them, and let *it* cut that half in two. And so on, until nothing is left.

A function that solves its task by calling *itself* for a smaller piece is called **recursive**. It sounds like a snake that bites its own tail, but it works, if two things are right:
* there's a case that needs no further call. Here: an empty list gives `None`.
* each call gets *less* to do than the one before. Here: the wall that cuts isn't handed on.

While you write such a function, don't try to follow all the calls in your head. Trust that it does its job for the smaller list. Then only one line is left to think about. ([C1c](../../trackC-dataStructures/1c_recursion/README.md) has a whole lesson about it, and in [L2](../L2_never_loses/README.md) a function that calls itself finds the best move.)

```mermaid
flowchart TD
    A["A"] -->|"in front"| B["B"]
    A -->|"behind"| D["D"]
    B -->|"in front"| C2["C2"]
    B -->|"behind"| N1["None"]
    D -->|"in front"| C1["C1"]
    D -->|"behind"| N2["None"]
```

In words: A is at the top. In front of it are B and C2, and behind it D and C1. Below that, each wall has its own two sides. (Here, B's front looks towards C2, and D's front towards C1.) Each knot is a dictionary: `{"wall": ..., "front": ..., "back": ...}`.

This is a lot of work, but the walls never move. So the tree is built **once**, before the game starts. When you walk, only your eye moves.

**6. Walk through the tree.** Now you stand somewhere. Begin at the top, and ask at each wall: on which side am I? Then take the side where you're **not** first, then the wall, and then your own side. In both sides, do the same again: it's recursion once more. Out comes a list from far to near, and it's right from every place on the map. The tree stays the same, only your answers change.

**7. What DOOM really did.** Yours is the idea, and here are the differences, to be honest:
* DOOM goes through the tree the other way round, from **near to far**, and remembers which columns of the screen are already full. When all are full, it stops. So it never paints a wall that you don't see. That's faster, but it needs more bookkeeping.
* Its tree is calculated by a separate program when a level is made, and is stored in the level file.
* Its floors have different heights, and walls can have a gap at the top or the bottom, for windows and stairs. But there's never a room *above* another room. The map is still flat, just like yours.

The BSP tree is older than the game. Three researchers published it in 1980, when nobody could play with it yet. Reading old papers can pay off.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see that the order decides, and a tree that gives the right order for two different places.

```powershell
cd courses\trackL-gamesAndGraphics\L15_doom
py demo.py
```

Read [`demo.py`](demo.py), then run it. **You should see:**

```text
a, then b, then c:  .aaaabbbcccbbb..
c, then b, then a:  .aaaaaaaaabbbb..
You stand at 60. The side where you are not comes first:
      20
  50
          95
      80
          70
You stand at 10. The side where you are not comes first:
          95
      80
          70
  50
      20
```

In both cases, the last line is a door next to you. The street has only one direction, so nothing needs to be cut. Now add a third place, 75, to the loop `for you in (60, 10)`. Which order do you expect? (To start over: Discard changes.)

## More examples

Skip them if you want to start.

**1. A function that calls itself, as small as possible.** How many files are in a folder with folders in it?

```python
desk = ["letter", ["photo 1", "photo 2", ["old photo"]], "bill"]

def count(folder: list) -> int:
    files = 0
    for thing in folder:
        if isinstance(thing, list):
            files = files + count(thing)
        else:
            files = files + 1
    return files

print(count(desk))
```

```text
5
```

`isinstance(thing, list)` asks: is this a list? For the inner folder, `count` does the same job again, with less in it. When there's no folder inside, there's no further call.

**2. Where does it cross zero?** It's 8 degrees at noon, and -4 at six in the evening. If it falls evenly, when does it begin to freeze?

```python
s, e = 8, -4
part = s / (s - e)
print(f"after {part:.3f} of the way, that's {part * 6:.0f} hours after noon")
```

```text
after 0.667 of the way, that's 4 hours after noon
```

It's the same formula as for the cut. You don't need to know where the line is, only how far each end is from it.

**3. Sorting by the middle goes wrong.** A long wall goes from 1 m to 21 m away from you. A box stands right in front of its far end, 15 m away:

```python
things = [("long wall", (1 + 21) / 2), ("box", 15)]
things.sort(key=lambda thing: thing[1], reverse=True)
print([name for name, middle in things])
```

```text
['box', 'long wall']
```

The box is painted first, because the wall's *middle* is nearer to you. Then the wall is painted over the box, although the box stands in front of it. (`key=lambda ...` tells `sort` which number to sort by.) A single distance per wall isn't enough. The question "on which side?" always is.

**4. Now you.** A wall goes from (0, 0) to (0, 10), so straight down the map. Is (3, 5) in front of it or behind it?

<details><summary>Answer</summary>

<b>Behind.</b> If you walk down the map, your right hand is on the left side of the paper. The formula says the same: 0 * 5 - 10 * 3 = -30, below 0.

</details>

## Your turn

Write the four functions in [`bsp.py`](bsp.py). The exact rules are under each `def`.

1. `side(wall, point)`: `edge` from L11, with exactly 0 for tiny numbers.
2. `split(wall, cutter)`: three cases. Do the two easy ones first.
3. `build(walls)`: the empty list first. Then split all the others with the first wall, and collect the two sides. At the end, one `return` with a dictionary, in which `build` stands twice.
4. `far_to_near(tree, eye)`: `None` first. Then ask for both sides, and put three lists together in the right order: `back + [wall] + front`, or the other way round.

Draw three walls on paper, and go through `build` with a pencil once. That's the best ten minutes that you can spend on this lesson.

Check from the main course folder: `py check.py L15`.

**Then walk.** In this folder: `py play.py`. The arrows walk and turn, A and D step to the side, and M shows the map. The later a wall is painted, the lighter it is there: walk around, and watch how the order changes. And press **O**: now the walls are painted as they come in the list, without your tree. That's what your four functions are good for.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `the function calls itself without an end` | nothing stops the recursion, or the list doesn't get shorter | `if not walls: return None`, and only go through `walls[1:]` |
| some walls are always painted over the wrong ones | front and back are swapped in one place | above 0 is in front, in `side` *and* in `split` |
| walls are missing | an order without the wall itself, or a lost half | the list of a tree has every wall and every part once |
| a wall looks at the wrong side after a cut | one half runs backwards | (start, cut) and (cut, end), in this order |
| hundreds of tiny walls | walls that only touch the line get cut, too | an end with the number 0 fits to both sides |
| `Not written yet: the function pick` | this window uses your files from L8, L9 and L14 | finish those first |
| `can't open file '...play.py'` | the terminal is in another folder | `cd courses\trackL-gamesAndGraphics\L15_doom` |

If you've been at this for more than 300 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py L15`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How can walls be sorted once, and the order still be right wherever you stand?

<details><summary>One good answer</summary>The tree doesn't store an order. It stores for each wall what's in front of it and what's behind it, and that never changes. When you stand somewhere, you go through the tree and ask at each wall on which side you are. What's on the other side gets painted first. So the same tree gives a different order for each place.</details>

## Stop point
✅ You've built a 3D world, from a single pixel up to the idea behind a famous game. Take a picture with P, and show it to somebody. Next comes the project, [L16: MiloCraft](../L16_milocraft/README.md). It needs [L6](../L6_bricks/README.md), too.

## Optional challenge
Build a level of your own: in `play.py`, look for the calls of `ring`. Each one is a list of corners. For the outer wall, the front has to be inside, and for a block it has to be outside, so the corners run the other way round. (Not graded.)

---
← [L14: A maze in 3D, part 2](../L14_maze_textures/README.md) · Next: **[L16: MiloCraft, a small world of blocks →](../L16_milocraft/README.md)**
