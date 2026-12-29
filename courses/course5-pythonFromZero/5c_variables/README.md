# 5c: Variables

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5c: variables**

**Time:** 30–45 min · **Before you start:** [5b: numbers and text](../5b_numbers_and_text/README.md)

**Ready?** Can you say what `"4" + "4"` gives, and why? If not, reread [5b](../5b_numbers_and_text/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5b: what does <code>len("cable")</code> give you?
   <details><summary>Answer</summary>5: it counts the characters of the text.</details>
2. From 5a: how do you print a text and a number next to each other?
   <details><summary>Answer</summary>With a comma: <code>print("Room", 12)</code>. Python puts a space in between.</details>
3. From 3j: which four questions does a good line in a log answer?
   <details><summary>Answer</summary>When, what, who, and from where.</details>

## Why it matters
A log line like `kim failed 4 times from 192.0.2.15` is always the same sentence with other values. The parts that change need a place. In a spreadsheet that's a cell. In a program, it's a variable.

## You will be able to
- keep a value under a name, and use it again
- change it, and say what the old value was
- put values into the middle of a text

## New words
- **[variable](../../course0-computerFoundations/GLOSSARY.md#variable)**: a name that holds a value.
- **[assignment](../../course0-computerFoundations/GLOSSARY.md#assignment)**: the line that gives a variable its value: `name = value`.
- **[f-string](../../course0-computerFoundations/GLOSSARY.md#f-string)**: a text with an `f` in front, in which `{name}` is replaced by a value.

## The idea

**1. A name for a value.** You've seen this in 4a: `desk = 12`. Such a name with a value is called a **variable**, and you make it with one `=`:

```python
device = "LAPTOP-07"
failed = 3
print(device, failed)
```
```text
LAPTOP-07 3
```

Read `=` from right to left: "take 3, and store it under the name `failed`". It isn't the "equals" from school. That line is called an **assignment**. Afterwards the name, *without quotes*, stands for the value. `print("failed")` with quotes would print the word.

**2. Good names.** A name has letters, digits and `_`, no spaces, and it doesn't start with a digit. Capitals count: `Failed` and `failed` are two names. By habit, Python people write small letters and `_`: `failed_logins`. Choose a name that says what's in it. You're the one who has to read it next month.

You have to make a variable *before* you use it, because Python reads from the top. If you use a name that isn't there yet, or spell it differently, you get a `NameError`.

**3. Changing it.** Give it a new value, and the old one is gone. The new value may be calculated from the old one:

![failed holds 3. The line failed = failed + 1 takes the 3, adds 1, and stores 4 under the same name](variable.svg)

In words: Python first does the right side, `failed + 1`, with the old value. That's 4. Then it stores the 4 under the name `failed`. The 3 is forgotten.

Here's a difference from a spreadsheet. A cell with a formula follows along when another cell changes. A variable doesn't. It keeps the value it got at that moment:

```python
price = 10
total = price * 2
price = 50
print(total)
```
```text
20
```

`total` was calculated when `price` was 10. Nobody told Python to do it again.

**4. Values in the middle of a text.** Put an `f` directly in front of the quotes. Then Python replaces everything in `{ }` by its value. This is an **f-string**:

```python
user = "kim"
failed = 4
print(f"{user} failed {failed} times.")
print(f"One more, and it's {failed + 1}.")
```
```text
kim failed 4 times.
One more, and it's 5.
```

Compare it with commas: there you always get a space between the parts. In an f-string you decide about every space and dot. If you forget the `f`, you see the `{user}` itself on the screen.

## Demo

**Where:** this lesson's folder. **Goal:** follow two variables through a program. Open [`demo.py`](demo.py) in VS Code and run it with ▶, or type this in the terminal, from the main course folder:

```powershell
cd courses\course5-pythonFromZero\5c_variables
py demo.py
```

```python
ticket = 1041
status = "open"
print(f"Ticket {ticket} is {status}.")

status = "closed"
print(f"Ticket {ticket} is {status}.")

ticket = ticket + 1
status = "open"
print(f"Next: ticket {ticket}, {status}.")
```

**You should see:**

```text
Ticket 1041 is open.
Ticket 1041 is closed.
Next: ticket 1042, open.
```

* The first two `print` lines are exactly the same. The output is different, because `status` changed in between.
* `ticket = ticket + 1` takes 1041, adds 1, and stores it again.

You can also look at the values while it runs, like in [4h](../../course4-devEnvironment/4h_debugger/README.md): put a breakpoint on the first `print`, start with `F5`, and go on line by line. The variables are on the left.

**To start over:** change what you like, and run it again. In GitHub Desktop, *Discard changes* brings the old file back.

## More examples

Optional: a few more programs with variables. In each one, say out loud what's stored under each name after every line.

**1. One name, used three times.** The server gets a new name next month? Then you change one line, and not three.

```python
server = "FILES-02"
print(f"{server} will be off tonight.")
print(f"Please close your files on {server}.")
print(f"{server} is back at 22:00.")
```

```text
FILES-02 will be off tonight.
Please close your files on FILES-02.
FILES-02 is back at 22:00.
```

**2. Calculated, but not stored.** Three mice were given away. Why are there still 10?

```python
mice = 10
mice - 3
print(mice)
```

```text
10
```

The second line calculates 7, and then forgets it, because there's no `=`. Python gives no error. This is right:

```python
mice = 10
mice = mice - 3
print(mice)
```

```text
7
```

**3. A typo makes a new variable.** There's an `s` missing here:

```python
users = 5
user = users + 1
print(users)
```

```text
5
```

Now there are two variables: `users` with 5, and `user` with 6. If a number doesn't change although you changed it, compare the names letter by letter.

**4. Keep the old value.** A printer gets a new address. Before you replace the value, store it under a second name:

```python
address = "192.0.2.31"
old_address = address
address = "192.0.2.88"
print(f"Printer moved from {old_address} to {address}.")
```

```text
Printer moved from 192.0.2.31 to 192.0.2.88.
```

`old_address` got the value that `address` had at that moment. It doesn't follow along later.

**5. Now you.** Mia and Tom want to swap desks. What does this print?

```python
desk_1 = "mia"
desk_2 = "tom"
desk_1 = desk_2
desk_2 = desk_1
print(f"{desk_1}, {desk_2}")
```

<details><summary>Answer</summary>

```text
tom, tom
```

After the third line, `desk_1` is `tom`, and `mia` is gone. So the fourth line can only give `tom` back. It works with a third name, as in example 4: first `old = desk_1`, then `desk_1 = desk_2`, and then `desk_2 = old`.

</details>

## Predict

Open [`quiz.txt`](quiz.txt). Its first 3 questions show a short program. Write down what it prints **before** you run anything. A wrong guess is useful: it shows you what to look at again.
When you've written your guess, make a file `try.py`, type the program into it, and run it. Did it do what you thought?

## Guided practice

Open [`guided.py`](guided.py) and run it (`py guided.py`). It's about a printer that needs paper. The checks also run your lines with other values, so use the *names*, not the values.

The bottom of the file checks your work: `[ok]` means that a step is right, and `[not yet]` comes with a hint. Fill in one gap, save, run it, and look again. You're finished when it says `All done.` It isn't graded, and you don't have to understand the checking part.

## Your turn

Finish [`exercise.py`](exercise.py). The first three lines are there already, and stay as they are:

```python
user = "kim"
address = "192.0.2.15"
failed = 4
```

1. Print this line, with the three variables in an f-string:
   ```
   kim failed 4 times from 192.0.2.15.
   ```
2. Then there's one more failed login. Change `failed`: the old value plus 1.
3. Print the last line, with a new calculation: every try costs the attacker 3 seconds, so show `failed` times 3:
   ```
   Now it's 5 times, and that took 15 seconds.
   ```

**The grader also runs your program with other values** in the first three lines. That's the idea of variables: change one place, and the rest is still right.

Check it from the main course folder (`cd ..\..\..` takes you there):

```powershell
py check.py 5c
```

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `NameError: name 'faild' is not defined. Did you mean: 'failed'?` | a typo in the name, or you use it above the line that makes it | copy the name exactly, and look at the order |
| you see `{user}` on the screen | the `f` is missing | `f"..."` |
| you see `user` in place of `kim` | the name is in quotes, so it's a text | take the quotes away, or use `{user}` in an f-string |
| `SyntaxError: invalid syntax` at `failed logins = 4` | a space in the name | `failed_logins` |
| the grader says: with user = 'mia' ... | you typed a value by hand somewhere | use the variable's name there |

Something else? See [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md). If you've been at this for more than 90 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now answer the other questions in [`quiz.txt`](quiz.txt), without looking back. Save, then check: `py check.py 5c`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

In a spreadsheet, B1 has the formula `=A1*2`. In a program, you write `b = a * 2`. Then `a` changes. What's the difference?

<details><summary>One good answer</summary>The cell follows, because the formula stays in it. The variable <code>b</code> keeps its old value. If you want a new one, you have to calculate it again.</details>

## Stop point
✅ Good place to stop, or carry on with [5d: operators](../5d_operators/README.md).

## Optional challenge
Swap the values of two variables `a` and `b`. You need a third one, like a free table when you swap two boxes. (Not graded.)

---
← [5b: numbers and text](../5b_numbers_and_text/README.md) · Next: **[5d: operators →](../5d_operators/README.md)**
