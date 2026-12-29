# C6h: The bot tournament

[README](../../../README.md) › [Courses](../../README.md) › [trackC](../README.md) › **C6h: the bot tournament**

**Time:** 60–150 min · **Before you start:** [C6b: tuples](../6b_tuples/README.md), and [5n: dictionaries](../../course5-pythonFromZero/5n_dictionaries/README.md)

**Ready?** Can you count with a dictionary, using `d.get(key, 0) + 1`? If not, look at the demo of [C6b](../6b_tuples/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From C6b: you want to count pairs, like an address with a port. What do you use as the key?
   <details><summary>Answer</summary>A tuple with both of them.</details>
2. From C1b: for each new line, a program goes through all earlier lines. Which Big-O is that for n lines?
   <details><summary>Answer</summary>O(n²).</details>
3. From 3j: one failed login says little. What tells you more?
   <details><summary>Answer</summary>The pattern: many lines together, for example a hundred failed logins in one minute.</details>

## Why it matters
Rock, paper, scissors looks like pure luck, but whoever has a habit can be read. Security works with the same idea: learn what's usual, predict the next step, and notice when something doesn't fit.

## You will be able to
- predict a move from what happened before
- use a dictionary of counts
- test your program against opponents, and improve it with numbers

## New words
- **pattern**: something that comes back, so that you can guess what's next.

## The idea

**1. Whoever is random can't be beaten, and beats nobody.** Against a truly random opponent there's nothing to predict: in the long run you win as often as you lose, whatever you do. The same is true the other way round, if *you* play at random. To win, you need an opponent with a habit, and you have to find it.
Once you know what they'll play, the rest is easy: play what beats it. `COUNTER` in the exercise is a dictionary for that.

**2. What usually comes next?** Go through the past, and count what came after what:

![A row of weather. After sun came sun once and wind twice, so after the last sun, wind is the best guess](after.svg)

In words: for each thing, keep a small dictionary with counts. When you want to predict, look up what happened last, and take the one with the highest count.
The keyboard of your phone suggests the next word like this, in its simplest form.

**3. In whose history do you look?** Your bot gets two lists: what *you* played, and what *they* played. That's the interesting question here:

```mermaid
flowchart LR
    T["their last moves"] --> N["their next move"]
    M["your last moves"] --> N
```

In words: some opponents follow a plan of their own, so their next move depends on *their* last ones. Others react to you, so it depends on *yours*. Read the list of house bots at the top of the exercise, and sort them into the two groups.
A single table about their last move isn't enough to beat all six.

**4. Several guesses at once.** You don't have to know beforehand which kind of opponent you have. You can keep several tables, and after each round note which one would have been right. The past tells you whom to trust. Or you find one table that knows enough about both sides. Both ways work.
And at the start, when you know nothing yet? Then play anything. 1,000 rounds are long.

**5. The tools for it.**

| You write | It does |
|---|---|
| `history[-1]` | the last move. An error, if the list is empty |
| `history[-2:]` | a list with the last two moves |
| `tuple(history[-2:])` | the same as a tuple, so that it can be a key (C6b) |
| `max(counts, key=counts.get)` | the *key* with the highest number. An error, if `counts` is empty |
| `table.setdefault(k, {})` | gives you `table[k]`, and first puts an empty dictionary there if there's nothing yet |

`move` is called 1,000 times in a match. If it goes through the whole history each time, that's O(n²): with 1,000 rounds it's still all right, but you notice it. It's quicker to keep the table in `self`, and to add only the newest move in each round.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** guess tomorrow's lunch.

```powershell
cd courses\trackC-dataStructures\6h_rps_bot
py demo.py
```

A colleague has habits. [`demo.py`](demo.py) counts them. Go through the list at the top by hand first: what comes after soup? **You should see:**

```text
after soup: {'pizza': 3}
after pizza: {'salad': 2, 'soup': 1}
after salad: {'soup': 2, 'salad': 1}
yesterday it was soup so today I guess pizza
the last three days as a key: ('salad', 'salad', 'soup')
```

Now think: how would you change `followers`, so that it uses the last *two* days as a key? Would its guesses be better? And what gets rarer, the longer the key is?

## More examples

These are about counting and guessing, and not about a finished bot. Read them if you'd like more ideas.

**1. Two with the same count.** What does `max` do then?

```python
counts = {"tea": 2, "coffee": 3, "water": 3}
print(max(counts, key=counts.get))
```

```text
coffee
```

It takes the first one that it finds with the highest number. So the order in which things came into the dictionary decides, and nothing better. With few counts, a guess like this isn't worth much: 3 against 3 says nothing, 30 against 3 does.

**2. A question about something new.** Asking for a key that isn't there stops your program. So ask in a way that has an answer for this case:

```python
after = {"login": {"mail": 8, "files": 2}}
for event in ("login", "print"):
    counts = after.get(event, {})
    if counts:
        print(event, "->", max(counts, key=counts.get))
    else:
        print(event, "-> I've never seen that")
```

```text
login -> mail
print -> I've never seen that
```

An empty dictionary counts as "no" in an `if`. Without it, `max` would stop with an error.

**3. The same table as an alarm.** You can also use the counts the other way round. Don't ask "what's likely?", ask "how unusual is what just happened?":

```python
after = {"login": {"mail": 480, "files": 115, "new admin": 1}}
counts = after["login"]
total = sum(counts.values())
for event in ("mail", "new admin"):
    print(event, round(100 * counts[event] / total, 1), "%")
```

```text
mail 80.5 %
new admin 0.2 %
```

After a login, a new administrator nearly never follows. It may be right, but somebody should have a look. Programs that watch networks work with this idea.

**4. Now you.** Two friends predict the weather. Ann always says "sun". Bob always says "the same as yesterday". The days were: sun, sun, rain, rain, rain, sun. Count from the second day on: who was right more often? Whom do you ask about the next day?

<details><summary>Answer</summary>

Ann was right on day 2 and day 6: two times. Bob was right on day 2, day 4 and day 5: three times. So ask Bob, and he says "sun". But five days are very few, so keep counting. If the weather changes its habits, Ann may get ahead again.

</details>

## Your turn

Write `move` of the class `Bot` in [`rps_bot.py`](rps_bot.py). Right now it plays at random. In `__init__`, you can set up what it should remember. A new `Bot` is made for each match. `Player` isn't a bot. It's only there for the type hints of `play`, and says: everything that has such a `move` can play.

You have two ways to test it:

* `py rps_bot.py` plays against a bot that always plays rock.
* `py tournament.py` plays against all six, and shows what's still missing.

Go step by step. First beat rock, then the cycler, then look at who's still winning, and ask *why*: what does this one look at? Change one thing at a time, and write down the numbers.

You need 25% more wins than losses against the first five, and 5% against `pattern`, which does to you what you do to the others. Don't look for a finished bot on the internet: there are plenty, and then the fun is gone.

Then go back with `cd ..\..\..`, and check: `py check.py C6h`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `IndexError: list index out of range` | there's no last move in the first round | check whether the list is empty |
| you lose nearly every round | you play what you expect, not what beats it | `COUNTER[guess]` |
| `max() arg is an empty sequence`, or `iterable argument is empty` | there are no counts for this key yet | play anything in that case |
| `unhashable type: 'list'` | a slice of a list is a list | `tuple(...)` around it |
| it plays well against rock, and at random against everybody else | your table only knows how often, not *what came after what* | part 2 |
| "it didn't end after 60 seconds" | you go through the whole history in each round | keep the counts in `self` |

If you've been at this for more than 300 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py C6h`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Your bot wins 60% more than it loses against one opponent, and nothing at all against another one. What does that tell you about the second one?

<details><summary>One good answer</summary>Either it has no habit, or it depends on something that your bot doesn't look at. So ask what it could be reacting to: its own moves, or yours, or more moves than you look at.</details>

## Stop point
✅ Good place to stop, or carry on with [C6i: The assessment](../6i_assessment/README.md).

## Optional challenge
Let your bot play against the one of a friend, or against your own older version. `play(Bot(1), OtherBot(2))` gives the wins of the first, the wins of the second, and the ties. (Not graded.)

---
← [C6f: The B-tree](../6f_btree/README.md) · Next: **[C6i: The assessment →](../6i_assessment/README.md)**
