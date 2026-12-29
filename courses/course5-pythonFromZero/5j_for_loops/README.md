# 5j: for loops

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5j: for loops**

**Time:** 40–65 min · **Before you start:** [5i: lists](../5i_lists/README.md)

**Ready?** Can you turn the text `"4 8 15"` into a list, and get its first entry? If not, reread [5i](../5i_lists/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5i: a list has 6 entries. Which index does the last one have?
   <details><summary>Answer</summary>5, because the first one has 0. You can also write <code>[-1]</code>.</details>
2. From 5g: is <code>5 &gt;= 5</code> true?
   <details><summary>Answer</summary>Yes: it asks "bigger, or the same?"</details>
3. From 3j: why does one failed login in a log say little, and twenty say a lot?
   <details><summary>Answer</summary>One is a typo. The pattern counts: how many, how fast, from where, and what happened next.</details>

## Why it matters
A log with 40,000 lines: which ones are failed logins? A person gives up after a page. A program does the same small step 40,000 times and doesn't get tired. That's what a loop is for, and it's the main reason to learn programming at all.

## You will be able to
- do something with every entry of a list
- count and add up in a loop
- repeat something a certain number of times

## New words
- **[loop](../../course0-computerFoundations/GLOSSARY.md#loop)**: code that is repeated.
- **[range](../../course0-computerFoundations/GLOSSARY.md#range)**: in Python: a row of numbers to loop over. `range(3)` gives 0, 1 and 2.

## The idea

**1. Once for every entry.** A `for` loop takes the entries of a list, one after the other, and runs the indented lines for each of them:

```python
users = ["ada", "ben", "cleo"]
for user in users:
    print(f"Check the rights of {user}.")
print("Finished.")
```
```text
Check the rights of ada.
Check the rights of ben.
Check the rights of cleo.
Finished.
```

Read it like this: "for each `user` in `users`, do this". `user` is a normal variable. You choose its name. In each round, Python puts the next entry into it. The indentation works like it does with `if` (5h): what's moved to the right belongs to the loop. `Finished.` isn't, so it's printed once, at the end.

**2. Collecting: before, during, after.** To add something up, you need a variable that lives through the whole loop. It always has three parts:

![The loop goes through 4, 0 and 9. total starts with 0, then it's 4, 4 and 13. After the loop, 13 is printed](rounds.svg)

In words: *before* the loop, `total` starts with 0. *In* the loop, every round adds one number: first 4, then 0, then 9. *After* the loop, `total` has the result, 13.

```python
total = 0
for minutes in [4, 0, 9]:
    total += minutes
print(total)
```
```text
13
```

`total += minutes` is short for `total = total + minutes` (5c). There's a `-=`, too. And with an `if` in the loop, you count only the ones that you're looking for:

```python
results = ["ok", "fail", "ok", "fail", "fail"]
fails = 0
for result in results:
    if result == "fail":
        fails += 1
print(f"{fails} of {len(results)} failed.")
```
```text
3 of 5 failed.
```

The line `fails += 1` belongs to the `if`, and the `if` belongs to the loop. So it's indented twice.

**3. A certain number of times: `range`.** When you have no list, but a number, `range` makes the numbers for you:

| You write | You get |
|---|---|
| `range(4)` | 0, 1, 2, 3 |
| `range(1, 4)` | 1, 2, 3 |

It starts at 0 if you say nothing else, and it stops *before* the last number. So `range(4)` gives four numbers, but the 4 isn't one of them.

```python
for n in range(1, 4):
    print(f"192.0.2.{n}")
```
```text
192.0.2.1
192.0.2.2
192.0.2.3
```

## Demo

**Where:** this lesson's folder. **Goal:** go through a list, and collect three things on the way. Open [`demo.py`](demo.py) in VS Code and run it with ▶, or type this in the terminal, from the main course folder:

```powershell
cd courses\course5-pythonFromZero\5j_for_loops
py demo.py
```

```python
line = input("Size of each mail in MB, with spaces between them? ")
total = 0
big = 0
number = 0
for text in line.split():
    size = int(text)
    number += 1
    total += size
    if size > 10:
        big += 1
        print(f"Mail {number} is big: {size} MB")

print(f"{number} mails, {total} MB, {big} of them big")
print(f"Average: {total / number:.1f} MB")

for week in range(1, 4):
    print(f"After week {week}: {total * week} MB")
```

Type `2 14 1 30`. **You should see:**

<!-- typed: 2 14 1 30 -->
```text
Size of each mail in MB, with spaces between them? 2 14 1 30
Mail 2 is big: 14 MB
Mail 4 is big: 30 MB
4 mails, 47 MB, 2 of them big
Average: 11.8 MB
After week 1: 47 MB
After week 2: 94 MB
After week 3: 141 MB
```

* The three variables start with 0, *before* the loop.
* `split` gives texts, so every round makes a number out of one of them (5f).
* `number += 1` counts the rounds. That's how it knows which mail it is.
* The average comes *after* the loop, because only then you have everything.

Watch it in the debugger: put a breakpoint on `size = int(text)`, press `F5`, and then *Continue* again and again. Every time, you're one round further. Look at `total`.

**To start over:** change what you like, and run it again. In GitHub Desktop, *Discard changes* brings the old file back.

## More examples

Loops need some practice, so here are a few more. It helps to write down the variables for each round, one line per round.

**1. The same two steps for every word.** The loop doesn't care what's in the list:

```python
for device in ["router", "tv", "laptop"]:
    print(device, len(device))
```

```text
router 6
tv 2
laptop 6
```

Three entries, so three rounds. In the first round `device` is `"router"`, in the second `"tv"`, and so on.

**2. Looking for one entry.** Is Tom in the building? This is the first try:

```python
for name in ["mia", "tom", "lea"]:
    if name == "tom":
        print("Tom is here.")
    else:
        print("Tom isn't here.")
```

```text
Tom isn't here.
Tom is here.
Tom isn't here.
```

The `else` answers after *each* name, long before all of them were checked. You only know the answer when the loop is over. So remember it in a variable: before, during, after.

```python
found = False
for name in ["mia", "tom", "lea"]:
    if name == "tom":
        found = True
print(f"Tom is here: {found}")
```

```text
Tom is here: True
```

(For a list alone, `"tom" in names` is shorter. The way with the variable works for every other question, too.)

**3. Collect what matters.** Here are four lines from a door system. You want the badges that were refused, in a new list:

```python
log = ["badge-12 open", "badge-40 refused", "badge-07 open", "badge-33 refused"]
refused = []
for line in log:
    parts = line.split()
    if parts[1] == "refused":
        refused.append(parts[0])
print(refused)
```

```text
['badge-40', 'badge-33']
```

It's the same pattern as adding up, only with a list: it starts empty, grows in the loop, and is printed after it. You'll do this again and again with real logs.

**4. Now you.** What does this print? Go round by round.

```python
for n in range(4):
    print(n, "=" * n)
```

<details><summary>Answer</summary>

```text
0
1 =
2 ==
3 ===
```

`range(4)` starts at 0, and a text times 0 is empty. So there's nothing to see behind the 0. And the 4 never comes.

</details>

## Predict

Open [`quiz.txt`](quiz.txt). Its first 3 questions show a short program. Write down what it prints **before** you run anything. A wrong guess is useful: it shows you what to look at again.
When you've written your guess, make a file `try.py`, type the program into it, and run it. Did it do what you thought?

## Guided practice

Open [`guided.py`](guided.py) and run it (`py guided.py`). It goes through the lengths of some passwords. The checks change the list at the top.

The bottom of the file checks your work: `[ok]` means that a step is right, and `[not yet]` comes with a hint. Fill in one gap, save, run it, and look again. You're finished when it says `All done.` It isn't graded, and you don't have to understand the checking part.

## Your turn

Finish [`exercise.py`](exercise.py). Somebody types the number of failed logins for each day, in one line, like `3 0 12 5`. Print:

```
Day 1: 3
Day 2: 0
Day 3: 12
Day 4: 5
Total: 20
Days with 5 or more: 2
Average: 5.0
```

* One line for each day. The number of days isn't fixed: sometimes it's one day, sometimes it's thirty.
* After the loop, three more lines. The average is the total divided by the number of days, with **one** decimal.

Start small. First let the loop print the days, and run it. Then add the total, and run it again. Then the rest.

Check it from the main course folder (`cd ..\..\..` takes you there):

```powershell
py check.py 5j
```

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the total is only the last number | `total = 0` stands *in* the loop, so it starts again in every round | move it above the `for` |
| `Total` is printed on every round | the `print` is indented, so it belongs to the loop | move it to the left |
| `TypeError: unsupported operand type(s) for +=: 'int' and 'str'` | the entries are texts, because they come from `split` | `int(...)` in the loop |
| `NameError: name 'total' is not defined` | there's no value before the first round | `total = 0` above the loop |
| one number too few, or it starts with 0 | `range(5)` is 0 to 4 | `range(1, 6)` |
| `SyntaxError: expected ':'` | the colon at the end of the `for` line is missing | `for user in users:` |

Something else? See [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md). If you've been at this for more than 130 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now answer the other questions in [`quiz.txt`](quiz.txt), without looking back. Save, then check: `py check.py 5j`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does `total = 0` stand above the loop, and not in it?

<details><summary>One good answer</summary>The indented lines run once for each entry. In the loop, the total would be set back to 0 every time, and at the end you'd only have the last number.</details>

## Stop point
✅ Good place to stop, or carry on with [5k: while loops](../5k_while_loops/README.md).

## Optional challenge
Also print the worst day: the highest number of failed logins. You need one more variable, and an `if` that asks "is this one bigger than the biggest so far?" (Not graded.)

---
← [5i: lists](../5i_lists/README.md) · Next: **[5k: while loops →](../5k_while_loops/README.md)**
