# 5w: Milestone: a calculator with a window (tkinter)

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5w: milestone: a calculator with a window**

**Time:** 60–100 min · **Before you start:** [5v: Milestone: a window with two buttons](../5v_yesno_gui/README.md)

**Ready?** Can you say what `self.label` is, and why there's no `()` in `command=self.on_yes`? If not, reread [5v](../5v_yesno_gui/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5v: what does <code>mainloop</code> do?
   <details><summary>Answer</summary>It waits for clicks, and calls the functions that belong to them, until the window is closed.</details>
2. From 5p: which exception does <code>1 / 0</code> raise, and how do you catch it?
   <details><summary>Answer</summary><code>ZeroDivisionError</code>, with <code>try</code> and <code>except ZeroDivisionError:</code>.</details>
3. From 0f: an error message is long. Where do you start reading?
   <details><summary>Answer</summary>Where it happened, and what went wrong. In Python, the last line says what.</details>

## Why it matters
This is the biggest program of the course, and the last milestone. A calculator seems easy, until you think about what it has to *remember* between two clicks. Login pages and web shops have the same problem. This lesson is optional.

## You will be able to
- keep track of a state that changes with every click
- turn a description into exact rules
- finish a program that you can really use

## The idea
**1. What has to be remembered.** Each click calls `press(key)`, and then the method ends. Its variables are gone. What the next click needs has to stay in the object, with `self.`:

| Name | What's in it | At the start |
|---|---|---|
| `self.current` | the number that's being typed, as a **text** | `""` |
| `self.stored` | the number from before the operator | `None` |
| `self.op` | the operator that's still waiting: `"+"`, `"-"`, `"*"` or `"/"` | `None` |

Why is `current` a text? If you type 1 and then 2, you want 12, and not 3. `"1" + "2"` does that. When you calculate, `float(self.current)` makes a number.

**2. From left to right.** It works like a cheap pocket calculator. When you press an operator, and there's already one waiting, the old one is calculated first. Look at 2 + 3 * 4 =

![A table with a line for each key: 2, plus, 3, times, 4, equals. After times, stored is 5.0, because 2 plus 3 was calculated. After equals, current is 20](state.svg)

In words: after `+`, the 2 moves to `stored`, and `current` is empty again. At `*`, the waiting `+` is calculated: 2 + 3 is 5. Then `*` waits. At `=`, it's 5 * 4. In school, the answer would be 14, but this calculator doesn't look ahead.

After `=`, the result is in `current`, so you can go on calculating with it. And if somebody divides by zero, the display shows `Error`, and everything else is cleared.

**3. What's already there, and may look strange.**

* `self.display` is a `tk.StringVar`: a text that the window shows. `self.display.set("12")` changes it, and the window follows by itself.
* `.grid(row=1, column=2)` puts a widget into a table. It's another way than `.pack()`.
* `enumerate(self.KEYS)` gives the number and the thing at the same time: 0 and "7", 1 and "8", and so on.
* `lambda` is a small function without a name. `lambda n: n + 1` takes n, and gives back n + 1. Here it's a callback: `lambda k=key: self.press(k)` means "when somebody clicks, call press with *this* key". `k=key` stores the key of this round. Without it, every button would use the last one.

## Demo
There's no demo file. Run the program before you change anything:

```
py calculator.py
```

You should see the window with all its buttons. Click one: nothing changes, and the terminal shows a traceback with `NotImplementedError`. The window is there, and the brain is missing.

Read the text at the top of [`calculator.py`](calculator.py). It has all the rules for the display.

## More examples

Optional, but a good warm-up before you write `press`. Nothing here is part of the solution. It's about the ideas behind it.

**1. What the next click has to know.** A door shouldn't count a badge twice if somebody holds it to the reader for too long. So it has to remember the last one:

```python
class Reader:
    def __init__(self) -> None:
        self.last = None
        self.count = 0

    def scan(self, badge: str) -> None:
        if badge == self.last:
            print(badge, "again, ignored")
            return
        self.count += 1
        self.last = badge
        print(badge, "is number", self.count)

reader = Reader()
reader.scan("A17")
reader.scan("A17")
reader.scan("B02")
```

```text
A17 is number 1
A17 again, ignored
B02 is number 2
```

At the start there's no last badge, so it's `None`. The special case comes first, and `return` ends the method. A calculator is built the same way: what do I know from before, and what does this key change?

**2. Three small texts, or one number?** The keys 4, 0 and 7 are pressed:

```python
as_number = 0
as_text = ""
for key in ["4", "0", "7"]:
    as_number = as_number + int(key)
    as_text = as_text + key
    print(as_number, as_text)
print(float(as_text) / 2)
```

```text
4 4
4 40
11 407
203.5
```

Adding numbers gives 11, and that isn't what the person typed. Gluing gives `407`. It only becomes a number when there's something to calculate, in the last line.

**3. Why `k=key`?** Here are three small functions, made in a loop, and called later. First without it:

```python
actions = []
for key in ["a", "b", "c"]:
    actions.append(lambda: print("you pressed", key))

for action in actions:
    action()
```

```text
you pressed c
you pressed c
you pressed c
```

All of them say c! A lambda looks at `key` when it's *called*. By then, the loop is over, and `key` is `"c"`. With `k=key`, each one stores its own value while it's being made:

```python
actions = []
for key in ["a", "b", "c"]:
    actions.append(lambda k=key: print("you pressed", k))

for action in actions:
    action()
```

```text
you pressed a
you pressed b
you pressed c
```

**4. A text that the window follows.** This small window uses `StringVar` and `grid`:

```python
import tkinter as tk

root = tk.Tk()
status = tk.StringVar(value="closed")
tk.Label(root, textvariable=status).grid(row=0, column=0)
tk.Button(root, text="Open", command=lambda: status.set("open")).grid(row=1, column=0)
tk.Button(root, text="Close", command=lambda: status.set("closed")).grid(row=1, column=1)
root.mainloop()
```

You see the word `closed`, and below it two buttons next to each other. A click on `Open` changes the word to `open`. Nobody calls `config` here: the label watches `status`, and shows every new text.

**5. Now you.** Do it on paper, like the table above. Which number does this calculator show after `9 - 4 * 2 =`? And what's the right answer in school?

<details><summary>Answer</summary>

The calculator shows 10. At `*`, the waiting `-` is calculated first: 9 - 4 is 5. Then it's 5 * 2. In school, `*` comes before `-`, so it's 9 - 8, and that's 1. Python itself does it like in school: `print(9 - 4 * 2)` gives 1 (5d).

</details>

## Predict
Open [`quiz.txt`](quiz.txt). The questions q1 to q2 show short programs. Work out in your head what they print, and write it down. Only then type one of them into a file of your own, and run it. A wrong guess is useful: it shows you what to look at again. The questions q3 to q5 are about this calculator: use a table like the one above, on paper.

## Guided practice
Do it in small steps, as in 5s. After each one, run the program and click:

1. `calculate(a, op, b)`: four ifs. Test it in the REPL.
2. In `press`: digits. `key.isdigit()` is true for "0" to "9". Add the key to `self.current`, and show it.
3. `C`: everything back to the start.
4. The operators: move the number to `stored`, and remember the operator.
5. `=`: calculate, and show the result.
6. Now the special cases: a second operator, a second point, a division by zero. What if somebody presses `=` first?

A line like `print(key, repr(self.current), self.stored, self.op)` at the end of `press` shows you your table in the terminal. (`repr` shows a text with its quotes, so you can see an empty one.) Or set a breakpoint in `press`.

## Your turn
Finish [`calculator.py`](calculator.py), and check it from the main course folder: `py check.py 5w`. The grader presses the buttons for you, for example `1 . . 5 + 1 =`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| 1 and 2 give 3 | you add numbers, and not texts | keep `current` as a text while somebody types |
| the display shows 5.0 | a float is shown as it is | `format_number(...)` is there for that |
| `ValueError: could not convert string to float: ''` | nothing was typed before the operator or `=` | ask `if self.current` first |
| 2 + 3 * 4 = gives 12 | the second operator threw away the waiting one | calculate first, then store the new one |
| after an Error, the next numbers are wrong | something is left from before | clear all three, then show `Error` |

If you've been at this for more than 200 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now the rest of [`quiz.txt`](quiz.txt), without looking back. Save, then check from the main course folder: `py check.py 5w`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does the calculator need <code>self.stored</code> and <code>self.op</code>?

<details><summary>One good answer</summary>Each click is a separate call, and the variables of a call are gone afterwards. When I press =, the program has to know the first number and the operator, which I typed several clicks ago. So the object keeps them.</details>

## Stop point
🎉 **You've built a real program.** Take a screenshot, and show it to your mentor. The last step is [5x: the assessment](../5x_assessment/README.md).

## Optional challenge
Let people use the keyboard. `root.bind("<Key>", ...)` calls a function for each key, and gives it an event. `event.char` is what was typed. (Not graded.)

---
← [5v: Milestone: a window with two buttons](../5v_yesno_gui/README.md) · Next: **[5x: The assessment →](../5x_assessment/README.md)**
