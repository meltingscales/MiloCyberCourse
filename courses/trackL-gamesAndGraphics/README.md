# trackL-gamesAndGraphics: write the rules, then play

[README](../../README.md) › [Courses](../README.md) › **trackL**

> **Later track** (see the [course list](../README.md)). It's optional, and you can start it once you've finished course5-pythonFromZero. It's here because it's fun.

How does a game know that you've won? How does a ball bounce? How does a computer draw a world that you can walk through, on a flat screen? In this track, you write exactly those parts. The window, the keys and the colors are there already. What's missing are a few small functions in each lesson, between 3 and 15 lines long. When they're right, the game runs, and you play it.

<img src="L1_tic_tac_toe/finished.svg" width="28%" alt="The board of tic-tac-toe, with three green squares"> <img src="L5_falling_blocks/finished.svg" width="23%" alt="Falling blocks"> <img src="L6_bricks/finished.svg" width="34%" alt="Bricks, ball and paddle">

In words: three of the games from the first half. All pictures in these lessons come from the finished games.

## What you need first

| | Why |
|---|---|
| [course5](../course5-pythonFromZero/README.md) (Python) | functions, lists, dictionaries, sets, loops. **You won't need classes** |
| nothing else | no extra packages. The mathematics (an angle, a bit of space) is explained where you need it |

**Total time:** about 10–16 hours for the games, over many sessions. The graphics are 13–22 hours more, the project 4–8, and the assessment about 2.

## The lessons

```mermaid
flowchart LR
    A["L1<br>who has won?"] --> C["L3, L4<br>movement and<br>neighbors"] --> D["L5, L6, L7<br>real-time games<br>and patterns"]
    A -.-> B["L2<br>never loses<br>(the hardest)"]
    P["L8, L9<br>pixels and textures"] --> Q["L10, L11, L12<br>cubes and a planet"] --> R["L13, L14, L15<br>a maze in 3D"]
    D --> J["L18, L19, L20<br>jump, backpack,<br>saved game"] --> M["L16<br>MiloCraft"]
    R --> H["L21, L22<br>hills and digging"] --> M
    J --> H
    M --> Z["L17<br>assessment"]
```

In words: there are two halves. L1 to L7 and L18 to L20 are games, and L8 to L15 are about drawing. L21 and L22 bring them together, and L16 is the project at the end. L18 to L22 were added later. That's why their numbers are higher, although they come before L16. Each of them is a small part of the project, so don't skip them if you want to do L16. The assessment doesn't ask for them. Each half starts from course5, so if you'd rather begin with pictures, start with L8. L2 can wait: nothing after it needs it.

**The games**

| # | Lesson | What you learn | Time |
|---|---|---|---|
| L1 | [Tic-tac-toe: who has won?](L1_tic_tac_toe/README.md) | the state of a game as a list, and rules as data | 45–75 min |
| L2 | [An opponent that never loses](L2_never_loses/README.md) | a function that calls itself, and looks ahead | 75–120 min |
| L3 | [Crates: movement, walls and undo](L3_crates/README.md) | directions, looking ahead one step, copies | 45–75 min |
| L4 | [Mines: neighbors, edges, and an area that opens](L4_mines/README.md) | a loop in a loop, borders, a to-do list | 60–90 min |
| L5 | [Falling blocks: turn, fit, and clear the row](L5_falling_blocks/README.md) | tables, and turning a shape | 75–120 min |
| L6 | [Bricks: speed, bouncing, and angles](L6_bricks/README.md) | speed times time, overlapping boxes, sine and cosine | 75–120 min |
| L7 | [Life: four rules that make machines](L7_life/README.md) | new from old, and a board without an edge | 45–75 min |
| L18 | [Jump: gravity and solid ground](L18_jump/README.md) | falling, landing, and which cells a body touches | 60–90 min |
| L19 | [Backpack: slots, limits, all or nothing](L19_backpack/README.md) | lists in a list, a real copy, a function that goes into a function | 60–90 min |
| L20 | [A saved game that you can't trust](L20_save_file/README.md) | raise your own errors, take a line apart, compare two dictionaries | 60–90 min |

**The graphics**

| # | Lesson | What you learn | Time |
|---|---|---|---|
| L8 | [Pixels](L8_pixels/README.md) | a picture as numbers, and a picture file that you write yourself | 75–120 min |
| L9 | [Textures](L9_textures/README.md) | putting a picture onto a surface | 60–100 min |
| L10 | [A cube of lines](L10_wire_cube/README.md) | points in space, turning them, and perspective | 75–120 min |
| L11 | [A cube with textures](L11_textured_cube/README.md) | filling a triangle | 90–150 min |
| L12 | [A planet](L12_planet/README.md) | a ray that meets a ball, and light | 75–120 min |
| L13 | [A maze in 3D, part 1](L13_maze_rays/README.md) | the method of *Wolfenstein 3D*: one ray for each column | 90–150 min |
| L14 | [A maze in 3D, part 2](L14_maze_textures/README.md) | walls with pictures, and walking along them | 90–150 min |
| L15 | [What *DOOM* did differently](L15_doom/README.md) | sorting a world, so that near things cover far ones | 90–150 min |
| L21 | [Hills from one number](L21_hills/README.md) | a seed, what lies between two numbers, a world as a dictionary | 60–90 min |
| L22 | [Digger: which block do you mean?](L22_digger/README.md) | aim, dig and build, and the first step to three directions | 75–120 min |
| L16 | [Project: **MiloCraft**, a small world of blocks](L16_milocraft/README.md) | everything together: walk, dig, build, collect, save | 4–8 h |
| L17 | [The assessment](L17_assessment/README.md) | two small games that you haven't seen, and 18 questions, in two versions | 90–150 min |

## How to work on the games

Every game lesson has the same files:

| File | What it is |
|---|---|
| `demo.py` | a finished little program with the same idea, for the Demo |
| a file with the rules, like `tictactoe.py` | **yours**: a few functions with `FILLMEIN` |
| `play.py` | the game: it opens the window, and uses your functions. Nothing to fill in |
| `quiz.txt` | the quick quiz |

1. Go into the lesson's folder, and start the game. That works from the first minute, also when nothing is written yet:
   ```powershell
   cd courses\trackL-gamesAndGraphics\L1_tic_tac_toe
   py play.py
   ```
2. The line at the bottom of the window says which function is missing, or where an error is.
3. Write that function, save, **close the window**, and start it again. (Python reads your file only at the start.)
4. When you like what you see, go back to the main course folder, and check:
   ```powershell
   cd ..\..\..
   py check.py L1
   ```

You can also ask the grader before everything is finished. It tests each function by itself.

`arcade.py` in this folder is the workbench: it makes the window, and catches your errors, so that a mistake doesn't close the game. You don't have to read it. If you want to know how `play.py` works, though, go ahead: it's normal Python, and after course5 you can follow most of it. (`class` is the one new word in there: it keeps the data of the game and its functions together.)

**Something isn't right?** `No module named 'tkinter'` means that the part of Python that makes windows is missing. On Windows, it comes with Python. In Ubuntu (also in WSL), it's `sudo apt install python3-tk`. The lessons were made for Windows, so play there, and not in WSL.

## How to work on the graphics

It's the same: a file with a few functions for you, `demo.py`, `play.py` and `quiz.txt`. Some things are different:

* **Go in order.** A later lesson uses your functions from earlier ones. The maze in L14, for example, needs your files from L8, L9 and L13.
* **P** saves what you see as `picture.png` in the lesson's folder, and **Esc** closes the window.
* `py play.py --picture` makes the picture without opening a window.
* L21 and L22 are games again, so they work like L1 to L7, with `arcade.py`.
* The workbench is `canvas.py`. It shows 160 x 100 pixels, each of them four times as wide and high. The pictures for the walls are in `textures`, and you can paint your own.

## Your own games

After L7, you know everything for a game of your own. Some ideas, from small to big: Connect Four (L1 with other lines), a memory game, a maze with keys (L3), Pong for two (L6 with two paddles). Copy the folder of the lesson that's most like it, to a place outside of the course, and change it. `arcade.py` has to be one folder above it.

Two more games are elsewhere in the course: [Snake](../trackC-dataStructures/6g_snake/README.md) and [a bot that plays rock, paper, scissors](../trackC-dataStructures/6h_rps_bot/README.md) in trackC.

## Connects to

* [0b (files)](../course0-computerFoundations/0b_files_and_extensions/README.md): a header says what a file really is. In L8, you write one.
* [E1 (the clock)](../trackE-crypto/E1_clock/README.md): the remainder `%` repeats a texture without an end.
* [5u](../course5-pythonFromZero/5u_slots/README.md) and [5v](../course5-pythonFromZero/5v_yesno_gui/README.md): chance from outside, and windows that call your functions. Every game here uses both.
* [3e (who are you?)](../course3-securityFoundations/3e_who_are_you/README.md) and [D2 (forms)](../trackD-webSecurity/D2_forms/README.md): a move is a request. Check it, and don't trust it.
* [C1c (recursion)](../trackC-dataStructures/1c_recursion/README.md): L2's idea, with folders in folders.
* [2c (networks)](../course2-networks/2c_same_network/README.md): L4's flood is how a break-in spreads, and why networks have walls.
* [3i (backups)](../course3-securityFoundations/3i_patches_and_backups/README.md): L3's undo is a history of copies.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
