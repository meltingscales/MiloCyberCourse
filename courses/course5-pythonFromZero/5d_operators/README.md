# 5d: Operators

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5d: operators**

**Time:** 30–50 min · **Before you start:** [5c: variables](../5c_variables/README.md)

**Ready?** Can you print the value of a variable in the middle of a sentence? If not, reread [5c](../5c_variables/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5c: <code>a = 5</code>, then <code>b = a</code>, then <code>a = 9</code>. What is <code>b</code>?
   <details><summary>Answer</summary>5. <code>b</code> got the value that <code>a</code> had at that moment, and nobody changed it afterwards.</details>
2. From 5b: why does <code>10 / 5</code> show <code>2.0</code>, and not <code>2</code>?
   <details><summary>Answer</summary><code>/</code> always gives a float, a number with a decimal point.</details>
3. From 2e: what does a port number tell a computer?
   <details><summary>Answer</summary>Which program or service on it the data is for.</details>

## Why it matters
A log says that a break-in took 7384 seconds. Nobody can picture that. "2 hours and 3 minutes" is better, and two small signs, `//` and `%`, do it for you. You'll meet them again whenever things go round in circles, up to the keys of HTTPS.

## You will be able to
- calculate in the right order
- split something into full boxes and a rest
- show an amount of money with two decimals

## New words
- **[operator](../../course0-computerFoundations/GLOSSARY.md#operator)**: a sign that does something with two values, like `+` or `//`.
- **[remainder (mod)](../../course0-computerFoundations/GLOSSARY.md#remainder-mod)**: what's left over after you divide. In Python: `%`.

## The idea

**1. The order is the one from school.** `*` and `/` go before `+` and `-`. Brackets go first. The signs are called **operators**:

```python
print(2 + 3 * 4)
print((2 + 3) * 4)
print(10 ** 3)
```
```text
14
20
1000
```

`**` is "to the power of": `10 ** 3` is 10 × 10 × 10. When you aren't sure about the order, write brackets. They cost nothing.

**2. Full boxes, and what's left.** You have 17 laptops, and 5 fit into a box. How many full boxes is that, and how many laptops are left over? A calculator says 3.4, which doesn't help. Python has an operator for each question:

![17 laptops in boxes of 5: three full boxes, that's 17 // 5, and two left over, that's 17 % 5](boxes.svg)

In words: `17 // 5` is 3, the full boxes. `17 % 5` is 2, the rest. The `%` has nothing to do with percent. It's called the **remainder**, or *modulo*.

This is a clock, too. 15 o'clock is `15 % 12`, so 3 on the dial. (If you did [E1](../../trackE-crypto/E1_clock/README.md), this is E1's clock: `%` is "mod".)

**3. What it's good for.**

| Question | In Python |
|---|---|
| 200 minutes: how many full hours? | `200 // 60` gives `3` |
| ...and how many minutes on top? | `200 % 60` gives `20` |
| Is a number even? | `n % 2` is `0` |
| The last digit of 4718? | `4718 % 10` gives `8` |

**4. Money: two decimals.** Because of the floats from 5b, `3 * 19.99` shows `59.97`, but `3 * 1.1` shows `3.3000000000000003`. In an f-string, write `:.2f` behind the value. That means "show it with 2 digits after the point":

```python
price = 1.1
print(f"{3 * price}")
print(f"{3 * price:.2f}")
print(f"{5:.2f}")
```
```text
3.3000000000000003
3.30
5.00
```

It only changes what you *see*. The variable keeps its value. `:.1f` gives one digit, and so on. You'll use this for every price and average from now on.

## Demo

**Where:** this lesson's folder. **Goal:** turn a number of seconds into something that people can read. Open [`demo.py`](demo.py) in VS Code and run it with ▶, or type this in the terminal, from the main course folder:

```powershell
cd courses\course5-pythonFromZero\5d_operators
py demo.py
```

```python
seconds = 7384
minutes = seconds // 60
rest = seconds % 60
print(f"{seconds} seconds are {minutes} minutes and {rest} seconds.")

hours = minutes // 60
minutes = minutes % 60
print(f"That's {hours} h {minutes} min {rest} s.")

files = 48
print(f"{files / hours:.1f} files per hour")
```

**You should see:**

```text
7384 seconds are 123 minutes and 4 seconds.
That's 2 h 3 min 4 s.
24.0 files per hour
```

* 60 seconds fit into a minute. `//` counts the full minutes, and `%` gives the seconds that are left.
* Then the same trick again, from minutes to hours. The order matters: `hours` is calculated first, because the next line changes `minutes`.
* `:.1f` shows one digit after the point.

Change `seconds` to `59`, and to `3600`. Are the lines still right?

**To start over:** change what you like, and run it again. In GitHub Desktop, *Discard changes* brings the old file back.

## More examples

You don't need these for the exercise. They're here if you'd like to see the operators at work a few more times.

**1. An average needs brackets.** Two tickets took 4 and 8 minutes:

```python
print(4 + 8 / 2)
print((4 + 8) / 2)
```

```text
8.0
6.0
```

Without the brackets, Python divides only the 8. The average is 6. So add up first, in brackets, and then divide.

**2. When it fits exactly, and when it doesn't fit at all.** Boxes for 6 bottles, with 18 bottles, and then with 4:

```python
print(18 // 6, 18 % 6)
print(4 // 6, 4 % 6)
```

```text
3 0
0 4
```

18 bottles make 3 full boxes, and nothing is left. 4 bottles don't fill any box, so all 4 are left. That's no error: 0 is a good answer.

**3. Taking turns.** Three backup disks are used one after the other, numbers 0, 1 and 2. Which one is it on day 10?

```python
print(8 % 3)
print(9 % 3)
print(10 % 3)
print(11 % 3)
```

```text
2
0
1
2
```

With `% 3`, the result goes 0, 1, 2, and then starts again at 0. It's never 3. On day 10, take disk 1. People use this for everything that goes in a circle, for example who's on duty.

**4. How long does the download take?** 700 MB, at 12 MB per second:

```python
size = 700
speed = 12
print(f"{size / speed} seconds")
print(f"{size / speed:.1f} seconds")
```

```text
58.333333333333336 seconds
58.3 seconds
```

Nobody wants to read the first line. `:.1f` keeps one digit.

**5. Now you.** A program tries one PIN per second. How many full days does it need for all PINs with 4 digits, and for all with 6 digits? (There are `10 ** 4` and `10 ** 6` of them.)

```python
day = 24 * 60 * 60
print(10 ** 4 // day)
print(10 ** 6 // day)
```

<details><summary>Answer</summary>

```text
0
11
```

A day has 86,400 seconds. 10,000 PINs are done before the first day is over, so it's 0 full days. Two more digits make it 100 times as many, and it takes more than 11 days. That's why length helps.

</details>

## Predict

Open [`quiz.txt`](quiz.txt). Its first 3 questions show a short program. Write down what it prints **before** you run anything. A wrong guess is useful: it shows you what to look at again.
When you've written your guess, make a file `try.py`, type the program into it, and run it. Did it do what you thought?

## Guided practice

Open [`guided.py`](guided.py) and run it (`py guided.py`). You order security keys: small sticks for logging in. They come in packs, and there's tax on them.

The bottom of the file checks your work: `[ok]` means that a step is right, and `[not yet]` comes with a hint. Fill in one gap, save, run it, and look again. You're finished when it says `All done.` It isn't graded, and you don't have to understand the checking part.

## Your turn

Finish [`exercise.py`](exercise.py). It's the end of a day at the help desk. The first three lines stay:

```python
minutes = 500
tickets = 40
rate = 21.5
```

Print these three lines:

```
Working time: 8 h 20 min
Per ticket: 12.5 min
Pay: 179.17
```

* The time: full hours, and the minutes that are left.
* Per ticket: `minutes` divided by `tickets`, with **one** decimal.
* The pay: the `rate` is per *hour*, and you have minutes. With **two** decimals. Use the real time, not only the full hours.

The grader tries other values, too.

Check it from the main course folder (`cd ..\..\..` takes you there):

```powershell
py check.py 5d
```

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `8.333333333333334 h` | `/` gives the exact result | `//` for full hours |
| the pay is a bit too low, 172.00 | you used the full hours, so the 20 minutes are gone | `minutes / 60`, with one slash |
| `ZeroDivisionError: division by zero` | you divided by 0, and nobody can | look at the value of the variable below the `/` |
| `ValueError: Invalid format specifier` | something is wrong behind the `:` in the f-string | `{total:.2f}`, with a point and an f |
| `TypeError: unsupported operand type(s)` | one of the two values is a text | no quotes around numbers |

Something else? See [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md). If you've been at this for more than 100 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now answer the other questions in [`quiz.txt`](quiz.txt), without looking back. Save, then check: `py check.py 5d`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Somebody has 130 minutes. Why isn't `130 / 60` the best answer for "how many hours and minutes is that"?

<details><summary>One good answer</summary>It gives 2.1666, and nobody says that. <code>130 // 60</code> gives the 2 full hours, and <code>130 % 60</code> the 10 minutes that are left.</details>

## Stop point
✅ Good place to stop, or carry on with [5e: input](../5e_input/README.md).

## Optional challenge
Pay a price with as few coins as possible: `cents = 87`, and coins of 50, 20, 10, 5, 2 and 1. Use only `//` and `%`. (Not graded.)

---
← [5c: variables](../5c_variables/README.md) · Next: **[5e: input →](../5e_input/README.md)**
