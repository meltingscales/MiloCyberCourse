# 5h: if, elif, else

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5h: if, elif, else**

**Time:** 35–60 min · **Before you start:** [5g: comparisons, True and False](../5g_comparisons/README.md)

**Ready?** Can you say for which numbers `n >= 10` is `True`? If not, reread [5g](../5g_comparisons/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5g: what's the difference between <code>=</code> and <code>==</code>?
   <details><summary>Answer</summary>One <code>=</code> stores a value. Two <code>==</code> ask if two values are equal.</details>
2. From 5e: somebody types <code> YES </code>, with spaces and in capitals. How do you make <code>yes</code> of it?
   <details><summary>Answer</summary><code>answer.strip().lower()</code></details>
3. From 2h: a firewall reads its rules from top to bottom. Which one counts?
   <details><summary>Answer</summary>The first one that fits. The rest isn't looked at, so the order matters.</details>

## Why it matters
One failed login is a typo. Ten in a row are an attack. A program that reacts to both in the same way is useless. With `if`, it can do different things in different situations.

## You will be able to
- let a program do something only when a condition is true
- choose between several cases, in the right order
- combine conditions with `and`, `or` and `not`

## New words
- **[condition](../../course0-computerFoundations/GLOSSARY.md#condition)**: a question with a yes-or-no answer that decides what the program does.
- **[indentation](../../course0-computerFoundations/GLOSSARY.md#indentation)**: the spaces at the start of a line. In Python, they show what belongs together.

## The idea

**1. `if`: only when it's true.** Behind `if` comes a question from 5g, and then a colon. The lines below it, moved to the right by 4 spaces, only run if the answer is `True`:

```python
failed = 12
if failed >= 10:
    print("Lock the account.")
    print("Call the user.")
print("Check finished.")
```
```text
Lock the account.
Call the user.
Check finished.
```

The spaces at the start are called **indentation**. They aren't decoration: they tell Python which lines belong to the `if`. The last `print` isn't indented, so it always runs. In VS Code, the Tab key makes the 4 spaces, and after a `:` it does it by itself.

**2. `else` and `elif`: exactly one of them.** `else` means "otherwise". `elif` is short for "else if": another question, when the ones above were `False`:

```mermaid
flowchart TD
    A["degrees = 31"] --> Q1{"degrees >= 35 ?"}
    Q1 -->|"True"| R1["Shut down!"]
    Q1 -->|"False"| Q2{"degrees >= 27 ?"}
    Q2 -->|"True"| R2["Too warm."]
    Q2 -->|"False"| R3["Fine."]
    R1 --> E["go on below"]
    R2 --> E
    R3 --> E
```

In words: Python asks the questions from top to bottom. At the first `True` it runs those lines, and jumps over all the rest. If nothing fits, `else` runs. In Python:

```python
degrees = 31
if degrees >= 35:
    print("Shut down!")
elif degrees >= 27:
    print("Too warm.")
else:
    print("Fine.")
```
```text
Too warm.
```

It's the firewall from 2h again: **the first match wins**, so the order matters. If you asked `>= 27` first, then 40 degrees would be "Too warm.", and nobody would shut anything down. Start with the strictest one.

You can have as many `elif` as you like, and you don't need an `else`. `else` never has a question behind it.

**3. Several questions at once.**

| You write | It's `True` when |
|---|---|
| `a and b` | both are true |
| `a or b` | at least one is true |
| `not a` | `a` is false |

```python
hour = 23
is_admin = True
if is_admin and (hour < 6 or hour >= 22):
    print("An admin login at night. Have a look.")
```
```text
An admin login at night. Have a look.
```

* `and` goes before `or`, like `*` before `+`. With brackets, you don't have to think about it.
* Both sides have to be whole questions: `hour < 6 or hour >= 22`. In English you can say "if the day is Saturday or Sunday", in Python it's `day == "Saturday" or day == "Sunday"`. The short version `day == "Saturday" or "Sunday"` gives no error, and it's always true. That's a nasty trap.
* `is_admin` is `True` or `False` already, so you don't need `== True`.

## Demo

**Where:** this lesson's folder. **Goal:** follow the way through an `if` with three branches. Open [`demo.py`](demo.py) in VS Code and run it with ▶, or type this in the terminal, from the main course folder:

```powershell
cd courses\course5-pythonFromZero\5h_if_else
py demo.py
```

```python
free = int(input("How many percent of the disk are free? "))
is_server = input("Is it a server (yes/no)? ").strip().lower() == "yes"

if free < 5:
    print("RED: free some space now.")
elif free < 20 and is_server:
    print("YELLOW: plan a bigger disk.")
elif free < 10:
    print("YELLOW: tidy up this week.")
else:
    print("GREEN: nothing to do.")

print("Check finished.")
```

Type `15` and `yes`. **You should see:**

<!-- typed: 15 | yes -->
```text
How many percent of the disk are free? 15
Is it a server (yes/no)? yes
YELLOW: plan a bigger disk.
Check finished.
```

Now guess before you run it: what happens with `15` and `no`? With `3` and `yes`? With `8` and `no`?

If you're not sure why a branch runs, put a breakpoint on the first `if`, press `F5`, and go line by line. You'll see how it jumps.

**To start over:** change what you like, and run it again. In GitHub Desktop, *Discard changes* brings the old file back.

## More examples

Skip these if the demo was clear. Otherwise read one, guess, and then look at the output.

**1. No `else`: sometimes nothing happens.** An `if` can stand alone. When the answer is no, Python goes on below it.

```python
minutes_late = 3

if minutes_late > 10:
    print("Send a message.")

print("Go in.")
```

```text
Go in.
```

3 isn't more than 10, so the indented line is skipped. `Go in.` isn't indented, so it's always printed.

**2. The order decides.** The first branch that fits wins, also when a later one would fit better.

```python
size_mb = 900

if size_mb > 10:
    print("too big for a mail")
elif size_mb > 500:
    print("too big for the cloud folder, too")
```

```text
too big for a mail
```

900 is more than 500 as well, but Python never gets there. To repair it, ask for the biggest number first.

**3. When you want more than one answer.** A laptop comes back from a colleague, and it can have several problems at once. Then every problem needs an `if` of its own:

```python
battery = 15
updates_missing = True
sticker = ""

if battery < 20:
    print("Charge it.")
if updates_missing:
    print("Install the updates.")
if sticker == "":
    print("It needs a new sticker.")
```

```text
Charge it.
Install the updates.
It needs a new sticker.
```

With `elif`, you'd only hear about the battery. So ask yourself: do I want *one* of these, or *all that fit*?

**4. Now you.** What does this print with `guest`? And with `Admin`?

```python
role = input("Role? ")

if role == "admin":
    print("all doors")
elif role == "guest":
    print("front door")
else:
    print("no doors")
```

<details><summary>Answer</summary>

With <code>guest</code>: <code>front door</code>. With <code>Admin</code>: <code>no doors</code>, because a big A isn't a small a (5g). <code>input("Role? ").lower()</code> would help.

</details>

## Predict

Open [`quiz.txt`](quiz.txt). Its first 3 questions show a short program. Write down what it prints **before** you run anything. A wrong guess is useful: it shows you what to look at again.
When you've written your guess, make a file `try.py`, type the program into it, and run it. Did it do what you thought?

## Guided practice

Open [`guided.py`](guided.py) and run it (`py guided.py`). It looks at an email, and says what to do with it. The checks change the three values at the top.

The bottom of the file checks your work: `[ok]` means that a step is right, and `[not yet]` comes with a hint. Fill in one gap, save, run it, and look again. You're finished when it says `All done.` It isn't graded, and you don't have to understand the checking part.

## Your turn

Finish [`exercise.py`](exercise.py). It decides what to do about failed logins. Ask for the number of failed logins, and then if it's an admin account (yes or no). Then print **one** of these three words:

| Print | When |
|---|---|
| `LOCK` | 10 or more failed logins |
| `ALERT` | 5 or more. For an admin account, 3 or more are enough |
| `OK` | everything else |

For example, `4` and `yes` give `ALERT`, and `4` and `no` give `OK`.

* `Yes`, `YES` and ` yes ` count as yes. Everything else is a no.
* Try the borders yourself, before the grader does: 2, 3, 4, 5, 9, 10.

Check it from the main course folder (`cd ..\..\..` takes you there):

```powershell
py check.py 5h
```

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `SyntaxError: expected ':'` | the colon at the end of the line is missing | `if failed >= 10:` |
| `IndentationError: expected an indented block after 'if' statement` | the line below the `if` isn't moved to the right | 4 spaces, or Tab |
| `IndentationError: unindent does not match any outer indentation level` | the lines of one block don't start in the same column | the same number of spaces for all of them |
| two words are printed | you have several `if`, and each one is asked | `elif` and `else`: then only one of them runs |
| one branch never runs | a rule above it already fits | the strictest rule first |
| it's always true | `answer == "yes" or "y"` | `answer == "yes" or answer == "y"` |

Something else? See [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md). If you've been at this for more than 120 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now answer the other questions in [`quiz.txt`](quiz.txt), without looking back. Save, then check: `py check.py 5h`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why isn't it the same: two `if` in a row, or an `if` and an `elif`?

<details><summary>One good answer</summary>Two <code>if</code> are two separate questions, so both can run. An <code>elif</code> is only asked when everything above was false, so at most one of them runs.</details>

## Stop point
✅ Good place to stop, or carry on with [5i: lists](../5i_lists/README.md).

## Optional challenge
Add a case: if somebody types a number below 0, print `That can't be right.` Where does this rule belong? (Not graded.)

---
← [5g: comparisons, True and False](../5g_comparisons/README.md) · Next: **[5i: lists →](../5i_lists/README.md)**
