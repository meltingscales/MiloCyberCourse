# L17: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L17: the assessment**

**Time:** 90–150 min, in one or two sessions · **Before you start:** the lessons [L1](../L1_tic_tac_toe/README.md) to [L15](../L15_doom/README.md), and ideally a day or more after the last one. You don't need L2 (it's optional) or L16

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L15: why does the painter begin with the things that are far away?
   <details><summary>Answer</summary>What's painted later covers what was there before. So near things end up in front of far ones.</details>
2. From L12: how do you find out how bright a place on the planet is?
   <details><summary>Answer</summary>With the dot product of two arrows of length 1: the one straight up from the ground, and the one to the sun. The more they agree, the brighter it is.</details>
3. From L4: which two things does a function need to open a whole area?
   <details><summary>Answer</summary>A to-do list with the cells that it still has to visit, and a memory of the ones that it knows already. Without the second one, it never ends.</details>

## Why it matters
In each lesson, the page told you which idea you need. Here is a game that no page explains. You read its rules, and you find out yourself which of your ideas fit. That's also how you'll make games of your own.

## You will be able to
- turn the rules of a new game into small functions
- write a piece of its drawing: a mix of two values, and a place in a picture or a ray
- know which lessons to look at again

## How it works

There are three parts: the rules of a small game (five functions), two functions for its drawing, and 18 questions about L1 and L3 to L15. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

**The rules**
* Try it without the lessons first. Looking something up is fine afterwards; that's what people do at work.
* All functions are short, between 1 and 15 lines. You've met each idea before, but not in this game.

**Two versions.** Do the files in **`a_bubbles`** and `quiz_a.txt`. If something doesn't work out, reread the lessons the grader names, and take the **`b`** version of that part, a day later if you can: another game, same ideas.
Each part counts as passed when either version is right, so you never have to do both. (But the second game is fun, too.)

```mermaid
flowchart LR
    A["version A"] --> Q{"right?"}
    Q -->|"yes"| D["part passed"]
    Q -->|"no"| R["reread the lessons<br>the grader names"] --> V["fix A, or do<br>version B"] --> Q
```

In words: do version A. If a part isn't right, reread the lessons that the grader names, then fix it or do version B of that part.

**Version A is Bubbles.** Click on bubbles of the same color that hang together, and they pop. What was above falls down.

![The game Bubbles: red, blue and yellow bubbles, with most of them gone. Behind them hangs a picture of a beach with a palm tree](finished_a.svg)

In words: about two thirds of the bubbles are gone. Where the bubbles are gone, you see a part of the picture behind them. The bar at the bottom goes from red to green, and it grows with each click.

**Version B is Trails.** You and the computer drive over a field, and each of you leaves a trail behind. Whoever crashes into a trail or into the edge has lost.

![The game Trails: a yellow and a blue trail with corners on a dark field. In front of each driver, a strip of light goes to the edge](finished_b.svg)

In words: you are yellow, and the computer is blue. Each driver has a headlight, and it shines until something is in the way.

## Your turn

| | Version A: Bubbles | Version B: Trails (for a retake) |
|---|---|---|
| **1. The rules** | [`a_bubbles/bubbles.py`](a_bubbles/bubbles.py) | [`b_trails/trails.py`](b_trails/trails.py) |
| **2. The drawing** | [`a_bubbles/paint.py`](a_bubbles/paint.py) | [`b_trails/paint.py`](b_trails/paint.py) |
| **3. The questions** | [`quiz_a.txt`](quiz_a.txt) | [`quiz_b.txt`](quiz_b.txt) |

The full task is at the top of each file and in the text of each function. Write the functions from top to bottom, because the later ones can use the earlier ones. The game starts from the first minute, and the line under the picture names a function that is missing:

```powershell
cd courses\trackL-gamesAndGraphics\L17_assessment\a_bubbles
py play.py
```

The bubbles pop as soon as `pop` works. They look round, and the picture and the bar appear, when `paint.py` is written.

Then go back with `cd ..\..\..\..`, and check: `py check.py L17`. The grader tries your functions one after the other, on many boards, and shows you the first one that isn't right, with an example. So you can also check when only half is written.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "I don't know how to begin" | the function looks like something new, but it isn't | say in a sentence what it does. Which game had something like that? |
| `it didn't end after 10 seconds` | your to-do list never gets empty | remember which places you've found, and never add one of them again |
| `IndexError: list index out of range` | you looked at a place that isn't on the board | ask first if it's on the board, and only then what's there |
| `the function changed what it was given` | you work on the old list, and not on a new one | build a new list, and leave the old one alone |
| one column or row too far | `<=` where `<` belongs, or width and height mixed up | draw a board that is 3 wide and 2 high, and go through it by hand |
| the grader names lessons | that part isn't right yet | reread their "The idea", then try again |
| the `b` files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

If you've been at this for more than 300 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Somebody wants to write a game, and asks you: why do you keep the rules and the drawing in two different files?

<details><summary>One good answer</summary>The rules only know numbers and lists. So you can test them without a window, on hundreds of boards, and a test finds a mistake faster than playing does. The drawing only looks at the state, and never changes it. So you can make the game prettier without breaking a rule, and even put the same rules under another drawing, for example in 3D.</details>

## Stop point
🎉 **That's the assessment of the games and graphics track.** Let your mentor play your game, and explain one of your functions while they play.

## Optional challenge
Make the game harder, or yours. In Bubbles, let the columns move together when one is empty, or paint your own picture in `play.py`. In Trails, the computer always takes the way with the most room. Where does that make it easy to beat? Find a better question for it. (Not graded.)

---

← [L15: What DOOM did differently](../L15_doom/README.md) · Back to **[the track's page](../README.md)**
