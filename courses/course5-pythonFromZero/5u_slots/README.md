# 5u: Milestone: the slot machine

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5u: milestone: the slot machine**

**Time:** 60–100 min · **Before you start:** [5t: Debugging a small program](../5t_debugging/README.md)

**Ready?** Can you pick something by chance with a generator, and count different things with a set? If not, look at [5q](../5q_modules/README.md) and [5o](../5o_tuples_sets/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5q: what does a seed do?
   <details><summary>Answer</summary>It's the start value for random numbers. The same seed gives the same numbers again.</details>
2. From 5o: what does <code>set(["x", "y", "x"])</code> have in it?
   <details><summary>Answer</summary>x and y, each only once.</details>
3. From 1f: what is PATH?
   <details><summary>Answer</summary>An environment variable: a list of folders in which the shell looks for programs.</details>

## Why it matters
This is your first program that somebody else could *want* to run. Most of it is written for you, as in a real job: you read somebody else's code, and add the missing parts. And you'll see how a casino really works. (Not in your favour, usually.)

## You will be able to
- read a longer program, and add functions to it
- test something that depends on chance
- finish a game that you can play

## New words
- **[environment variable](../../course0-computerFoundations/GLOSSARY.md#environment-variable)**: a named value that programs can read, like PATH.

## The idea
**1. The rules are a table.** Three reels show a symbol each. Read the table from the top, and take the first line that fits:

| The reels | You win | With a bet of 3 |
|---|---|---|
| three times SEVEN | 50 times the bet | 150 |
| three times another symbol | 10 times the bet | 30 |
| exactly two the same | 2 times the bet | 6 |
| all different | nothing | 0 |

You could compare each reel with each other one. There's a shorter way: how many *different* symbols are there? `len(set(reels))` tells you (5o).

**2. Testing chance.** How do you test a game that's different each time? With a seed (5q). `spin` doesn't use `random` directly. It gets the generator as a parameter, `rng`. The game gives it a new one, and a test gives it one with a fixed seed.

You can do that too. The program looks for an [environment variable](../../course0-computerFoundations/GLOSSARY.md#environment-variable) with `os.environ.get("SLOTS_SEED")`. `os.environ` works like a dictionary. In PowerShell:

```powershell
$env:SLOTS_SEED = "7"
py slots.py
$env:SLOTS_SEED = ""
```

With the first line, all the spins come in the same order each time. If something goes wrong in the fourth round, you can see it again, as often as you need. The last line turns the chance back on. (On Linux and Mac, it's one line: `SLOTS_SEED=7 python3 slots.py`.)

**3. Read `main`, which is done.** This is what a round looks like:

```mermaid
flowchart TD
    A["ask for a bet"] -->|"q"| Z["print the final balance"]
    A --> B{"parse_bet:<br>is it valid?"}
    B -->|"None"| I["Invalid bet"] -->|"continue"| A
    B -->|"yes"| S["take the bet, <b>spin</b>, <b>payout</b>,<br>add what was won"] --> M{"any coins left?"}
    M -->|"yes"| A
    M -->|"no"| O["Out of money!"] --> Z
```

In words: the loop asks for a bet. If it's no good, the next round starts at once. Otherwise the bet is taken, the reels are spun, and the prize is added. It ends when you type q, or have nothing left.

A few things in it are new:

* `continue` skips the rest of this round, and goes on with the next one. (`break` ends the whole loop.)
* `balance -= bet` is short for `balance = balance - bet`.
* `" | ".join(reels)` makes one text from a list, with ` | ` between the parts. It's the opposite of `split`.
* `"yes" if n > 5 else "no"` is an `if` in one line: it's the first value when the condition is true, and otherwise the second. A 0 counts as false (5p).
* `EOFError` happens when `input` can't get anything more, for example because the grader has stopped typing.
* `rng: random.Random` in the first line of `spin`: a generator goes in (5q).

## Demo
There's no `demo.py` here, because the finished part is `main`. This is a real game with a finished version, started with the seed 11. The player typed `10`, `lots`, `5` and `q`:

```text
Welcome to the slots! You have 100 coins. Type q to quit.
Bet (1-100): 10
STAR | SEVEN | STAR -> won 20 (balance 110)
Bet (1-110): lots
Invalid bet
Bet (1-110): 5
STAR | SEVEN | SEVEN -> won 10 (balance 115)
Bet (1-115): q
Final balance: 115
```

Line by line: a bet is taken from the balance first, and then the prize is added. `lots` isn't a number, so `parse_bet` gave back None, and nobody lost anything.

## More examples

You only need these if one of the new things in `main` is still strange. Each example takes one of them out of the game.

**1. `continue` or `break`?** Two loops over the same files. The only difference is one word:

```python
for file in ["a.txt", "locked", "b.txt"]:
    if file == "locked":
        continue
    print("open", file)

print("---")

for file in ["a.txt", "locked", "b.txt"]:
    if file == "locked":
        break
    print("open", file)
```

```text
open a.txt
open b.txt
---
open a.txt
```

`continue` gives up on this *one* file, and `break` on all the rest. In the game, a wrong bet shouldn't end the evening. So it's `continue` there.

**2. `join` is picky.** The text in front of the dot goes *between* the parts. And all parts have to be texts:

```python
print(", ".join(["mia", "tom", "lea"]))
print(" -> ".join(["pc", "router", "internet"]))
print("/".join(["alone"]))
```

```text
mia, tom, lea
pc -> router -> internet
alone
```

With one part, there's no "between", so there's no `/`. And `", ".join([1, 2])` stops with a `TypeError`: turn the numbers into texts first.

**3. An `if` in one line.** Good for small things like the right ending of a word:

```python
for number in [0, 1, 3]:
    word = "message" if number == 1 else "messages"
    print(f"You have {number} new {word}.")
```

```text
You have 0 new messages.
You have 1 new message.
You have 3 new messages.
```

Read it aloud: "*message* if the number is 1, else *messages*." If you need more than two cases, take a normal `if`.

**4. Is there a setting?** `os.environ` holds texts from outside the program. If nobody has set one, `get` gives you your own value, as with every dictionary:

```python
import os

color = os.environ.get("MY_FAVORITE_COLOR", "not set")
print(color)
```

```text
not set
```

Type `$env:MY_FAVORITE_COLOR = "green"` in PowerShell, run the program again in the same terminal, and it says `green`. Remember that it's always a text. `SLOTS_SEED` is `"7"`, and not 7, so `main` turns it into a number.

**5. Now you.** The player has 60 coins, bets 4, and the reels show three times CHERRY. How many coins are there after this round? Use the table with the rules.

<details><summary>Answer</summary>

96. First the bet is taken: 60 - 4 = 56. Three of the same (and not SEVEN) win 10 times the bet, and that's 40. 56 + 40 = 96. If you said 100, you forgot that the bet is paid in any case.

</details>

## Predict
Open [`quiz.txt`](quiz.txt). The questions q1 to q3 show short programs. Work out in your head what they print, and write it down. Only then type one of them into a file of your own, and run it. A wrong guess is useful: it shows you what to look at again. The questions q4 and q5 are about the table.

## Guided practice
There's no `guided.py` from here on. Do it in this order, and test each function alone before the next one (5s). In this folder, start the REPL with `py`:

```
>>> import slots, random
>>> slots.payout(["STAR", "STAR", "STAR"], 3)
30
>>> slots.spin(random.Random(1))
```

After each change, leave the REPL with `exit()`, and start it again. An import runs only once.

## Your turn
Write the three functions in [`slots.py`](slots.py):

1. `payout`: the table from part 1.
2. `spin`: a list with three symbols, each one picked with `rng.choice(SYMBOLS)`.
3. `parse_bet`: a text becomes a number, or None. It's close to what you did in 5p.

Then play:

```
py slots.py
```

Check it from the main course folder: `py check.py 5u`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| two sevens and a star win 50 times the bet | you ask for a SEVEN before you ask how many are the same | first the number of different symbols, then which one |
| the grader's spins are different from yours | `random.choice` instead of `rng.choice` | use the generator that comes in |
| the program stops when you type a word | `int` failed, and nobody caught it | `try` and `except`, as in 5p |
| a bet of 0, or of more than you have, is accepted | the number isn't checked | from 1 up to `balance`, both included |
| the change has no effect in the REPL | the old version is still imported | `exit()`, and start again |

If you've been at this for more than 200 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now the rest of [`quiz.txt`](quiz.txt), without looking back. Save, then check from the main course folder: `py check.py 5u`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does <code>spin</code> get the generator as a parameter, and doesn't make its own?

<details><summary>One good answer</summary>So that whoever calls it can decide. The game gives it a real random one. A test gives it one with a fixed seed, and then the result is known. A function that makes its own chance can't be tested.</details>

## Stop point
✅ **You've written a game.** Show it to somebody, and let them play. From here, there are two ways: the optional lessons with windows, [5v: a window with two buttons](../5v_yesno_gui/README.md) and [5w: a calculator](../5w_calculator/README.md), or directly to [5x: the assessment](../5x_assessment/README.md).

## Optional challenge
Does the casino win in the long run? Write a loop that spins 100,000 times with a bet of 1, and adds up the prizes. How much do you get back for each coin? Then change the table so that the casino earns a little. (Not graded.)

---
← [5t: Debugging a small program](../5t_debugging/README.md) · Next: **[5v: Milestone: a window with two buttons →](../5v_yesno_gui/README.md)**
