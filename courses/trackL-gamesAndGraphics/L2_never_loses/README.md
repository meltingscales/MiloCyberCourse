# L2: An opponent that never loses

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L2: An opponent that never loses**

**Time:** 75–120 min · **Before you start:** [L1: tic-tac-toe](../L1_tic_tac_toe/README.md). Your `tictactoe.py` from there has to be finished, because this lesson uses it.

**Ready?** Can you find the biggest number in a list with a loop, and also remember *where* it was? If not, reread [5j](../../course5-pythonFromZero/5j_for_loops/README.md) (collecting: before, during, after) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L1: in a loop over all winning lines, where does the <code>return None</code> stand, and why?
   <details><summary>Answer</summary>Under the loop. Only when all lines have been looked at do you know that nobody has won.</details>
2. From 5m: a function has three <code>if</code>s with a <code>return</code> in each. The first one is true. What happens with the lines under it?
   <details><summary>Answer</summary>They don't run any more. <code>return</code> ends the function at once.</details>
3. From 5q: two generators, <code>random.Random(7)</code> and <code>random.Random(7)</code>. What can you say about their numbers?
   <details><summary>Answer</summary>They're the same, in the same order, because the seed is the same.</details>

## Why it matters
"What happens if I do this, and the other one answers as well as possible?" Chess programs ask that, and so does somebody who tests how safe a company is. In this lesson, you write a program that asks it for every move until the end of the game. You won't beat it. Nobody can.

![The board after two moves each. In the free squares stands what follows: one says draw, four say you lose](finished.svg)

In words: this is the finished game with its "X-ray" turned on (the V key). In each free square, your program says how the game ends for you, if nobody makes a mistake from then on. You're X, and only one square saves you here.

## You will be able to
- write a function that calls itself, and say why it stops
- let a program try all ways a game can go
- try something out, and leave everything as it was

## New words
- **[recursion](../../course0-computerFoundations/GLOSSARY.md#recursion)**: a function that calls itself, with a smaller problem.
- **[minimax](../../course0-computerFoundations/GLOSSARY.md#minimax)**: in my turn I take the best result, in the other one's turn I expect the worst.

## The idea

**1. Try it, look, take it back.** Can O win with one move? Put an O into a free square, ask `winner`, and take it away again. Then the next free square:

```python
board[square] = "O"
won = winner(board) == "O"
board[square] = " "         # take it back, ALWAYS, whatever the answer was
```

There's only one board, and everybody uses it. If you forget to take the mark away, the game continues with a board full of ghosts. The same goes for a `return` *between* the first and the last line: then the last one never runs. So keep the answer in a variable, clean up, and return after that.

With that, you can already write a decent player: win if you can. Otherwise block. Otherwise, any free square (`rng: random.Random` in the hints is a random generator, as in 5q). It looks one move ahead, and you can beat it with a trap: two lines at the same time, where it can block only one.

**2. A function that calls itself.** To look further, we need something new. Start small:

```python
def count_down(n: int) -> None:
    if n == 0:
        print("Go!")
        return
    print(n)
    count_down(n - 1)

count_down(2)
```

```text
2
1
Go!
```

`count_down(2)` prints 2, and then calls `count_down(1)`. That one prints 1, and calls `count_down(0)`, which prints `Go!` and is finished. Then the others are finished, too. Each call has its own `n`, as in 5m: the names in a function belong to *one* call.

This is called [recursion](../../course0-computerFoundations/GLOSSARY.md#recursion). It always has two halves:

* a case where the function knows the answer **without** another call (here `n == 0`). Without that, it would never end.
* a case where it does a little, and leaves the rest to another call with a **smaller** problem.

(Trying all combinations of a lock works like that: turn the first wheel, and leave the other wheels to somebody else.)

When you write such a function, don't try to follow all calls in your head. Say: "suppose it already works for the smaller problem. What do I do with its answer?"

**3. What's this board worth for me?** Give each end of the game a number: **1** if I win, **0** for a draw, **-1** if I lose. Now the function `value(board, player, me)` says what a board is worth, when `player` is the one whose turn it is:

* Is the game over? Then the answer is clear: 1, -1 or 0. That's the case without another call.
* If not: try each free square, and ask `value` for the board after it. That's a smaller problem, because one more square is taken. Collect the answers.
* Is it **my** turn? I'll choose the best one: `max(answers)`. Is it the **other one's** turn? They'll choose what's worst for me: `min(answers)`.

![A tree of boards. X can play three squares, and O answers. The values -1, 0 and 1 go back up, and X takes the 1](tree.svg)

In words: X can play at the bottom left, in the middle, or on the right. On the left, O has two answers. One of them wins for O, so that square is worth -1: you have to expect the best answer. In the middle, O's best answer leads to a draw, so it's worth 0. On the right, X wins at once: 1. The best of -1, 0 and 1 is 1, so this board is worth 1 for X.

This is called [minimax](../../course0-computerFoundations/GLOSSARY.md#minimax), because min and max take turns.

**4. From the value to a move.** `best_move` is a loop over the free squares: put my mark there, ask `value` (now it's the *other one's* turn), take it back, and remember the square with the best answer. That's 5j's pattern with one more variable: the best value so far, and where it was. Start with a value that's worse than any real one, like -2.

**5. How much work is that?** After your first move, 8 squares are free, and the program looks at about 60,000 boards. That takes a moment. On an empty board it would be more than half a million. For chess, no computer could ever go to the end: the numbers explode. So a chess program stops after some moves, and *estimates* who's better.

## Demo
**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see the same function with a tiny game.

```powershell
cd courses\trackL-gamesAndGraphics\L2_never_loses
py demo.py
```

[`demo.py`](demo.py) plays with matches: two players take 1 or 2 from a heap, in turns. Whoever takes the last one wins. Read it, then run it. **You should see:**

```text
1 matches, my turn: I can win. I take 1
2 matches, my turn: I can win. I take 2
3 matches, my turn: I lose, if the other one plays well
4 matches, my turn: I can win. I take 1
5 matches, my turn: I can win. I take 2
6 matches, my turn: I lose, if the other one plays well
7 matches, my turn: I can win. I take 1
A whole game with 7 matches, both play well:
  Ada takes 1, 6 left
  Ben takes 1, 5 left
  Ada takes 2, 3 left
  Ben takes 1, 2 left
  Ada takes 2, 0 left
  Ada wins
```

* `value` has the three parts from "The idea, part 3": over, try everything, `max` or `min`.
* Nothing has to be taken back here, because `matches - take` makes a new number and leaves the old one alone. Your board is a list, so you do have to clean up.
* Nobody told the program the trick ("leave the other one 3, 6 or 9"). It found it by trying.

## More examples

Recursion needs some practice with small things. Take what you need.

**1. The answer comes back up.** How many digits does a number have? One, plus the digits of the number without its last one:

```python
def digits(n: int) -> int:
    if n < 10:
        return 1
    return 1 + digits(n // 10)

print(digits(7), digits(83), digits(40512))
```

```text
1 2 5
```

`digits(83)` waits for `digits(8)`, gets 1, and gives back 1 + 1. The case that stops is a number with one digit.

**2. A mark that stays.** Here somebody wants to know if a word would fit into a list, and forgets to clean up:

```python
def would_be_full(names: list[str], new: str) -> bool:
    names.append(new)
    full = len(names) > 3
    return full

guests = ["ada", "ben"]
print(would_be_full(guests, "cleo"))
print(would_be_full(guests, "cleo"))
print(guests)
```

```text
False
True
['ada', 'ben', 'cleo', 'cleo']
```

A question should never change the thing that you ask about. The second answer is already wrong. `names.pop()` before the `return` repairs it.

**3. Zero isn't nothing.** A function gives back the number of a free desk, or `None`:

```python
def free_desk(taken: list[int]) -> int | None:
    for desk in range(3):
        if desk not in taken:
            return desk
    return None

desk = free_desk([1, 2])
if desk:
    print("asked with   if desk:             take desk", desk)
if desk is not None:
    print("asked with   if desk is not None: take desk", desk)
```

```text
asked with   if desk is not None: take desk 0
```

Python counts the number 0 as false (5p). The first `if` overlooked desk 0, although it's free. In tic-tac-toe, that's the square at the top left.

**4. Thinking like the other one, at work.** You can protect one of two servers. An attacker sees which one it is, and then attacks the other. The numbers are the damage:

```python
damage = {"protect the shop": [2, 9], "protect the mail server": [6, 1]}
for plan, results in damage.items():
    print(plan, "- worst case:", max(results))
```

```text
protect the shop - worst case: 9
protect the mail server - worst case: 6
```

You choose the plan whose worst case is smallest. Hoping for the attack that costs 2 isn't a plan. It's minimax with one round: you first, then somebody who wants to hurt you.

**5. Now you.** The game with the matches, but now each player may take 1, 2 or 3. It's your turn, and there are 4 matches. Can you win?

<details><summary>Answer</summary>

No, not if the other one plays well. Whatever you take, 3, 2 or 1 are left, and the other one takes them all. You lose with 4, 8, 12 and so on.

</details>

## Your turn
Open [`computer.py`](computer.py). Four functions are missing. It uses `free_squares`, `winner`, `is_draw` and `other` from your L1.

```powershell
py play.py
```

You are X. With **1**, **2** and **3** you choose how well the computer plays, and **N** starts a new game. The one who starts changes each time.

| You've written | Now you can |
|---|---|
| nothing yet | play on level 1: it just picks any free square (that's given) |
| `winning_square` and `quick_move` | play on level 2. Try to beat it with a trap |
| `value` | press **V** after your first move, and see what each square is worth |
| `best_move` | play on level 3, and try to win. (A draw is a success.) |

Then go back with `cd ..\..\..`, and check: `py check.py L2`. The grader plays against your program too, 227 games.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `RecursionError: maximum recursion depth exceeded` | the calls never end | first ask if the game is over, and put a mark on the board before you call `value` |
| `TypeError: '>' not supported between instances of 'NoneType' and 'int'` | `value` gave back nothing on one of its ways | each way through it needs a `return` |
| the board is suddenly full of marks | a mark wasn't taken back | `board[square] = " "` after each try, before any `return` |
| it doesn't block at the top left | 0 counts as "nothing found" | `is not None` |
| level 3 makes silly moves | min and max are mixed up, or it asks for the wrong player's turn | after my move: `value(board, other(me), me)` |
| `min() iterable argument is empty` | the board was full, and nobody noticed the draw | the third `if` in `value` |
| `Not written yet: winner() in tictactoe.py` | L1 isn't finished | go back to [L1](../L1_tic_tac_toe/README.md) |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Work out the first two with paper, before you run anything. Save, then check from the main course folder: `py check.py L2`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does the program take `min` when it's the other one's turn? It could just as well hope for a mistake.

<details><summary>One good answer</summary>If the other one makes a mistake, it only gets better for me. But if I count on it, and it doesn't come, I lose. With the worst case, I know what I get at least.</details>

## Stop point
✅ That was the hardest lesson of the games. Good place to stop. [L3](../L3_crates/README.md) is easier again: walls, crates, and an undo key.

If you want more recursion: [C1c](../../trackC-dataStructures/1c_recursion/README.md) in trackC uses it for folders in folders. And in [C6h](../../trackC-dataStructures/6h_rps_bot/README.md), a program plays rock, paper, scissors, and learns from its opponent.

## Optional challenge
Many boards come up again and again, by different ways. Make a dictionary `known = {}` outside of the function. Its keys are `(tuple(board), player, me)`, because a list can't be a key, but a tuple can. At the start of `value`, look if the answer is already there. At the end, store it. Then measure how long `best_move([" "] * 9, "X")` takes, before and after. (Not graded, but the grader still accepts it.)

---
← [L1: tic-tac-toe](../L1_tic_tac_toe/README.md) · Next: **[L3: crates →](../L3_crates/README.md)**
