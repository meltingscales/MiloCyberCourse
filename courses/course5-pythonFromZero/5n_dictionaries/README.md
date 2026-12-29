# 5n: Dictionaries

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5n: dictionaries**

**Time:** 45–70 min · **Before you start:** [5m: Parameters and return values](../5m_return_values/README.md)

**Ready?** Can you write a function that gives a value back? If not, reread [5m](../5m_return_values/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5m: a function has no <code>return</code>. What does it give back?
   <details><summary>Answer</summary><code>None</code>.</details>
2. From 5i: how do you get the first thing in a list called <code>names</code>?
   <details><summary>Answer</summary><code>names[0]</code>. The numbers start at 0.</details>
3. From 2d: what does DNS do?
   <details><summary>Answer</summary>It finds the address that belongs to a name.</details>

## Why it matters
DNS looks up an address by its name. A phone list looks up a number by a name. Programs do that all the time: how many failed logins does *this* account have? In a list you'd have to search from the start. A dictionary goes directly to the right place.

## You will be able to
- store values under a name, and look them up
- deal with names that aren't there
- count how often things appear, which is the heart of many security tools

## New words
- **[dictionary](../../course0-computerFoundations/GLOSSARY.md#dictionary)**: a collection of pairs. Each **key** leads to a **value**.

## The idea
**1. A key leads to a value.** You write a dictionary with `{ }`, and each pair as `key: value`:

```python
places = {"printer": "floor 2", "scanner": "floor 1"}
print(places["scanner"])        # floor 1
places["server"] = "basement"   # a new key: adds a pair
places["printer"] = "floor 3"   # a key that's there: changes its value
print(len(places))              # 3
```

![Three keys, printer, scanner and server, each with its value. An arrow leads from scanner to floor 1](keys.svg)

In words: a list has numbers for its places, 0, 1, 2. A dictionary has names. You give the key in `[ ]`, and get its value. Each key exists only once. The way back, from a value to its key, doesn't exist.

**2. What if the key isn't there?** `places["toaster"]` stops the program with a `KeyError`. There are two ways to be careful:

```python
if "toaster" in places:                   # is there such a key?
    print(places["toaster"])

print(places.get("toaster", "unknown"))   # the value, or "unknown"
```

**3. Counting.** This is the pattern to remember. Start with an empty dictionary, and add 1 for each thing that you see:

```python
counts = {}
for name in ["tea", "milk", "tea"]:
    counts[name] = counts.get(name, 0) + 1
```

| Round | `name` | `counts.get(name, 0)` | `counts` afterwards |
|---|---|---|---|
| 1 | tea | 0, it isn't there yet | `{'tea': 1}` |
| 2 | milk | 0 | `{'tea': 1, 'milk': 1}` |
| 3 | tea | 1 | `{'tea': 2, 'milk': 1}` |

Read the line from right to left: take the old number (or 0), add 1, and store it.

**4. A loop goes over the keys.**

```python
for name in counts:                  # the keys, in the order in which they came in
    print(name, counts[name])

for name, number in counts.items():  # both at once
    print(name, number)

for name in sorted(counts):          # the keys, in alphabetical order
    print(name, counts[name])
```

`sorted` gives back a new list, and works for lists too. The dictionary itself stays as it is.

## Demo
Read [`demo.py`](demo.py), and then run it with `py demo.py`:

```text
ssh uses port 22
{'ssh': 22, 'http': 80, 'https': 443}
False
not in the list
shop -> {'shop': 1}
bank -> {'shop': 1, 'bank': 1}
shop -> {'shop': 2, 'bank': 1}
friend -> {'shop': 2, 'bank': 1, 'friend': 1}
shop -> {'shop': 3, 'bank': 1, 'friend': 1}
bank -> {'shop': 3, 'bank': 2, 'friend': 1}
bank: 2
friend: 1
shop: 3
```

Line by line:

* `ports["ssh"]` looks up one value. `ports["https"] = 443` adds a pair, and you see it at the end of the next line.
* `"telnet" in ports` asks for a key. The answer is a boolean, as in 5g.
* `ports.get(...)` finds no telnet, and gives back the text that you prepared.
* The loop counts senders. Follow the arrows: in each round, one number grows, or a new key appears.
* The last loop prints the result in alphabetical order. The braces in the f-string can hold a look-up too.

## Predict
Open [`quiz.txt`](quiz.txt). The questions q1 to q3 show short programs. Work out in your head what they print, and write it down. Only then type one of them into a file of your own, and run it. A wrong guess is useful: it shows you what to look at again.

## Guided practice
Open [`guided.py`](guided.py). It's a phone list, and then a count of booked rooms. Fill one gap, save, and run it:

```
py guided.py
```

It says `[ok]` or `[not yet]` for each step, with a hint. At the end it says `All done.` It isn't graded.

## Your turn
Open [`exercise.py`](exercise.py). Many failed logins on one account can mean that somebody is guessing its password (3j). Count them, list the accounts above a limit, and find the one with the most.

```
py exercise.py
```

Check it from the main course folder: `py check.py 5n`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `KeyError: 'toaster'` | there's no such key. The error names it | check it with `in`, or use `.get` |
| every count is 1 | you store 1 each time, and don't add | `counts.get(name, 0) + 1` |
| `TypeError: 'type' object does not support item assignment` | you wrote `dict[...] = ...` | `dict` is the name of the type. Use the name of your variable |
| Kim and kim are counted apart | they're two different keys | `.lower()`, before you count |
| `ValueError: too many values to unpack` | a loop with two names, but without `.items()` | `for name, number in counts.items():` |

If you've been at this for more than 140 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now the rest of [`quiz.txt`](quiz.txt), without looking back. Save, then check from the main course folder: `py check.py 5n`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You count how often each name appears in a list. Why do you need <code>.get(name, 0)</code>, and not just <code>counts[name]</code>?

<details><summary>One good answer</summary>When a name comes for the first time, it isn't in the dictionary yet, and counts[name] would stop with a KeyError. get gives 0 instead, and 0 + 1 is right for the first time.</details>

## Stop point
✅ Good place to stop, or carry on with [5o: Tuples and sets](../5o_tuples_sets/README.md).

## Optional challenge
Count how often each letter appears in a sentence. A `for` loop over a text gives you one letter after the other. (Not graded.)

---
← [5m: Parameters and return values](../5m_return_values/README.md) · Next: **[5o: Tuples and sets →](../5o_tuples_sets/README.md)**
