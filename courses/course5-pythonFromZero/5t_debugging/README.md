# 5t: Debugging a small program

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5t: debugging a small program**

**Time:** 60–100 min · **Before you start:** [5s: A big problem in small functions](../5s_small_functions/README.md)

**Ready?** Can you set a breakpoint, and go through a short program line by line with F10? If not, reread 4h first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5s: why are small functions easier to test?
   <details><summary>Answer</summary>Each one does one job. You can call it alone with a small example, and look at the answer.</details>
2. From 5k: what happens if the condition of a <code>while</code> loop never gets false?
   <details><summary>Answer</summary>The loop never ends. Ctrl+C stops the program.</details>
3. From 4h: what does a breakpoint do?
   <details><summary>Answer</summary>The program pauses there, and you can look at its variables.</details>

## Why it matters
You read a line and see what you *meant*. The computer does what you *wrote*. In the debugger, you see the difference. In 4h, your programs went straight from top to bottom. Now they have loops and functions, and the debugger becomes really useful. People who take malware apart work the same way, with the programs of others.

## You will be able to
- stop in a loop, and follow a value from round to round
- step into a function, and read the call stack
- hunt down a bug with a method, and not with luck

## New words
- **[call stack](../../course0-computerFoundations/GLOSSARY.md#call-stack)**: the list of the functions that are running at the moment. Each one was called by the one below it.

## The idea
**1. A breakpoint in a loop stops in every round.** Take this program, with a breakpoint on the line with `+=`:

```python
def add_all(numbers: list[int]) -> int:
    result = 100
    for n in numbers:
        result += n
    return result

print(add_all([5, 20]))
```

| Stop | `n` | `result` |
|---|---|---|
| 1st | 5 | 100 |
| 2nd | 20 | 105 |

In words: the marked line **hasn't run yet**. At the first stop, `n` is already 5, but `result` is still 100. At the second stop, you see what the *first* round did.

**2. The keys.**

| Key | What it does |
|---|---|
| **F9** | sets or removes a breakpoint (or click left of the line number) |
| **F5** | starts the debugger. Later: go on to the next stop |
| **F10** | *step over*: run this line, and stop at the next one. A function in it runs as a whole |
| **F11** | *step into*: go into the function that's called in this line |
| **Shift+F11** | *step out*: finish this function, and go back to where it was called |

If VS Code asks what to run, pick **Python: Current File**. While the program is paused, there are three places to look:

* **VARIABLES**, on the left: all the values, right now.
* **CALL STACK**, below it.
* **DEBUG CONSOLE**, at the bottom: type something like `result * 2` or `len(numbers)`, and you get the answer with the values of this moment.

**3. The call stack says how you got here.** Here, the main part of a program called `bill`, and `bill` called `price`:

![Three lines on top of each other: price, line 4. Below it bill, line 11. Below that module, line 15](call-stack.svg)

In words: you're in the function at the top. Under each function stands the one that called it, and that's waiting for the answer. `<module>` is the main part of the file, outside all functions. Click a line, and you see the variables of *that* function. A traceback is the same list, only upside down.

**4. A method, and not luck.**

1. **Make it small.** Find a small input that shows the mistake. `[2, 4, 6]` is better than a file with 5,000 lines.
2. **Say what should happen**, for that input, in each round.
3. **Guess** where it goes wrong, and set a breakpoint there.
4. **Look.** Where is the first value that isn't what you said? The mistake is just before that.
5. **Repair one thing**, and run it again: with the small input, and with one or two others. An empty list, and a list with one thing, find a lot of mistakes.

## Demo
Open [`demo.py`](demo.py) in VS Code. Run it once without the debugger, with `py demo.py`:

```text
points for late tickets: 7
```

Now the walk:

1. Set a breakpoint on the line `total = 0`, and press **F5**. The program stops there. VARIABLES shows `waits`, but `total` doesn't exist yet.
2. Press **F10**. Now `total` is 0, and the marked line is the `for` line. Press it again: `minutes` is 10.
3. You're at `total += points(minutes)`. Press **F11**, and you're in `points`. The CALL STACK has three lines now: `points`, `score`, `<module>`.
4. Click `score` in the CALL STACK. VARIABLES changes to the values of `score`. Click `points` again.
5. Press **Shift+F11** to get out of the function, then **F5** to let the program run to its end.

## More examples

Optional. Copy a program into a new file if you'd like to walk through it with the debugger yourself.

**1. Predict each stop.** The breakpoint is on the line with `-=`:

```python
def weeks_left(licences: int, per_week: int) -> int:
    weeks = 0
    while licences >= per_week:
        licences -= per_week
        weeks += 1
    return weeks

print(weeks_left(17, 6))
```

```text
2
```

| Stop | `licences` | `weeks` |
|---|---|---|
| 1st | 17 | 0 |
| 2nd | 11 | 1 |

There's no third stop. After the second round, 5 are left, and `5 >= 6` is False. So the program jumps over the block, and the breakpoint isn't reached. If the debugger doesn't stop where you expect it, that's a clue too: the line didn't run.

**2. Find the first wrong value.** This function should count how often the temperature goes up. For `[18, 25]`, that's once. But:

```python
def count_rises(values: list[int]) -> int:
    rises = 0
    previous = values[0]
    for value in values:
        previous = value
        if value > previous:
            rises += 1
    return rises

print(count_rises([18, 25]))
```

```text
0
```

The list is as small as it can be, so there's little to look at. Say what you expect in the second round, at the `if`: `value` is 25, and `previous` is 18. Then set a breakpoint on the `if`, and look:

| Stop | `value` | `previous` |
|---|---|---|
| 1st | 18 | 18 |
| 2nd | 25 | **25** |

There's the first wrong value. The mistake is just before it: `previous` gets the new number too early, so Python compares 25 with 25. The line has to go to the end of the round:

```python
def count_rises(values: list[int]) -> int:
    rises = 0
    previous = values[0]
    for value in values:
        if value > previous:
            rises += 1
        previous = value
    return rises

print(count_rises([18, 25]))
print(count_rises([18, 25, 19, 20]))
print(count_rises([18]))
```

```text
1
2
0
```

One repair, and then three tests: the small list, a longer one, and a list with a single number.

**3. The mistake is one floor down.** The program stops in `per_person`, with `ZeroDivisionError`. Is `per_person` wrong?

```python
def per_person(cost: int, people: int) -> float:
    return cost / people

def report(teams: list[int]) -> None:
    for size in teams:
        print(per_person(90, size))

report([3, 0, 2])
```

The CALL STACK shows `per_person`, below it `report`, below it `<module>`. In `per_person` you see `people` = 0. It can't help that: it got the 0. Click `report`, and `size` is 0 as well. Click `<module>`: there's the list with a 0 in it. So walk down until you find out *where the bad value comes from*. That's the place to think about.

**4. Now you.** The breakpoint is on the line with `text = `. What are `letter` and `text` at the third stop?

```python
text = ""
for letter in "abc":
    text = letter + text
print(text)
```

<details><summary>Answer</summary>

`letter` is `c`, and `text` is `ba`. The marked line hasn't run yet, so `text` shows what the first two rounds made. At the end, the program prints:

```text
cba
```

The new letter always goes to the front, so the word is turned around.

</details>

## Predict
Open [`quiz.txt`](quiz.txt). The questions q1 to q2 show short programs. Work out in your head what they print, and write it down. Only then type one of them into a file of your own, and run it. A wrong guess is useful: it shows you what to look at again.

## Guided practice
Open [`guided.py`](guided.py). It asks what the debugger shows you in `demo.py`. Remove the old breakpoint, set one on `total += points(minutes)`, and write down what you see. Then:

```
py guided.py
```

It says `[ok]` or `[not yet]` for each step, with a hint. At the end it says `All done.` It isn't graded.

## Your turn
**1. A look into a strange program.** [`mystery.py`](mystery.py) calculates something odd. Don't change it. Set a breakpoint on the line `seen.append(total)`, start it with F5, and go from stop to stop. Write what you see into [`debugger_answers.py`](debugger_answers.py). You could work it out on paper, but reading VARIABLES is the exercise. (There's `i ** 2` in it: `i` times `i`, as in 5d.)

**2. A real bug.** [`buggy_average.py`](buggy_average.py) gives a wrong average. Run it, and compare it with what it should print. Then use the method from part 4: watch `i` and `total` in the loop. Which number is never added? There's a second problem, too: what about an empty list? Repair both, and delete the comment with the placeholder.

Check both from the main course folder: `py check.py 5t`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the program runs to its end without stopping | no breakpoint was reached, or you started it with ▶ | is there a red dot? Start with F5 |
| F5 starts another file | the wrong file is open in the editor | click into the file that you want to run |
| you're suddenly in a file that you don't know | F11 went into a function of Python | Shift+F11 gets you out |
| a value is one step behind what you expect | the marked line hasn't run yet | press F10 once, and look again |
| the bug is still there after the change | the file isn't saved, or the guess was wrong | save. Then undo the change, and look again |

If you've been at this for more than 200 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now the rest of [`quiz.txt`](quiz.txt), without looking back. Save, then check from the main course folder: `py check.py 5t`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Your program prints a wrong total. How do you find out why, without changing lines at random?

<details><summary>One good answer</summary>I look for a small input that shows the mistake, and say what each step should give. Then I set a breakpoint in the loop, and compare from stop to stop. The first value that's different shows me where the mistake is. I repair that, and test it again, also with an empty list.</details>

## Stop point
✅ That's the last lesson with new Python for the assessment. Carry on with a project: [5u: a slot machine game](../5u_slots/README.md).

## Optional challenge
Set a breakpoint in `helper`, in mystery.py, and look at the CALL STACK. Then right-click a breakpoint, choose *Edit Breakpoint*, and type the condition `i == 7`. Now it only stops there. (Not graded.)

---
← [5s: A big problem in small functions](../5s_small_functions/README.md) · Next: **[5u: Milestone: the slot machine →](../5u_slots/README.md)**
