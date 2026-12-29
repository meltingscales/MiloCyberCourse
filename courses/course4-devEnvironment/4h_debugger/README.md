# 4h: A first look at the debugger

[README](../../../README.md) › [Courses](../../README.md) › [course4](../README.md) › **4h: a first look at the debugger**

**Time:** 40–60 min · **Before you start:** [4g: error messages](../4g_error_messages/README.md)

**Ready?** Can you say what a program prints by reading it from top to bottom? If not, reread [4a](../4a_source_code/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 4g: which part of a traceback do you read first, and what does it tell you?
   <details><summary>Answer</summary>The last line. It says what went wrong: the kind of error, and a sentence about it.</details>
2. From 4c: you know a word that's inside a file, but not the file's name. How do you find it in VS Code?
   <details><summary>Answer</summary>Ctrl+Shift+F searches the text of all files in the open folder. (Ctrl+P is for names.)</details>
3. From 2j: how do you find the cause of a network problem without guessing?
   <details><summary>Answer</summary>Go step by step from near to far. The first step that fails is where the problem is.</details>

## Why it matters
The worst mistakes have no error message. The program ends happily, and the bill is wrong. Then nothing helps but looking at what happens *inside*. The debugger lets you do that. People who take malware apart use the same three things: stop, look, one step further.

## You will be able to
- pause a program on a line, and go on one line at a time
- read the value of every name while it's paused
- find the line that makes a result wrong

## New words
- **[debugger](../../course0-computerFoundations/GLOSSARY.md#debugger)**: a tool that pauses a program and shows you its values.
- **[breakpoint](../../course0-computerFoundations/GLOSSARY.md#breakpoint)**: a mark on a line that says "pause here".

## The idea

**1. A breakpoint pauses the program.** A normal run is over before you've blinked, and it shows you only what `print` prints. Put a **breakpoint** on a line, and the program runs until there and waits.

![A sketch of VS Code paused on line 5: the variables on the left, the red dot and the marked line in the editor](paused.svg)

In words: the red dot is the breakpoint on line 5. The program is paused, and line 5 is marked. **The marked line is the next one: it isn't done yet.** So the lines 2 to 4 are done, and `shipping` has no value yet. That's why it isn't in the list on the left.

* Set a breakpoint: click in the empty space left of the line number, or press **F9** on the line. The same again removes it. It has to be on a line that does something, not on a comment.
* Start the debugger: click into the program, and press **F5**. If VS Code asks what to do, choose **Python: Current File** (or **Python File**). The Run button *doesn't* stop at breakpoints.

**2. Then you have the wheel.**

| Key | Name | What it does |
|---|---|---|
| **F10** | Step Over | do the marked line, then pause at the next one |
| **F5** | Continue | run on, until the next breakpoint or the end |
| **Shift+F5** | Stop | end the program now |

The same three are buttons on the small bar at the top. (The bar has more, such as Step Into. They're for programs with functions. course5 comes back to that.)

**3. Look at the values.** On the left is the list **VARIABLES**: every name that has a value *at this moment*. After each F10, look at what changed. You can also hold the mouse over a name in the program. (The list may have `special variables` in it: you can ignore those.)

Text is shown in quotes, numbers without. A number that comes from dividing has a point, even if it's whole: `6 / 2` gives `3.0`.

**4. How to find a wrong line.** A wrong result is made in *one* line, and carried along by all lines after it. So:
1. Write down what each value *should* be. On paper, or in a spreadsheet.
2. Pause at the first line, and step. Compare after every F10.
3. The **first** value that isn't like on your paper: the line that you've just done makes the mistake.

It's the checklist of 2j again: the first step that fails is where the problem is. What comes after it is only a result of it.

Python calculates like a spreadsheet: `+`, `-`, `*` for times, `/` for divided by.

## Demo

**Where:** VS Code, with [`demo.py`](demo.py) of this lesson open. **Goal:** see `total` change while the program runs.

```python
# What does the customer pay? Watch it happen, one line at a time.
price = 20
amount = 3
total = price * amount
shipping = 5
total = total + shipping
print("To pay:", total)
```

1. Click left of line number 5. A red dot appears.
2. Click into the program, and press **F5**. It pauses, as in the picture: `price` is 20, `amount` is 3, `total` is 60.
3. Press **F10**. Now line 6 is marked, and `shipping` is 5. `total` is still 60.
4. Press **F10** again. `total` is 65.
5. Press **F5** to let it run to the end. `To pay: 65` stands in the terminal.

**You should see** `total` with two different values, and a normal run shows you only the last one. (To start over: press **F5** again.)

## More examples

Extra cases. Example 1 and 2 also work as an exercise: copy the program into a new file and step through it.

**1. Swap two names.** Two people change desks, and the program should show it. It doesn't:

```python
anna = 12
bilal = 30
anna = bilal
bilal = anna
print("Anna:", anna, "Bilal:", bilal)
```

```text
Anna: 30 Bilal: 30
```

With the breakpoint on line 3 and **F10**, you see why:

| The marked line | `anna` | `bilal` |
|---|---|---|
| line 3 | 12 | 30 |
| line 4 | 30 | 30 |
| line 5 | 30 | 30 |

When line 4 is marked, the 12 is gone from the list already. Line 4 can't copy what isn't there any more. (The repair is a third name that keeps the 12: `old = anna`, before line 3.)

**2. Where do I put the red dot?** A program has 60 lines, and the wrong number is printed in line 58. Stepping from line 1 takes long. Put one breakpoint on line 30 and press **F5**. Is everything still right there? Then the mistake is below it, and you've saved half of the steps. Is a value wrong already? Then it's above. Move the dot, and start again.

**3. Right on paper, wrong on the screen.** Two rooms cost 80 and 100. The average should be 90:

```python
first = 80
second = 100
average = first + second / 2
print("Average:", average)
```

```text
Average: 130.0
```

The first wrong value is `average`, so line 3 makes it. Python does `/` and `*` before `+`, like a spreadsheet: 100 / 2 is 50, and 80 + 50 is 130. With `(first + second) / 2` it's `90.0`.

**4. Now you.** On paper: 40 phones, 4 are broken, so 36 are left. 9 people get the same number each, so 4. The debugger shows `phones` 40, `broken` 4, `left` 36, `people` 6, `each` 6.0. Which value is the first wrong one, and which line do you look at?

<details><summary>Answer</summary>

`people` is 6, and it should be 9. You look at the line that gives `people` its value. `left` is right, so everything up to there is fine. `each` is wrong too, but only because 36 / 6 uses the wrong `people`. Don't touch that line.

</details>

## Your turn

1. [`parcel.py`](parcel.py) prints nothing but `Done.`, and it hides its numbers. Don't change it. Use a breakpoint on line 5 and F10, and answer the questions in [`answers.txt`](answers.txt).
2. [`invoice.py`](invoice.py) prints a wrong total. At its top stands how it should be on paper. Step through it, find the first value that's different, and repair that **one** line. Then delete the line with `FILLMEIN`.

Save, and check: `py check.py 4h`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the program runs to the end without a pause | you used the Run button, or there's no red dot | set the dot, then press **F5** |
| **F5** starts something strange, or a `.md` file | another tab was active | click into the `.py` file first |
| `total` is one step "too old" | the marked line isn't done yet | press F10 once, and look again |
| the total is right, and the grader still says no | you changed a number so that it fits | put the numbers back, and repair the calculation |
| the terminal doesn't come back | the program is still paused | **Shift+F5** |

If you've been at this for more than 2 hours, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You find three wrong values: `after`, `tax` and `total`. Why do you repair only one line?

<details><summary>One good answer</summary>The values are made one after the other. The first wrong one is used in the next lines, so they're wrong too. When the first one is right, the others are right again.</details>

## Stop point
✅ Good place to stop. Let a day or more go by before [4i: the assessment](../4i_assessment/README.md).

## Optional challenge
While `demo.py` is paused, right-click `price` in the list, choose **Set Value**, and type 100. Go on, and look at the result. The file didn't change: you only changed the running program. (Not graded.)

---
← [4g: error messages](../4g_error_messages/README.md) · Next: **[4i: the assessment →](../4i_assessment/README.md)**
