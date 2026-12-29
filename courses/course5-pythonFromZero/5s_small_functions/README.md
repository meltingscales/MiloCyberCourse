# 5s: A big problem in small functions

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5s: a big problem in small functions**

**Time:** 60–100 min · **Before you start:** [5r: Reading and writing files](../5r_files/README.md)

**Ready?** Can you read a file line by line, and count something in a dictionary? If not, reread [5r](../5r_files/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5r: what's at the end of each line that you read from a file, and how do you get rid of it?
   <details><summary>Answer</summary>A line break, <code>\n</code>. <code>.strip()</code> cuts it off.</details>
2. From 5n: how do you add 1 to a count in a dictionary, when the key may be new?
   <details><summary>Answer</summary><code>counts[key] = counts.get(key, 0) + 1</code></details>
3. From 3j: one failed login, or 40 in a minute. Which one worries you, and why?
   <details><summary>Answer</summary>The 40: a person makes a typo or two. A program that guesses makes many, fast.</details>

## Why it matters
Writing a line of Python isn't the hard part any more. The hard part is an empty file and a task of ten sentences. Nobody writes such a program from top to bottom in one go. There's a way to do it, and it works for ten lines as well as for ten thousand.

## You will be able to
- turn a task into a plan of small steps
- write one function for each step
- test each one before you write the next

## The idea
**1. Plan in words first.** Take a task: *"From the list of borrowed laptops, print who has had one for more than 30 days."* Don't think about Python yet. Which steps would *you* do, with paper?

1. take one line apart: who, and for how many days
2. go through all the lines, and keep those with more than 30 days
3. make a line of text for each of them
4. put the steps together, and print the result

```mermaid
flowchart LR
    F["lines<br>kim;12<br>ada;45"] -->|"1 parse_line<br>2 too_long"| L["names and days<br>ada: 45"] -->|"3 make_lines"| T["texts<br>ada: 45 days"] -->|"4 main prints"| S["screen"]
```

In words: each step takes what the step before made, and makes something new from it. The last step, `main`, does nothing itself. It calls the others in the right order.

**2. One job for each function.** Each step becomes a function, with a name that says what it does. Something goes in through the parameters, and something comes out with `return`.

Keep reading, calculating and printing apart. A function that takes a list and gives back a number is easy to test: call it with a small list, and look. One that reads a file, calculates *and* prints can only be tested as a whole.

If you can't describe a function without the word "and", it's probably two.

**3. Write one, test one.** Write the first function. Try it with one line, in the file or in the REPL:

```python
print(parse_line("kim;12"))     # ('kim', 12) ?
```

Only when that's right, write the next one. Then if something goes wrong, it's in the few lines that you've just written. Everything before is proven.

Try the strange cases too: an empty line, a broken line, an empty list. Real files have all of them.

You'll need one new thing: `.split()` with a separator. `"kim;12".split(";")` cuts at each semicolon, and gives `['kim', '12']`. That's how you keep texts together that have spaces in them.

## Demo
[`demo.py`](demo.py) answers a question that matters when the fire alarm rings: who is still in the building? Read the plan at the top first. Then read `main`, at the bottom, and only then the functions. Run it with `py demo.py`:

```text
step 2: {'kim': 'in', 'ada': 'out', 'ben': 'in'}
still inside: ['ben', 'kim']
```

Step by step:

* `parse_line` takes one line apart. The time isn't needed, so it isn't given back.
* `last_directions` calls it for each line. For Kim, "in" is stored first, then "out", then "in" again. Only the last one stays, because a key has one value.
* `still_inside` picks the names.
* `main` shows what step 2 made, before step 3 uses it. That's a good habit while you build: print what's between the steps.

Test one step alone. In the terminal, in this folder, start the REPL with `py`, and type:

```
>>> import demo
>>> demo.parse_line("09:00 zoe out")
('zoe', 'out')
```

The import printed nothing, thanks to the last lines of the file (5q). `exit()` ends the REPL.

## More examples

Optional. They're a bit longer than usual, because this lesson is about whole programs.

**1. What `split(";")` leaves behind.** It cuts exactly at the sign that you name, and nothing else:

```python
line = "camera; hall ;2021"
parts = line.split(";")
print(parts)
print(parts[1] == "hall", parts[1].strip() == "hall")
```

```text
['camera', ' hall ', '2021']
False True
```

`split()` with empty brackets throws spaces away. `split(";")` keeps them. So clean each part before you compare it.

**2. One function that does too much.** It counts, and it prints:

```python
def report(ages: list[int]) -> None:
    old = 0
    for age in ages:
        if age > 4:
            old += 1
    print(f"{old} old computers")

report([2, 7, 5])
```

```text
2 old computers
```

It works. But the boss would now like the number in a mail, and also a warning from 10 on. With this function you can't do either: the number only exists on the screen. Take the two jobs apart:

```python
def count_old(ages: list[int]) -> int:
    old = 0
    for age in ages:
        if age > 4:
            old += 1
    return old

def sentence(number: int) -> str:
    return f"{number} old computers"

old = count_old([2, 7, 5])
print(sentence(old))
print("warning needed:", old >= 10)
```

```text
2 old computers
warning needed: False
```

Now you can try out `count_old` alone, and use its answer as often as you like.

**3. A plan, and then the program.** The task: "Here's the list of borrowed laptops. Who has had one for more than 30 days?" First the plan, in words:

1. A line and a limit come in, and True or False goes out: is this one too long?
2. A line comes in, and only the name goes out.
3. The main part goes through the list, and prints the names.

```python
def is_too_long(line: str, limit: int) -> bool:
    name, days = line.split(";")
    return int(days) > limit

def name_of(line: str) -> str:
    return line.split(";")[0]

def main() -> None:
    print("try it:", is_too_long("test;30", 30), is_too_long("test;31", 30))
    for line in ["mia;12", "tom;45", "lea;31"]:
        if is_too_long(line, 30):
            print("write to", name_of(line))

if __name__ == "__main__":
    main()
```

```text
try it: False True
write to tom
write to lea
```

Each step of the plan became one function. The first line of `main` tries out the difficult one, right at the border: 30 days are still fine, and 31 aren't. Now you can trust it in the loop.

**4. Now you.** No code this time. The task is: "In this file are the names of all files in a folder. How many pictures are there (`.jpg` or `.png`)?" Which small functions would you write? What comes in, and what goes out?

<details><summary>Answer</summary>

There's more than one good plan. For example:

1. `is_picture(name)`: a name comes in, True or False goes out. You can try it at once, also with `PHOTO.JPG` in capitals.
2. `count_pictures(names)`: a list comes in, a number goes out. It calls the first one in a loop.
3. The main part reads the file into a list, and prints the number.

Reading, deciding and showing are separate. If somebody wants `.gif` too, you change only the first function.

</details>

## Predict
Open [`quiz.txt`](quiz.txt). The questions q1 to q2 show short programs. Work out in your head what they print, and write it down. Only then type one of them into a file of your own, and run it. A wrong guess is useful: it shows you what to look at again.

## Guided practice
Open [`guided.py`](guided.py). The plan is there, and each step has a gap: who prints the most pages? Fill one gap, save, and run it:

```
py guided.py
```

It says `[ok]` or `[not yet]` for each step, with a hint. At the end it says `All done.` It isn't graded.

## Your turn
Open [`exercise.py`](exercise.py) and [`tickets.txt`](tickets.txt). The functions are planned for you, in the right order. Write the first one, and run the file: the line `one line:` shows what it gives back, and then the program stops at the next function. That's fine. Go on until the report appears.

A ticket is a dictionary with texts *and* a number as values, so its type hint is only `dict`. What's in it stands in the text under the first `def`. `list[dict]` is a list of tickets.

```
py exercise.py
```

Check it from the main course folder: `py check.py 5s`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `TypeError: 'NoneType' object is not subscriptable` | a broken line gave None, and you used it like a dictionary | leave out what is None, with an `if` |
| `ValueError: too many values to unpack` | a line has more parts than you thought | count the parts with `len` before you unpack |
| a comparison of minutes gives strange results | they're still texts | `int(...)`, in the function that takes the line apart |
| the report shows one letter in each line | you gave back one text, and the loop goes through its letters | give back a list of texts |
| you don't know where to start | the plan isn't small enough yet | say the first step out loud. Can you do it with one line of the file? |

If you've been at this for more than 200 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now the rest of [`quiz.txt`](quiz.txt), without looking back. Save, then check from the main course folder: `py check.py 5s`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You have to write a program that's too big to see at once. What do you do first, and what next?

<details><summary>One good answer</summary>First I write down the steps in plain words. Each step gets a function, with something that goes in and something that comes out. I write the first one and test it with a small example, then the next. At the end, main calls them in order.</details>

## Stop point
✅ Good place to stop, or carry on with [5t: Debugging a small program](../5t_debugging/README.md).

## Optional challenge
Add a function to your copy of the exercise that gives the average of the minutes for one priority. Where does it fit into the plan? (Not graded.)

---
← [5r: Reading and writing files](../5r_files/README.md) · Next: **[5t: Debugging a small program →](../5t_debugging/README.md)**
