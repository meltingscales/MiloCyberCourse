# 9h: Charts

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9h: charts**

**Time:** 50–90 min · **Before you start:** [9g: pandas](../9g_pandas/README.md)

**Ready?** Can you count something per hour, or per account, with a dictionary or a `Counter`? If not, reread part 3 of [9c](../9c_access_log/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9g: what does <code>groupby("kind")["price"].mean()</code> do, in words?
   <details><summary>Answer</summary>It splits the table by kind, calculates the mean price of each group, and makes a small table out of the answers.</details>
2. From 9c: what is <code>strftime</code> for?
   <details><summary>Answer</summary>It writes a datetime as text, in the form that you want. For example only the hour.</details>
3. From 8j: a program runs at three o'clock at night on a server, started by cron. Can it open a window?
   <details><summary>Answer</summary>No. Nobody is logged in, and there's often no screen. It has to write its results into a file.</details>

## Why it matters
Nobody reads a table with 24 rows in a meeting. The right chart shows in one second that all attacks came at three in the morning. The wrong one hides it, or shows something that isn't there.

## You will be able to
- choose a line chart or a bar chart, depending on the question
- draw a chart with a title, labels and a legend, and save it as a picture
- say when a chart misleads

## New words
- **[figure and axes](../../course0-computerFoundations/GLOSSARY.md#figure-and-axes)**: in matplotlib: the whole picture, and the area in it where the data is drawn.
- **[legend](../../course0-computerFoundations/GLOSSARY.md#legend)**: the small list that says which color belongs to what.

## The idea

**1. First the question, then the chart.**

| The question | The chart |
|---|---|
| How did it *change* over time? | **lines**, with the time from left to right |
| How *much* is it for each of these? | **bars**, one for each thing |

A line between two points says: something was in between, on the way from one to the other. That's true for a grade in January and one in February. It's nonsense between "printer" and "email".

**2. A figure and its axes.** The library is called matplotlib, and it draws in two steps. `plt.subplots()` gives you two things: the [figure](../../course0-computerFoundations/GLOSSARY.md#figure-and-axes), which is the whole picture, and the axes (`ax`), the area where the data goes. You draw into `ax`, and you save `fig`:

![A line chart with two lines, shop and office, over four weeks. The whole picture is called fig, and the area with the lines is called ax. Green labels show which command makes which part: set_title, set_xlabel, set_ylabel, legend and savefig](anatomy.svg)

In words: `ax.plot(x, y, label="shop")` adds one line, and you call it once for each line. `ax.bar(x, heights)` draws all bars at once. The title and the two labels are for people who weren't there when you made the chart. The [legend](../../course0-computerFoundations/GLOSSARY.md#legend) needs the `label=` of each line.

**3. No window, please.** `matplotlib.use("Agg")` stands before the import of `pyplot`, and says: draw into files only. So the program also works on a server, or in the grader, where there's no screen. The picture is a `.png` file next to your program. Click it in VS Code to see it. While it's open there, a new version shows up by itself.

**4. Honest charts.**
* Bars have to start at 0. If the axis starts at 90, a bar for 100 looks ten times as high as a bar for 91.
* The label says *what* was counted and in which unit: "failed logins", and "hour of day (UTC)" (7j!).
* A color alone isn't enough. About one in twelve men can't tell some colors apart. That's why there's a legend, in the same order.
* The title can say the result: "Most tickets are about passwords" is better than "Tickets".

**A list with 24 places.** For a chart per hour, you also need the hours where *nothing* happened. A dictionary only has what it saw. `[0] * 24` makes a list with 24 zeros, and `per_hour[int(hour)] += 1` counts at the right place.

## Demo

**Where:** this lesson's folder. **Goal:** draw one chart of each kind. Run `py demo.py`. **You should see:**

```text
wrote demo_bar.png: 4 bars, the highest is 31
wrote demo_line.png: 2 lines
per hour: [0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0]
busiest hour: 9
```

And two new files, `demo_bar.png` and `demo_line.png`. Click them. Then change `ax.set_ylim(bottom=0)` to `bottom=2`, run it again, and look at the end of the office line. What would you think now, if you only saw the picture? (These two files don't show up in GitHub Desktop: anybody can make them again.)

## More examples

Optional. The programs draw a picture into this folder, so you can look at each result.

**1. Bars, with a title that says something.** How long did tickets take?

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

topics = ["password", "printer", "wifi"]
minutes = [5, 15, 90]
fig, ax = plt.subplots()
ax.bar(topics, minutes)
ax.set_title("Wi-Fi tickets take the longest")
ax.set_ylabel("minutes per ticket")
fig.savefig("topics.png")
print("wrote topics.png")
```

```text
wrote topics.png
```

Three bars, and the third one is far above the others. The title says what to see, and the label says in which unit. Without "minutes per ticket", people would think it's the *number* of tickets.

**2. The line that goes backwards.** `plot` connects the points in the order that you give it. Here the days aren't sorted:

```python
days = [3, 1, 2]
logins = [40, 10, 25]
print(sorted(zip(days, logins)))
```

```text
[(1, 10), (2, 25), (3, 40)]
```

With `ax.plot(days, logins)`, the line starts at day 3, jumps back to day 1, and then goes to day 2: a zigzag. So sort the pairs first. When a line chart looks like a scribble, that's the usual reason.

**3. A quiet day is missing.** Alarms per day, counted with a dictionary. On day 3 nothing happened:

```python
seen = {1: 4, 2: 5, 4: 6, 5: 4}
print(list(seen.values()))
print([seen.get(day, 0) for day in range(1, 6)])
```

```text
[4, 5, 6, 4]
[4, 5, 0, 6, 4]
```

Draw the first list, and there are four points, as if there was no day 3. Draw the second one, and the line drops to 0 on that day. That's worth seeing: was it really quiet, or was the alarm system off?

**4. How much does a cut axis lie?** Two departments with 52 and 58 tickets. The axis starts at 50:

```python
shop = 52
office = 58
print(f"really: {office / shop:.2f} times as many")
print(f"in the picture: {(office - 50) / (shop - 50):.2f} times as high")
```

```text
really: 1.12 times as many
in the picture: 4.00 times as high
```

Nobody wrote a wrong number, and still the picture tells a wrong story. With bars, start at 0.

**5. Now you.** Lines or bars? And what goes on the axis on the left?

1. How warm was the server room, every hour of last night?
2. How many laptops does each department have?
3. How many updates were missing, on the first day of each month?

<details><summary>Answer</summary>

1. Lines: it changes over time. On the left: degrees.
2. Bars: one for each department, and nothing is in between. On the left: number of laptops.
3. Lines, because you want to see if it gets better. On the left: number of missing updates. (Bars would be fine too, if there are only a few months.)

</details>

## Your turn

In [`charts.py`](charts.py) you draw two pictures of data that you know: the grades from 9b, and the attacks from 9c. The program reads the files in *those* folders, so leave them where they are.

1. The two functions for the data: `grades_over_time` (groups again, each one sorted by date) and `failed_logins_per_hour` (24 places; the pattern is ready, and it's a `search`).
2. The two functions that draw. Return `fig` at the end, because the grader looks at the data inside it. (That's the `plt.Figure` in the type hint.)

Run `py charts.py`, and **look at both pictures**. Can you read all the labels? At what time was the attack? Then check: `py check.py 9h`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'matplotlib'` | the package isn't installed for this Python | `py -m pip install -r requirements.txt` in the main course folder |
| the picture is empty | you saved before you drew, or drew into another `ax` | `subplots`, then draw, then labels, then `savefig` |
| `must return the figure` | the `return fig` is missing | add it as the last line of the function |
| no names in the legend | the lines have no `label=` | `ax.plot(..., label=name)` and then `ax.legend()` |
| the lines go back and forth | the points aren't in the order of their dates | sort the points of each student first |

If you've been at this for more than 180 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py 9h`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Somebody shows you a bar chart where the axis starts at 95 percent. One bar looks three times as high as the other. What do you ask?

<details><summary>One good answer</summary>What are the two numbers? If they're 96 and 98 percent, there's almost no difference, and the chart exaggerates it. Bars show the amount with their length, so they have to start at 0.</details>

## Stop point
✅ Good place to stop, or carry on with [9i: real Excel files](../9i_excel/README.md).

## Optional challenge
Draw a third chart: requests per hour of the whole `access.log`, with the failed logins as a second row of bars. Does the attack still stand out? (Not graded.)

---
← [9g: pandas](../9g_pandas/README.md) · Next: **[9i: real Excel files →](../9i_excel/README.md)**
