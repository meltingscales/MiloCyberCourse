# 5v: Milestone: a window with two buttons (tkinter)

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5v: milestone: a window with two buttons**

**Time:** 30–50 min · **Before you start:** [5u: Milestone: the slot machine](../5u_slots/README.md)

**Ready?** Can you write a function with a parameter, and call it? If not, reread [5m](../5m_return_values/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5u: what does <code>continue</code> do in a loop?
   <details><summary>Answer</summary>It skips the rest of this round, and goes on with the next one.</details>
2. From 5m: what's the difference between <code>show</code> and <code>show()</code>?
   <details><summary>Answer</summary>The first is the function itself. The second calls it.</details>
3. From 0d: what's a process?
   <details><summary>Answer</summary>A program that is running right now.</details>

## Why it matters
Most people never open a terminal. They click. Programs with windows work differently from everything that you've written so far: they don't run from top to bottom and end. They wait. This lesson is optional, and nothing after it depends on it.

## You will be able to
- open a window with a text and two buttons
- say what happens between a click and your function
- read a simple class

## New words
- **[GUI](../../course0-computerFoundations/GLOSSARY.md#gui)**: windows, buttons and menus, as opposed to a terminal.
- **[class](../../course0-computerFoundations/GLOSSARY.md#class)**: a building plan for objects that keep some values and have functions of their own.
- **[callback](../../course0-computerFoundations/GLOSSARY.md#callback)**: a function that you hand over, so that somebody else can call it later.

## The idea
**1. A class keeps values and functions together.** A window has a text, buttons, and things that it can do. So the program puts all that into one *object*. The plan for it is a class:

```python
class Lamp:
    def __init__(self, room: str) -> None:
        self.room = room
        self.is_on = False

    def switch(self) -> None:
        self.is_on = True

kitchen = Lamp("kitchen")
hall = Lamp("hall")
kitchen.switch()
print(kitchen.is_on, hall.is_on)    # True False
```

* `Lamp("kitchen")` builds an object from the plan. Python runs `__init__` for that (two underscores on each side).
* `self` is the object itself. `self.room` is a variable that belongs to it, and stays as long as the object does.
* A function in a class is called a **method**. `kitchen.switch()` runs `switch`, and `self` is the kitchen lamp. You don't write `self` in the call, and it gets no type hint.
* The two lamps are independent. Only one is on.
* A class is a type, like `str`. So it can be a type hint: `lamp: Lamp` means that a lamp goes in.

You don't have to write a class in this course. Here, you only fill in the methods of one.

**2. A window waits for events.** The module `tkinter` comes with Python, and makes windows. `tk.Tk()` makes the window, usually called `root` (its type hint is `root: tk.Tk`). The things in it are *widgets*, like `tk.Label` (a text) and `tk.Button`. `.pack()` puts a widget into the window. Without it, you don't see it.

![A window with the title Yes or No?, a question, and the buttons Yes and No. Arrows show the names root, self.label, self.no_button and self.yes_button](window.svg)

In words: `root` is the window. Three widgets are in it, and the object keeps them in `self.label`, `self.yes_button` and `self.no_button`.

The last line of the program is `root.mainloop()`. It's a loop that somebody else wrote:

```mermaid
flowchart LR
    W["mainloop waits"] -->|"a click on Yes"| F["it calls on_yes"] --> W
    W -->|"the window is closed"| E["mainloop ends"]
```

In words: it waits for something to happen, an **event**. For a click, it calls the function that belongs to the button, and then waits again. It ends when the window is gone. `root.destroy()` closes the window from your program.

**3. Hand over the function, and don't call it.** Each button has to know what to do:

```python
self.help_button = tk.Button(root, text="Help", command=self.on_help)
self.help_button.pack()
```

There's no `()` behind `self.on_help`. You don't want to run it now. You hand it over, so that `mainloop` can call it later. That's a callback. With `()`, it would run right here, before anybody has clicked.

A function is a value too, then, and it has a type hint: `Callable`, "something that you can call". `action: Callable[[], None]` is a function that gets nothing and gives nothing back, like `self.on_help`. With `Callable[[str], int]`, a text goes in, and a whole number comes out. You get the word with `from collections.abc import Callable`.

You can change a widget later: `self.label.config(text="Thanks")`.

## Demo
There's no demo file, because half of the window is already there. Open a terminal in this folder, and run it before you change anything:

```
py yesno.py
```

You should see a small window with the question, and no buttons. The terminal shows no new prompt, because the program is still running: `mainloop` is waiting. Close the window with the x, and the prompt is back.

(On Linux, tkinter may be missing. `sudo apt install python3-tk` gets it. In a terminal without a screen, a window can't open.)

## More examples

Take these if classes or callbacks are still foggy. The first two don't need a window.

**1. An object remembers.** Each ticket counts its own reminders:

```python
class Ticket:
    def __init__(self, title: str) -> None:
        self.title = title
        self.reminders = 0

    def remind(self) -> None:
        self.reminders += 1
        print(f"{self.title}: reminder {self.reminders}")

printer = Ticket("printer")
wifi = Ticket("wifi")
printer.remind()
wifi.remind()
printer.remind()
```

```text
printer: reminder 1
wifi: reminder 1
printer: reminder 2
```

A normal variable in a function is gone when the function ends. `self.reminders` belongs to the object, so it's still there at the next call. And each object has its own.

**2. `self` was forgotten.** This lamp doesn't go on:

```python
class Lamp:
    def __init__(self) -> None:
        self.is_on = False

    def switch(self) -> None:
        is_on = True

lamp = Lamp()
lamp.switch()
print(lamp.is_on)
```

```text
False
```

`is_on = True` makes a new variable that only lives in `switch`. The lamp's own value is `self.is_on`. There's no error, so look for a missing `self.` when an object "forgets" something.

**3. A window with a counter.** Somebody at the front door clicks once for each visitor:

```python
import tkinter as tk

class Counter:
    def __init__(self, root: tk.Tk) -> None:
        self.visitors = 0
        self.label = tk.Label(root, text="Visitors: 0")
        self.label.pack()
        self.button = tk.Button(root, text="One more", command=self.on_more)
        self.button.pack()

    def on_more(self) -> None:
        self.visitors += 1
        self.label.config(text=f"Visitors: {self.visitors}")

root = tk.Tk()
counter = Counter(root)
root.mainloop()
```

You see a small window with the text `Visitors: 0`, and under it the button `One more`. After three clicks, the text is `Visitors: 3`. Changing `self.visitors` isn't enough: the label only shows what you tell it with `config`.

**4. Called too early.** Now somebody writes `command=self.on_more()`, with brackets. The window opens, and the text is `Visitors: 1`, although nobody has clicked. Then you click, and nothing happens at all.

Python ran `on_more` while it was building the button. The method has no `return`, so it gave back `None`, and that's what the button got: nothing to do. Take the brackets away, and it works.

**5. Now you.** What does this print?

```python
class Door:
    def __init__(self, name: str) -> None:
        self.name = name
        self.opened = 0

    def open(self) -> None:
        self.opened += 1

front = Door("front")
back = Door("back")
front.open()
front.open()
back = front
print(back.name, back.opened)
```

<details><summary>Answer</summary>

```text
front 2
```

`back = front` doesn't change the back door. It says that the name `back` now stands for the *same object* as `front`. So you see the front door, which was opened twice.

</details>

## Predict
Open [`quiz.txt`](quiz.txt). q1 shows a short program with a class. Work out in your head what it prints, and write it down. Then type it into a file of your own, and run it.

## Guided practice
In [`yesno.py`](yesno.py), do it in this order, and run the program after each step:

1. Make the Yes button, with `command=self.on_yes`, and `.pack()` it. Click it: in the terminal, you see a `NotImplementedError`, and the window stays open. That's good: the click arrives.
2. Write `on_yes`. Now the text changes.
3. Do the same with No.

## Your turn
Finish [`yesno.py`](yesno.py), so that Yes changes the text to `Awesome!`, and No closes the window. Then check it from the main course folder: `py check.py 5v`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| there's no button | `.pack()` is missing | each widget needs it |
| the text says Awesome! before you click | `command=self.on_yes()` | without the `()` |
| `AttributeError: 'YesNoApp' object has no attribute 'yes_button'` | the button has another name, or `self.` is missing | `self.yes_button = ...` |
| `ModuleNotFoundError: No module named 'tkinter'` | on Linux, it's a package of its own | `sudo apt install python3-tk` |
| the terminal seems to hang | the window is still open, maybe behind another one | close it |

If you've been at this for more than 100 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now the rest of [`quiz.txt`](quiz.txt), without looking back. Save, then check from the main course folder: `py check.py 5v`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What does <code>root.mainloop()</code> do, and why is it the last line?

<details><summary>One good answer</summary>It waits for clicks and keys, and calls the functions that belong to them. It only ends when the window is closed. So a line below it would run only after that.</details>

## Stop point
✅ Good place to stop, or carry on with [5w: Milestone: a calculator with a window](../5w_calculator/README.md).

## Optional challenge
Let the No button run away: with `self.no_button.config(text="Sure?")`, the first click only asks. The second one closes the window. You need a variable that remembers the first click. (Not graded.)

---
← [5u: Milestone: the slot machine](../5u_slots/README.md) · Next: **[5w: Milestone: a calculator with a window →](../5w_calculator/README.md)**
