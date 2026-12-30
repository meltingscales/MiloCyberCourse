# L20: A saved game that you can't trust

[README](../../../README.md) › [Courses](../../README.md) › [trackL](../README.md) › **L20: A saved game that you can't trust**

**Time:** 60–90 min · **Before you start:** [L19: backpack](../L19_backpack/README.md)

**Ready?** Can you write a `try` and an `except` around `int(text)`, so that "abc" doesn't stop your program? If not, look at part 2 in [5p](../../course5-pythonFromZero/5p_exceptions/README.md) again.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From L19: a trade fails in the middle, because the backpack is full. Why is nothing lost?
   <details><summary>Answer</summary>All the work was done on a copy. The copy is thrown away, and the old backpack never changed.</details>
2. From L4: a board is 9 cells wide. What are the smallest and the biggest number for a column?
   <details><summary>Answer</summary>0 and 8. Both borders have to be right, and it's easy to be wrong by one.</details>
3. From 5p: a line in a <code>try</code> block raises an error. What happens with the lines under it in this block?
   <details><summary>Answer</summary>They don't run any more. Python jumps to the <code>except</code> block at once.</details>

## Why it matters
A saved game, an e-mail, a form on a website, a file from a customer: a program gets all of these from outside. Perhaps half of it is missing. Perhaps somebody has changed it on purpose. Many break-ins began with a program that believed what a file said. Today you write a small guard, and then you try to get past it.

![A garden with twelve beds, on day 14, with 31 coins. The message at the bottom says: neighbor.txt, line 3: 4o should be a whole number from 0 to 9999](finished.svg)

In words: you plant, wait, harvest, and earn coins. The garden is saved in a text file. This player has just tried to load a file with a mistake in line 3. The game says where it is, and the garden is still there.

## You will be able to
- raise an error of your own, with a message that helps
- take a line of text apart, and check each part before you use it
- say what's different between two dictionaries
- explain what such a check can find, and what it can't

## New words
- **[raise](../../course0-computerFoundations/GLOSSARY.md#raise)**: to report an error on purpose, so that the function ends and somebody else has to deal with it.
- **[input validation](../../course0-computerFoundations/GLOSSARY.md#input-validation)**: checking if something from outside makes sense, before the program uses it.

## The idea

**1. Now you're the one who raises.** In 5p, you caught errors that others raised, like `int`. The word for the other side is `raise`:

```python
def table_for(people: int) -> str:
    if people > 8:
        raise ValueError(f"{people} people? Our biggest table has 8 seats")
    return "please sit down"

print(table_for(3))
try:
    print(table_for(12))
except ValueError as error:
    print("Sorry:", error)
```

```text
please sit down
Sorry: 12 people? Our biggest table has 8 seats
```

* `ValueError(...)` is the kind of error that 5p's table calls "the kind is right, but the content doesn't fit". That's exactly the case here.
* The text in the brackets is your message. An f-string puts the value into it, so that people can find the place.
* `raise` ends the function at once, like `return`. But it doesn't give anything back. No line below it runs.
* `except ValueError as error:` is new, too. It gives the error a name, and if you print it, you see the message.

Where does Python go after a `raise`? Back to the function that called, and from there to the one before it, until it finds an `except` that fits:

![Four boxes: the game calls from_text, which calls read_line, which calls number_between. From there, a dashed arrow leads back to from_text, where the except is](raise.svg)

In words: `number_between` finds a mistake. `read_line` has no `except`, so it ends, too. In `from_text`, there's one. This function knows the number of the line, so it adds that to the message. `from_text` is given, and so is the part in the game that shows the message.

Why not give back `None`, as in L19? There, "no room" was a normal answer. Here, something is *wrong*. A `None` is easy to forget: then the program calculates with it, and crashes somewhere else. An error can't be forgotten. If nobody catches it, the program stops.

**2. A number from a stranger.** `int("4o")` raises a `ValueError` by itself. But its message is made for programmers: `invalid literal for int() with base 10: '4o'`. For your players, you want a better one. So catch the old error, and raise your own:

```python
def to_count(text: str) -> int:
    try:
        number = int(text)
    except ValueError:
        raise ValueError(f"{text}? Please write a number, like 25") from None
    return number

for text in ["25", "2 5", "-5"]:
    try:
        print(to_count(text))
    except ValueError as error:
        print("no:", error)
```

```text
25
no: 2 5? Please write a number, like 25
-5
```

`from None` says: "forget the first error, only mine counts". If nobody catches your error, Python would otherwise show both of them, one under the other. It works without these two words as well.

And one thing is still missing: -5 went through. It *is* a whole number, but nobody has -5 visitors. So a second check asks if it's too small or too big. Say clearly if the borders themselves are allowed. "From 0 to 100" means that 0 and 100 are fine, and -1 and 101 aren't.

**3. Take a line apart.** Each line of the file begins with a word that says what it's about. `split(" ")` cuts the line at each space (5o). Then you want the first word, and everything else in a list:

![word is "lend". rest is a list with "atlas", "mia" and "14", in the places 0 to 2](line.svg)

In words: in `word, *rest = ...`, the first text goes to `word`. The star in front of `rest` means "all that's left, as a list". That list may also be empty. The `14` is still a text.

Two questions decide what kind of line it is: the **first word**, and **how many** words come after it. Ask both in one `if`, before you use `rest[0]`. Otherwise a line with only one word ends in an `IndexError`. Here's a library that writes down what happens:

```python
def read_note(line: str) -> tuple:
    word, *rest = line.split(" ")
    if word == "closed" and len(rest) == 0:
        return "closed", None
    if word == "visitors" and len(rest) == 1:
        return "visitors", to_count(rest[0])    # the function from part 2
    if word == "lend" and len(rest) == 3:
        book, person, days = rest
        return "lend", (book, person, to_count(days))
    raise ValueError(f"I don't understand: {line}")

for line in ["closed", "visitors 31", "lend atlas mia 14", "lend atlas"]:
    try:
        print(read_note(line))
    except ValueError as error:
        print("no:", error)
```

```text
('closed', None)
('visitors', 31)
('lend', ('atlas', 'mia', 14))
no: I don't understand: lend atlas
```

* The function always gives back **two things**: the word, and what the line says. The second one looks different each time: nothing, a number, or a tuple with three things. Whoever calls it looks at the word first, and then knows what to expect.
* `book, person, days = rest` unpacks a list as you'd unpack a tuple (5o). It fits because you've counted before.
* The last line catches **everything else**. You list what's allowed, and refuse the rest. That's an [allowlist](../../course0-computerFoundations/GLOSSARY.md#allowlist). If you listed what's forbidden, you'd always forget something.

For names, there's a set with everything that's allowed, and you ask `in`, or `not in` (5o).

**4. Back into a text.** Saving is the easy direction. You need one line for each entry in a dictionary, in a fixed order. Then the same garden always gives the same file. `items()` gives you pairs of a key and its value (5n), and `sorted` puts them in the order of their keys. If the value is a tuple, you can unpack it in the same step, with brackets:

```python
rooms = {"kitchen": ("blue", 12), "attic": ("white", 30)}
lines = ["Rooms 1"]
for name, (color, size) in sorted(rooms.items()):
    lines.append(f"room {name} {color} {size}")
text = "\n".join(lines) + "\n"
print(text)
print(repr(text))
```

```text
Rooms 1
room attic white 30
room kitchen blue 12

'Rooms 1\nroom attic white 30\nroom kitchen blue 12\n'
```

`"\n".join(lines)` puts a line break *between* the lines (5u). The last one gets its own with `+ "\n"`. `repr` shows it as you'd write it in Python, so you can see each `\n`.

A look into a dictionary works in an f-string, too: `f"color {room['color']}"`. Use single quotes in it, because the double ones already belong to the f-string.

**5. What's different?** After loading, the game says what has changed. For two dictionaries, there are three kinds of difference:

![Prices before and after. ink: only before, so it's gone. paper: 4 and 5, so it's changed. pens: 2 and 2, the same. tape: only after, so it's new](compare.svg)

In words: go through the keys of `after`. Each one is either not in `before`, then it's **new**. Or it's there with another value, then it's **changed**. Or it's the same, and you say nothing. But one kind is still missing. What's **gone** isn't in `after`, so this loop never meets it. You need a second loop, through the keys of `before`.

`!=` compares whole tuples, too: `("pumpkin", 3) != ("pumpkin", 4)` is `True`. It's the same idea as `git diff` ([6d](../../course6-git/6d_diff/README.md)), and many security tools do it as well: which programs are on this server today that weren't there yesterday?

**6. What the guard can't see.** Three ideas work together here:

* `from_text` makes a **new** garden. Only when the whole file was fine, it takes the place of the old one. That's L19 again: all or nothing.
* The message names the file, the line and the problem. So an honest person with a typo can repair it.
* But it only finds **nonsense**. `coins 9000` follows all the rules. It's a lie, and it looks just like the truth. The file is on the player's own PC, so this can't be prevented there. In an online game, the coins have to be on the server, and nowhere else.

**Where it comes back:** in [L16](../L16_milocraft/README.md), you save a world of blocks like this, and you write the guard for it.

## Demo
**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see a guard at work, and its messages.

```powershell
cd courses\trackL-gamesAndGraphics\L20_save_file
py demo.py
```

[`demo.py`](demo.py) has a robot that gets its orders as text. Read it, then run it. **You should see:**

```text
go 4         ok: 'go', 4
turn left    ok: 'turn', 'left'
go far       ERROR: far isn't a number of steps
go 500       ERROR: 500 steps? I can do 1 to 10
go           ERROR: I don't know this order: go
turn around  ERROR: I don't know this order: turn around
dance        ERROR: I don't know this order: dance
stop         ok: 'stop', None
```

* `go far` and `go 500` get past the first `if`, because the number of words is right. `steps` refuses them, for two different reasons.
* `go` has one word too few. Without `len(rest) == 1`, this would be an `IndexError`.
* The loop goes on after each error, because the `try` is in the loop (5p).
* `{line:12}` makes the text 12 characters wide, so the lines stand under each other. `{more!r}` shows a text with its quotes. That way you can see that 4 is a number.

Now give the robot a new order, `wait 3`. How many lines do you need? (To start over: Discard changes.)

## More examples

Take these if one of the ideas is still foggy.

**1. The first one, and the rest.** The star works with every list, also with a short one:

```python
for line in ["ada ben kim", "zoe", ""]:
    first, *others = line.split(" ")
    print(repr(first), others, len(others))
```

```text
'ada' ['ben', 'kim'] 2
'zoe' [] 0
'' [] 0
```

An empty line isn't a crash. The first word is then an empty text, and that's no word that you know.

**2. Forgotten None, or an error?** Two ways to say "that's no price":

```python
def price_a(text: str) -> int | None:
    return int(text) if text.isdigit() else None

def price_b(text: str) -> int:
    if not text.isdigit():
        raise ValueError(f"{text} isn't a price")
    return int(text)

for price in (price_a, price_b):
    try:
        print(price("free") * 2)
    except (TypeError, ValueError) as error:
        print(type(error).__name__, "-", error)
```

```text
TypeError - unsupported operand type(s) for *: 'NoneType' and 'int'
ValueError - free isn't a price
```

Both stop, because somebody forgot to check. But the second message says what's wrong. The first one says only that something is `None`, and in a big program, that's a long search. (Three small things: `isdigit()` asks if there are only digits in a text, `a if question else b` is an `if` in one line, and `except (TypeError, ValueError)` catches both kinds.)

**3. One space too many.** Somebody has typed two spaces into a line:

```python
print("coins  35".split(" "))
print("coins  35".split())
```

```text
['coins', '', '35']
['coins', '35']
```

With `split(" ")`, there's an empty text between the two spaces, so the number of words is wrong, and the line is refused. `split()` would be more generous. Both are fine for a guard, as long as you know which one you have. This lesson uses `split(" ")`.

**4. Yesterday and today.** Which programs run on a server? This is a real job for security people:

```python
yesterday = {"mail": "2.1", "web": "5.0"}
today = {"mail": "2.2", "web": "5.0", "helper": "0.1"}
for name in sorted(today):
    if name not in yesterday:
        print("NEW:", name, "- who installed this?")
    elif today[name] != yesterday[name]:
        print("changed:", name, yesterday[name], "->", today[name])
```

```text
NEW: helper - who installed this?
changed: mail 2.1 -> 2.2
```

If somebody had switched off the virus scanner, this program wouldn't tell you. What's missing? (The loop through `yesterday`.)

**5. Now you.** The rule for a line is: `light`, then a room out of `{"hall", "attic"}`, then a number from 0 to 100. Which of these lines are fine? `light hall 100`, `light attic`, `Light hall 5`, `light cellar 5`, `light hall 100 now`

<details><summary>Answer</summary>

Only the first one. The second has a word too few, the last one a word too many. `Light` with a capital letter is another text than `light`. And the cellar isn't in the set. 100 itself is allowed, because "from 0 to 100" includes both ends.

</details>

## Your turn
Open [`savefile.py`](savefile.py), and write the five functions. What a garden looks like, in the program and in the file, stands at the top.

```powershell
py play.py
```

Arrows: choose a bed. **1**, **2**, **3**: plant. Space: harvest. Enter: sleep until the next day. **K**: save. **L**: load. **B**: load the garden of your neighbor. **N**: new game. The goal is 100 coins, in as few days as you can.

| You've written | What the game does then |
|---|---|
| nothing yet | you can already play, but K gives you a line about a missing function |
| `save_text` | K writes `my_garden.txt` into this lesson's folder. Open it in VS Code! |
| `one_of`, `number_between`, `read_line` | L brings your garden back |
| `compare` | after loading, the game says what's new, changed or gone |

Then go back with `cd ..\..\..`, and check: `py check.py L20`.

**Now be the attacker of your own game.** That's the best part, so don't skip it:

1. Press **B**. Your neighbor has typed the file [`neighbor.txt`](neighbor.txt) by hand, and there are three mistakes in it. Your guard finds one at a time. Repair each one in VS Code, save, and press B again, until the garden is there. The game can stay open for that.
2. Save your own garden, open `my_garden.txt`, and try to break in: a word too many, a bed `Z9`, an age of -1, half a line, an empty file. Does the game always answer with a friendly line? Is your garden still there each time?
3. Then give yourself 9000 coins. Nobody stops you. Why not? (Part 6.)

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `IndexError: list index out of range` | the line has fewer words than you thought | ask for `len(rest)` first, in the same `if` |
| `...line 3: too many values to unpack` as the message in the game | Python raised this `ValueError`, and not you: `a, b = rest` with another number of words | count first, then unpack |
| the message says `invalid literal for int()` | it's the message of `int`, not yours | catch it, and raise your own (part 2) |
| the game loads `coins -5` | only one border is checked | too small **or** too big |
| `TypeError: exceptions must derive from BaseException` | `raise "some text"` | `raise ValueError("some text")` |
| nothing ever comes back, only errors | the `raise` at the end of the function is reached each time | does each `if` have a `return`? |
| the last line of the file is glued to nothing: `\n` is missing | `join` only puts it *between* the lines | `+ "\n"` |
| `can't open file '...play.py'` | the terminal is in another folder | `cd` into this lesson's folder |

If you've been at this for more than 180 minutes, stop and ask your mentor; that's information, not failure. More help: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Work out the first two in your head, before you run anything. Save, then check from the main course folder: `py check.py L20`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does your guard have a list of what's allowed, and not a list of what's forbidden? And what does it still not notice?

<details><summary>One good answer</summary>I can write down the few kinds of lines that make sense. There are endless kinds of nonsense, and I'd forget some. So everything that isn't on my list is refused. But a line that follows the rules gets through, also if it's a lie, like a lot of coins. For that, the real numbers have to be somewhere that the player can't change.</details>

## Stop point
✅ That's the end of the games. A good place to stop, or carry on with the graphics: [L8: pixels](../L8_pixels/README.md).

## Optional challenge
Make it harder to cheat. Add a line `check 1234` at the end of the file, with a number that's calculated from everything above it, and refuse the file if it doesn't fit. Then think about it: can somebody who reads your program still cheat? (Yes. Why?) `from_text` is at the bottom of [`savefile.py`](savefile.py). Work in a copy of the folder, because the grader wants the file without this line. (Not graded.)

---
← [L19: Backpack](../L19_backpack/README.md) · Next: **[L8: Pixels →](../L8_pixels/README.md)**
