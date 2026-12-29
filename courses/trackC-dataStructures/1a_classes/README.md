# C1a: Your own kind of object

[README](../../../README.md) › [Courses](../../README.md) › [trackC](../README.md) › **C1a: your own kind of object**

**Time:** 45–75 min · **Before you start:** Python from course5: [functions with `return`](../../course5-pythonFromZero/5m_return_values/README.md), [lists](../../course5-pythonFromZero/5i_lists/README.md), and [`for`](../../course5-pythonFromZero/5j_for_loops/README.md)

**Ready?** Can you write a function that takes a list of names, and returns how many there are? If not, reread [5m](../../course5-pythonFromZero/5m_return_values/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 0d: you start Notepad twice. How many programs is that, and how many processes?
   <details><summary>Answer</summary>One program, two processes. Each has its own window and its own memory.</details>
2. From 3e: which question does authentication answer?
   <details><summary>Answer</summary>Who are you?</details>

## Why it matters
An account, a file, a network connection: real programs are full of *things* that remember something and can do something. Classes are how you build your own, and every data structure in this track is one.

## You will be able to
- write a class, and make objects from it
- say what `self` is
- make `len()` work for your own class

## New words
- **[class](../../course0-computerFoundations/GLOSSARY.md#class)**: the description of a kind of thing: what it remembers and what it can do.
- **[object](../../course0-computerFoundations/GLOSSARY.md#object)**: one thing made from that description, with its own values.
- **[method](../../course0-computerFoundations/GLOSSARY.md#method)**: a function that belongs to a class. You call it with a dot: `hall.print_pages(5)`.

## The idea

**1. A class is an empty form, an object is a filled-in one.** This is 0d again: one program, many processes. Here it's one [class](../../course0-computerFoundations/GLOSSARY.md#class), many [objects](../../course0-computerFoundations/GLOSSARY.md#object):

![The class Printer is an empty form with place, pages and jobs. The objects hall and office are two forms with their own values](objects.svg)

In words: `Printer` says that every printer has a place, a number of pages and a number of jobs. `hall` and `office` are two printers. Each has its own numbers, so printing in the hall changes nothing in the office.
You've used objects all the time: a list is an object, and `append` is one of its methods. Now you write the form yourself.

**2. `__init__` fills in the form.** You *call* the class like a function, and you get a new object. Python then runs the method `__init__` by itself:

```python
class Printer:
    def __init__(self, place: str, pages: int = 100) -> None:
        self.place = place
        self.pages = pages
        self.jobs = 0

hall = Printer("hall")          # pages is 100, because we said nothing else
office = Printer("office", 20)
```

In words: `init` is short for *initialize*, "set up". It has two underscores on each side. `pages=100` is a *default value*: it's used when the caller doesn't give one. A value that starts the same for everybody, like `jobs`, isn't a parameter at all.
The type hints work as in [5m](../../course5-pythonFromZero/5m_return_values/README.md). `self` gets none. `__init__` always has `-> None`: it fills in the form, and gives nothing back. A class of your own can be a hint too: `account: Account` asks for an `Account` object.

**3. `self` is the object in front of the dot.** A [method](../../course0-computerFoundations/GLOSSARY.md#method) has `self` as its first parameter, but you never write it in the call:

```python
    def print_pages(self, wanted: int) -> bool:  # still inside the class, so it's indented
        if wanted > self.pages:
            return False
        self.pages -= wanted            # short for: self.pages = self.pages - wanted
        self.jobs += 1
        return True

hall.print_pages(30)            # self is hall, wanted is 30
```

In words: the same code works for all printers, because `self` is a different one each time. What the object should still know later has to go into `self.something`. A name without `self.` is a normal variable, and it's gone when the method ends.
One method can call another one of the same object: `self.print_pages(1)`.

**4. A second name isn't a second object.** `same = hall` makes no new printer. Both names lead to the same one, and a change through one name shows up under the other. Only calling the class, `Printer(...)`, makes a new object.
Objects can go into a list like any other value. Then `for printer in printers:` gives you one after the other, the real objects and not copies.

**5. Names with two underscores on each side** belong to Python, and it calls them for you. `len(hall)` runs your method `__len__(self)`, and gives you what it returns. You'll meet more of them in this track.
A name that *starts* with one underscore, like `self._items`, is only a sign between programmers: "this is for the inside of the class, please don't use it from outside".

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** see two objects that don't mix up their numbers.

```powershell
cd courses\trackC-dataStructures\1a_classes
py demo.py
```

Read [`demo.py`](demo.py), and guess the numbers before you run it. **You should see:**

```text
hall can print 30 pages: True
office can print 30 pages: False
hall has 70 pages left, and did 1 job
office has 20 pages left, and did 0 jobs
len(hall) is 70
after same.print_pages(5), hall has 65
```

The last line is part 4: we only printed on `same`, but that *is* the hall printer. Change something and run it again: give the office 40 pages. (To start over: Discard changes.)

## More examples

Some more small classes. Put them into a file `try.py` if you want to play with them, or skip them.

**1. Parentheses, or nothing happens.** A help desk ticket that can be closed:

```python
class Ticket:
    def __init__(self, title: str) -> None:
        self.title = title
        self.closed = False

    def close(self) -> None:
        self.closed = True

mouse = Ticket("mouse is broken")
mouse.close
print(mouse.closed)
mouse.close()
print(mouse.closed)
```

```text
False
True
```

`mouse.close` without parentheses only names the method, and doesn't run it. Python doesn't complain. So if "nothing happens", look for missing parentheses first.

**2. Two objects of the same class work together.** A method can get another object as a parameter:

```python
class Box:
    def __init__(self, label: str, pens: int) -> None:
        self.label = label
        self.pens = pens

    def fill_up_from(self, other: "Box") -> None:
        self.pens += other.pens
        other.pens = 0

desk = Box("desk", 3)
store = Box("store", 20)
desk.fill_up_from(store)
print(desk.label, desk.pens)
print(store.label, store.pens)
```

```text
desk 23
store 0
```

In the call, `self` is `desk`, because it stands in front of the dot. `other` is `store`. If you turn it around, `store.fill_up_from(desk)`, all pens end up in the store.
(Why the quotes in `other: "Box"`? Python reads this line while it's still making the class, so the name `Box` doesn't exist yet. In quotes, Python doesn't look for it. After the class, you write `Box` without quotes.)

**3. Now you.** What does this print? It uses the class `Ticket` from above.

```python
class Ticket:
    def __init__(self, title: str) -> None:
        self.title = title
        self.closed = False

    def close(self) -> None:
        self.closed = True

tickets = [Ticket("printer"), Ticket("wifi")]
first = tickets[0]
tickets.append(first)
first.close()
for ticket in tickets:
    print(ticket.title, ticket.closed)
```

<details><summary>Answer</summary>

Three lines: <code>printer True</code>, <code>wifi False</code>, <code>printer True</code>. The list has three places, but the class was called only twice. So there are two tickets, and the first one is in the list two times. It was closed once, and you see that in both places.

</details>

## Your turn

Open [`accounts.py`](accounts.py). It has two classes to finish: an `Account` that locks itself after too many wrong passwords in a row (that's what stops people from guessing for hours), and an `AccountList` that holds many of them. Each method says what it has to do.

Go in this order: `__init__` of `Account`, then the other three methods, then `AccountList`. After each one, run `py accounts.py` and see how far it gets. The lines at the bottom show what should come out.

Then go back with `cd ..\..\..`, and check: `py check.py C1a`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `AttributeError: 'Account' object has no attribute 'failed'` | nobody has written `self.failed` yet | set it in `__init__`, with `self.` in front |
| `takes 1 positional argument but 2 were given` | `self` is missing in the `def` line. Python always passes the object too | `def add(self, account: Account) -> None:` |
| `missing 1 required positional argument: 'self'` | you called the method on the class: `Account.unlock()` | call it on an object: `ada.unlock()` |
| `name 'failed' is not defined` | inside a method you need the way to the object | `self.failed`, not `failed` |
| `can't open file ... accounts.py` | the terminal is in another folder | `cd courses\trackC-dataStructures\1a_classes` |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py C1a`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What's the difference between `count = 0` and `self.count = 0` inside a method?

<details><summary>One good answer</summary><code>count</code> is a normal variable: it's gone when the method ends. <code>self.count</code> belongs to the object, so every other method can use it later, and each object has its own.</details>

## Stop point
✅ Good place to stop, or carry on with [C1b: Counting steps](../1b_counting_steps/README.md).

## Optional challenge
Give `Account` a method `__str__(self)` that returns a text, for example `ada (locked)`. Then try `print(ada)`. When does Python call it? (Not graded.)

---
← [trackC](../README.md) · Next: **[C1b: Counting steps →](../1b_counting_steps/README.md)**
