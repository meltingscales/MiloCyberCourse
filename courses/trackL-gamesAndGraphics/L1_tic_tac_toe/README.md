# L1: Tic-tac-toe: who has won?

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L1: Tic-tac-toe: who has won?**

**Time:** 45–75 min · **Before you start:** [5w: a calculator with a window](../../course5-pythonFromZero/5w_calculator/README.md), and with it the rest of course5

**Ready?** Can you write a function that gets a list, and gives back how many of its entries are empty texts? If not, reread [5m](../../course5-pythonFromZero/5m_return_values/README.md) and [5j](../../course5-pythonFromZero/5j_for_loops/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5i: a list has three entries, with the indexes 0, 1 and 2. What do you get for the index -1, and what for the index 3?
   <details><summary>Answer</summary>-1 is the last entry. 3 stops the program with an <code>IndexError</code>.</details>
2. From 5g: an account is locked after 5 failed logins. Which three numbers do you try, to test the comparison?
   <details><summary>Answer</summary>4, 5 and 6: one below the border, the border itself, and one above.</details>
3. From 3e: which two questions does a system ask before it lets you do something?
   <details><summary>Answer</summary>Who are you (authentication)? And what may you do (authorization)?</details>

## Why it matters
Every game asks the same few questions, again and again: what's possible now, is this move allowed, and is it over? So does every other program with rules, from a booking system to a bank. In a game, you see at once if you got a rule wrong.

![The finished game: X has the left column, and its three squares are green](finished.svg)

In words: that's what you play at the end of this lesson. The window and the clicks are already there. The rules are missing, and you write them.

## You will be able to
- store a board as a list, and find a square by its number
- check a move before you make it
- describe all lines that win as data, and test them with one loop

## New words
- **[game state](../../course0-computerFoundations/GLOSSARY.md#game-state)**: all the values that say how the game stands right now. Here: the board, and whose turn it is.

## The idea

**1. The board is a list.** Nine squares, nine texts: `"X"`, `"O"`, or a space for a free square. The index is the number of the square:

![Four small boards: the numbers 0 to 8, then a row, a column and a diagonal in green](board.svg)

In words: the first row has the squares 0, 1 and 2, the second row 3, 4 and 5, and the third row 6, 7 and 8. In a column, the numbers go up by 3. In one diagonal they go up by 4, and in the other by 2.

```python
board = ["X", " ", " ",
         " ", "O", " ",
         " ", " ", " "]
print(board[4])         # O, the middle
board[8] = "X"          # X plays at the bottom right
```

That's the whole [game state](../../course0-computerFoundations/GLOSSARY.md#game-state), together with whose turn it is. The window only *shows* the list. It doesn't know any rules.

In `tictactoe.py`, two lines above the functions give a name to a kind of value: `Board = list[str]` and `Line = tuple[int, int, int]`. So `board: Board` is the same [type hint](../../course0-computerFoundations/GLOSSARY.md#type-hint) as `board: list[str]`, only easier to read. And a `Line` is a tuple with three whole numbers in it. The other lessons do this, too: when a hint has a name that you don't know, look for it at the top of the file.

**2. Ask before you act.** Somebody wants to play on a square. Two questions: is there such a square at all, and is it free? The order matters. If you look into `board[9]` first, the program stops. And `board[-1]` doesn't even complain: it's the last square (5i). So check the number first, and only then the square.

This is 3e's second question again: *may* you do that? The click comes from outside, so the program checks it, and doesn't just believe it. In a game on the internet, that check has to be on the server, because players can change their own copy of the game. (trackD is about that: [D2](../../trackD-webSecurity/D2_forms/README.md).)

**3. Lines are data.** You could write eight long `if`s, one for each line that wins. It's shorter to make a list of the lines, and then ask the same question for each:

```python
lines = [(0, 1, 2), (3, 4, 5)]          # two of the eight
for a, b, c in lines:                   # 5o: unpack each tuple into three names
    print(board[a], board[b], board[c])
```

A line is won if all three squares have the same mark. Careful: three *free* squares are also "the same". So a line only counts if its first square isn't free.

And when do you know that nobody has won? Only after *all* lines. So `return None` stands under the loop, not in it.

**4. Over, without a winner.** It's a draw if no square is free **and** nobody has won. The second half is easy to forget: the ninth move can fill the board and win at the same time.

**5. Who calls your functions?** You know `mainloop` from 5v: it waits, and for each click it calls a function. Here it's the same, with one more step in between:

```mermaid
flowchart LR
    M["you click"] --> P["play.py (given)<br>which square is that?"] -->|"is_legal(board, 4)"| R["tictactoe.py (yours)<br>the rules"]
    R -->|"True"| P --> W["the window<br>shows the board"]
```

In words: `play.py` turns the place of the click into the number of a square, and asks your function. If the answer is `True`, it puts the mark there, and asks `winner` and `is_draw`. Your file never opens a window. That's why you can test it without one, and so can the grader.

## Demo
**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see the same questions in a smaller game.

```powershell
cd courses\trackL-gamesAndGraphics\L1_tic_tac_toe
py demo.py
```

[`demo.py`](demo.py) is a game with one row of six squares. Two next to each other win. Read it, then run it. **You should see:**

```text
 | |X| | |     free: [0, 1, 3, 4, 5]    winner: None
 | |X|O| |     free: [0, 1, 4, 5]    winner: None
X| |X|O| |     free: [1, 4, 5]    winner: None
X| |X|O| |O    free: [1, 4]    winner: None
X|X|X|O| |O    free: [4]    winner: X
The pairs: [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]
Two free squares next to each other: None
```

* `all_pairs` calculates the pairs in a loop. There are five, and not six: the last square has no neighbor on its right.
* `winner` stops at the first pair that's won. If the loop ends without a `return`, the answer is `None`.
* The last line is the test for the trap in part 3. Take `row[a] != " " and` out, and run it again. (To start over: Discard changes.)

## More examples

Three small cases, and one for you. Skip them if you want to start.

**1. From a number to row and column.** Sometimes you need it the other way round, for example to draw the board. `//` and `%` do it (5d):

```python
for square in (0, 5, 7):
    print(square, "is in row", square // 3, "and column", square % 3)
```

```text
0 is in row 0 and column 0
5 is in row 1 and column 2
7 is in row 2 and column 1
```

`play.py` uses exactly this to find out where to paint.

**2. The `return` that comes too early.** This function should find out if a mark is anywhere in a row:

```python
def has_mark(row: list[str], mark: str) -> bool:
    for square in row:
        if square == mark:
            return True
        return False

print(has_mark(["X", " ", " "], "X"))
print(has_mark([" ", " ", "X"], "X"))
```

```text
True
False
```

The second answer is wrong. `return False` is *in* the loop, so the function gives up after the first square. "Nobody" is something you can only say at the end.

**3. The same check at work.** A parking garage has 40 places, with the numbers 0 to 39. A message from the gate wants to open one:

```python
taken = [False] * 40
taken[7] = True

def may_park(place: int) -> bool:
    if place < 0 or place > 39:
        return False
    return not taken[place]

for place in (6, 7, 40, -1):
    print(place, may_park(place))
```

```text
6 True
7 False
40 False
-1 False
```

Without the first `if`, 40 would stop the whole program, and with -1 a car would be sent to place 39.

**4. Now you.** A board with 4 x 4 squares has the numbers 0 to 15. Which squares are in the second column? And which are in the diagonal from the top left to the bottom right?

<details><summary>Answer</summary>

The second column: 1, 5, 9, 13. It goes up by 4 now, because each row has 4 squares. The diagonal: 0, 5, 10, 15, always one row down (4) and one to the right (1).

</details>

## Your turn
Open [`tictactoe.py`](tictactoe.py). Five functions are missing. What each one gets and gives back stands in it. Write them in this order, and look at the game after each one:

```powershell
py play.py
```

| You've written | What the game does then |
|---|---|
| nothing yet | the window opens, and the line at the bottom says `Not written yet: free_squares() ...` |
| `free_squares` | a small dot in each free square |
| `is_legal` | you can play, but nobody ever wins. After each click, the line says that `winner` is missing |
| `all_lines` and `winner` | three in a line turn green |
| `is_draw` | a full board is a draw. Finished! |

`play.py` reads your file only when it starts. So after a change, save, close the window, and start it again. Whatever goes wrong in your functions, the window tells you in one line which function it was, and which line. It works with VS Code's ▶ too, if `play.py` is the open file.

Then go back with `cd ..\..\..`, and check: `py check.py L1`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `Not written yet: winner() in tictactoe.py, line ...` | that function still has its `raise NotImplementedError` | write it, and delete that line |
| ` has won!` after the first click, without a name | three free squares count as a win | part 3: the first square of the line must not be free |
| only the first line is ever found | `return None` is in the loop | move it to the left, under the loop |
| `IndexError: list index out of range` | you asked for a square that isn't there | check the number before you look into the list |
| nothing changes, although you've repaired it | the old window is still open, or the file isn't saved (a dot next to its name) | save, close the window, start again |
| `can't open file '...play.py'` | the terminal is in another folder | `cd` into this lesson's folder |
| `No module named 'tkinter'` | on some Linux systems it's a package of its own | `sudo apt install python3-tk`. On Windows it's part of Python |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Work out the first two in your head, before you run anything. Save, then check from the main course folder: `py check.py L1`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does the game ask `is_legal` for every click? The players can see which squares are free.

<details><summary>One good answer</summary>Because people click on the wrong square, and because a program shouldn't trust what comes from outside. Without the check, somebody could overwrite the other one's mark. Rules belong in one place that's always asked.</details>

## Stop point
✅ Good place to stop. Next is [L2](../L2_never_loses/README.md), where your program learns to play. It's the hardest lesson of the games, and nothing after it needs it. You can also go on with [L3: crates](../L3_crates/README.md), and come back to L2 later.

## Optional challenge
Change `all_lines` so that the two diagonals don't count any more, and play a few rounds. Who has an advantage now? Then change it back, or the grader complains. (Not graded.)

---
← [trackL](../README.md) · Next: **[L2: an opponent that never loses →](../L2_never_loses/README.md)**
