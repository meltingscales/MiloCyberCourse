# 9f: Spot the fraud with Benford's law

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9f: spot the fraud with Benford's law**

**Time:** 50–80 min · **Before you start:** [9e: leaked passwords](../9e_passwords/README.md)

**Ready?** Can you say what share 3 of 12 is, and print it with a percent sign? If not, reread part 4 of [9e](../9e_passwords/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9e: why does <code>Summer2026!</code> fall quickly, although it has many bits?
   <details><summary>Answer</summary>The bits count as if every sign was random. Attackers try words with years and symbols first.</details>
2. From 9c: what is a threshold, and what happens if it's too low?
   <details><summary>Answer</summary>The number from which on a rule raises an alarm. If it's too low, normal things raise alarms too, and nobody looks any more.</details>
3. From 3j: why do you have to know what's normal, before you look for attacks in a log?
   <details><summary>Answer</summary>Strange means different from normal. Without that picture, you don't see the difference.</details>

## Why it matters
Fraud doesn't need a hacker. A person with a normal account who types in numbers that aren't true is enough. Auditors use the idea of this lesson as a first filter. It's also the pattern behind a lot of detection: know what normal looks like, measure the distance, and look at what's far away.

## You will be able to
- compare what you count with what you'd expect
- turn "looks strange" into one number
- say what a flag proves, and what it doesn't

## New words
- **[Benford's law](../../course0-computerFoundations/GLOSSARY.md#benfords-law)**: in many real lists of amounts, the first digit is a 1 much more often than a 9.
- **[mean absolute deviation](../../course0-computerFoundations/GLOSSARY.md#mean-absolute-deviation)**: the average distance between what you expected and what you counted.

## The idea

**1. First digits aren't fair.** Take a list of real amounts: bills, populations, sizes of files. You'd guess that each digit from 1 to 9 comes first equally often. It doesn't:

![Bars for the digits 1 to 9. The bars of Benford's law fall from 30 percent for the 1 to 5 percent for the 9. The bars of invented numbers are small for the 1 and highest for 4 to 7](first-digits.svg)

In words: about 30 percent start with a 1, and only about 5 percent with a 9. That's [Benford's law](../../course0-computerFoundations/GLOSSARY.md#benfords-law). People who invent numbers don't know that. They spread them "randomly", and like the middle.

Why? Think of something that grows. From 100 to 200 it has to double, and all that time the first digit is 1. From 900 to 1,000 it only needs a little, and the 9 is gone. The formula for it is ready for you to use:

```python
math.log10(1 + 1 / d)       # d = 1: 0.301,  d = 9: 0.046
```

It works for amounts that go over several sizes, from a few dollars to thousands. It doesn't work for body heights, phone numbers, or prices that always end up between 20 and 30.

**2. Shares, not counts.** One employee has 90 bills, and another one 110. To compare them, divide by the number: `digits.count(d) / len(digits)`. The digit itself comes from the text of the amount: the first character that is one of 1 to 9. So `0.07` counts as 7, and the `0` and the point are skipped. Go through all nine digits with `range(1, 10)`, so that a digit that never comes up has a 0 and isn't missing.

**3. One number for "how far away?"** Now you have nine expected shares and nine counted ones, for each person. Take the distance for each digit, and then the average of the nine distances. That's the [mean absolute deviation](../../course0-computerFoundations/GLOSSARY.md#mean-absolute-deviation), or MAD. "Absolute" means that the sign doesn't matter: `abs(-0.3)` is `0.3`. Otherwise too much here and too little there would cancel each other out.

A small example, with three colors instead of nine digits:

| | expected | street B | distance |
|---|---|---|---|
| green | 0.50 | 0.20 | 0.30 |
| yellow | 0.10 | 0.10 | 0.00 |
| red | 0.40 | 0.70 | 0.30 |

(0.30 + 0.00 + 0.30) / 3 = **0.2**. Zero would mean: exactly as expected.

**4. A flag isn't a proof.** Everybody above a threshold gets a flag, like in 9c. In our data the honest ones are below 0.04, and the threshold is 0.06. A flag means: *look at these bills by hand.* Maybe this person always books the same hotel for 340 dollars. Few numbers are also a reason: with ten bills, the shares jump around, whoever wrote them. You accuse nobody because of a formula.

## Demo

**Where:** this lesson's folder. **Goal:** see the law appear, and calculate a distance. Run `py demo.py`. **You should see:**

```text
the first ones: [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048]
  1  expected  30.1%   counted  30.0%
  2  expected  17.6%   counted  18.0%
  3  expected  12.5%   counted  12.0%
  4  expected   9.7%   counted  10.0%
  5  expected   7.9%   counted   8.0%
  6  expected   6.7%   counted   6.5%
  7  expected   5.8%   counted   5.5%
  8  expected   5.1%   counted   5.5%
  9  expected   4.6%   counted   4.5%
street A [0.02, 0.02, 0.0] average distance: 0.013
street B [0.3, 0.0, 0.3] average distance: 0.2
```

Nobody arranged those numbers. (`2 ** n` is 2 times itself, n times.) Change the 2 into a 3, and run it again. Does the law still hold?

## More examples

You can skip these. If the average distance is still just a formula for you, the first two will help.

**1. Why `abs`?** The expected shares of tickets by phone, mail and chat, and those of one week:

```python
expected = [0.40, 0.40, 0.20]
counted = [0.65, 0.15, 0.20]
pairs = list(zip(expected, counted))
print(round(sum(c - e for e, c in pairs) / 3, 3))
print(round(sum(abs(c - e) for e, c in pairs) / 3, 3))
```

```text
0.0
0.167
```

There are far too many phone calls and far too few mails, +0.25 and -0.25. Without `abs`, they cancel each other out, and the week looks perfect. With it, you see that something is off.

(`zip` makes pairs from two lists: the first ones together, then the second ones, and so on.)

**2. Counts mislead, shares don't.** Two people, and how many of their bills start with a 1:

```python
for name, ones, bills in [("mia", 12, 40), ("tom", 18, 120)]:
    print(f"{name}: {ones} of {bills} = {ones / bills:.0%}")
```

```text
mia: 12 of 40 = 30%
tom: 18 of 120 = 15%
```

Tom has more of them, 18 and not 12. But it's Mia who is close to the expected 30%.

**3. Few numbers jump around.** Chance picks some numbers from a list that follows the law perfectly. How many of them start with a 1?

```python
import random

numbers = [2 ** n for n in range(200)]
rng = random.Random(5)
for size in [10, 10, 10, 2000, 2000, 2000]:
    picked = [rng.choice(numbers) for i in range(size)]
    ones = [n for n in picked if str(n)[0] == "1"]
    print(f"{size} numbers: {len(ones) / size:.0%}")
```

```text
10 numbers: 10%
10 numbers: 30%
10 numbers: 10%
2000 numbers: 30%
2000 numbers: 29%
2000 numbers: 29%
```

With 10 numbers, the share is somewhere, and nobody has cheated. With 2,000, it's close to 30% each time. So before you look at a distance, look at how many numbers there are.

**4. An honest reason.** Somebody's bills have far too many 3s. You look at them by hand:

```python
from collections import Counter

bills = [340, 25, 340, 118, 340, 340, 72, 340, 15, 340]
print(Counter(bills).most_common(1))
```

```text
[(340, 6)]
```

It's always the same amount: a hotel, twice a month. The formula was right that the digits are unusual, and it says nothing about the reason. That's why there's a person behind the flag.

**5. Now you.** Calculate the average distance on paper. Is it above a threshold of 0.06?

| | expected | counted |
|---|---|---|
| small | 0.70 | 0.55 |
| medium | 0.20 | 0.25 |
| large | 0.10 | 0.20 |

<details><summary>Answer</summary>

The distances are 0.15, 0.05 and 0.10. Together that's 0.30, and divided by 3 it's **0.1**. So it's above the threshold, and somebody should take a look.

</details>

## Your turn

[`expenses.csv`](expenses.csv) has a year of expense claims from nine people. One of them invents the amounts. Fill in the six functions in [`benford.py`](benford.py). They build on each other, so go from top to bottom, and try each one at the end of the file with a small list and `print(...)` before you go on. (Delete these lines afterwards.)

`suspects` gives back pairs of a name and a MAD, highest first: 9b's sorting again.

Run `py benford.py`. Who is it? Look at that person's column first: which digits are missing, and which ones are there too often? Then check: `py check.py 9f`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `KeyError: 9` | a digit that never came up isn't in your dictionary | go through `range(1, 10)`, and not through what you found |
| `range(1, 9)` | it stops before the 9 | `range(1, 10)` |
| the MAD is 0 or negative for everybody | without `abs`, plus and minus cancel each other out | `abs(counted - expected)` |
| `0.07` gives the digit 0 | you took the first character | the first one that is in `"123456789"` |
| `ZeroDivisionError` | an empty list of amounts | nothing to compare: look at how you built the groups |

If you've been at this for more than 160 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py 9f`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Your program flags a colleague. The boss wants to talk to them right away. What do you say?

<details><summary>One good answer</summary>The program says that the numbers look unusual, and nothing more. There can be a harmless reason, like many bookings with a fixed price. First somebody compares some of the claims with the real receipts, quietly. If those are fine, it was a false alarm, and nobody was accused.</details>

## Stop point
✅ Good place to stop, or carry on with [9g: pandas](../9g_pandas/README.md).

## Optional challenge
Take the sizes of all files in your Downloads folder (`path.stat().st_size` for each `path in Path(...).iterdir()`), and look at their first digits. (Not graded.)

---
← [9e: leaked passwords](../9e_passwords/README.md) · Next: **[9g: pandas →](../9g_pandas/README.md)**
