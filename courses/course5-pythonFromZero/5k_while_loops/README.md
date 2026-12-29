# 5k: while loops

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5k: while loops**

**Time:** 35–60 min · **Before you start:** [5j: for loops](../5j_for_loops/README.md)

**Ready?** Can you write a loop that adds up a list of numbers? If not, reread [5j](../5j_for_loops/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5j: which numbers does <code>range(1, 4)</code> give?
   <details><summary>Answer</summary>1, 2 and 3. It stops before the 4.</details>
2. From 5h: when is <code>a and b</code> true, and when is <code>a or b</code>?
   <details><summary>Answer</summary><code>and</code>: when both are true. <code>or</code>: when at least one is.</details>
3. From 1a: a command in the terminal doesn't stop. Which keys end it?
   <details><summary>Answer</summary><code>Ctrl+C</code></details>

## Why it matters
Your phone asks for the PIN again if it's wrong, but not forever: after a few tries it locks. It doesn't know in advance how often it will ask. For that you need a loop that goes on *as long as* something is true, and a good reason to stop.

## You will be able to
- repeat something until a condition is no longer true
- ask again until the answer is right
- stop a program that never ends, and say why it didn't

## New words
- **[infinite loop](../../course0-computerFoundations/GLOSSARY.md#infinite-loop)**: a loop that never ends, because its condition never becomes false.
- **[break](../../course0-computerFoundations/GLOSSARY.md#break)**: leaves the loop at once.

## The idea

**1. As long as it's true.** `while` looks like `if`, but it goes back up and asks again:

```mermaid
flowchart TD
    A["gb = 10"] --> Q{"gb < 50 ?"}
    Q -->|"True"| B["print, then double gb"] --> Q
    Q -->|"False"| E["go on below the loop"]
```

In words: Python asks the question. If it's `True`, the indented lines run, and then Python goes back to the question. At the first `False`, it goes on below the loop.

```python
gb = 10
while gb < 50:
    print(f"{gb} GB used")
    gb = gb * 2
print(f"Now it's {gb}.")
```
```text
10 GB used
20 GB used
40 GB used
Now it's 80.
```

The question is only asked *between* the rounds, not in the middle of one. That's why it ends with 80, and not with 50.

**2. The loop that never ends.** Something in the loop has to change the answer to the question. If you forget the line `gb = gb * 2`, then `gb` is always 10, and it prints forever. That's an **infinite loop**. It happens to everybody. Press `Ctrl+C` in the terminal: Python stops, and shows a `KeyboardInterrupt`. Nothing is broken.

**3. Ask until it's right: `while True` and `break`.** Often you only know *in the middle* of a round if you're finished. Then you write a loop that would go on forever, and leave it with `break`:

<!-- typed: maybe | yes -->
```python
while True:
    answer = input("Delete the old logs (yes/no)? ")
    if answer == "yes" or answer == "no":
        break
    print("Please type yes or no.")
print(f"You said {answer}.")
```
```text
Delete the old logs (yes/no)? maybe
Please type yes or no.
Delete the old logs (yes/no)? yes
You said yes.
```

`break` jumps out of the loop at once, to the first line below it. The rest of the round is skipped. You can use `break` in a `for` loop, too.

**4. `for` or `while`?**

| You know... | Use |
|---|---|
| the list, or how many times | `for` |
| only when to stop | `while` |

You can combine a limit with a question. `while tries < 3 and not done:` goes on as long as both are true. Without a limit like that, somebody can try a million passwords (3g was about that kind of guessing).

## Demo

**Where:** this lesson's folder. **Goal:** use both kinds: one with a question, one with `break`. Open [`demo.py`](demo.py) in VS Code and run it with ▶, or type this in the terminal, from the main course folder:

```powershell
cd courses\course5-pythonFromZero\5k_while_loops
py demo.py
```

```python
total = 0
while True:
    answer = input("Amount (or done)? ").strip().lower()
    if answer == "done":
        break
    total += float(answer)
    print(f"So far: {total:.2f}")
print(f"Total: {total:.2f}")

months = 0
saved = 0
while saved < total:
    saved += 100
    months += 1
print(f"With 100 per month, you have it after {months} months.")
```

Type `120`, `89.5` and `done`. **You should see:**

<!-- typed: 120 | 89.5 | done -->
```text
Amount (or done)? 120
So far: 120.00
Amount (or done)? 89.5
So far: 209.50
Amount (or done)? done
Total: 209.50
With 100 per month, you have it after 3 months.
```

* The first loop doesn't know how many amounts will come. `break` ends it when you type `done`.
* The order in the loop matters: first it checks for `done`, and only then it calculates. `float("done")` would be an error.
* The second loop counts its rounds: 100, 200, 300. At 300, `saved < total` is `False`.

Type `done` right away. How many rounds does the second loop make then?

**To start over:** change what you like, and run it again. In GitHub Desktop, *Discard changes* brings the old file back.

## More examples

Optional. For each loop, ask two questions: what makes it stop, and which line brings it there?

**1. As long as there's enough.** A printer has 90 sheets, and each job needs 25:

```python
sheets = 90
jobs = 0
while sheets >= 25:
    sheets -= 25
    jobs += 1
print(f"{jobs} jobs, {sheets} sheets left")
```

```text
3 jobs, 15 sheets left
```

90, 65, 40, 15. At 15 the question is `False`, so the loop ends. (You know this from 5d: it's `90 // 25` and `90 % 25`, done step by step.)

**2. The loop that jumps over its end.** Don't run this one, or have `Ctrl+C` ready:

```python
n = 10
while n != 0:
    print(n)
    n -= 3
```

It prints 10, 7, 4, 1, and then -2, -5, and so on without end. `n` is never *exactly* 0. With `>` it can't be missed:

```python
n = 10
while n > 0:
    print(n)
    n -= 3
print("stop")
```

```text
10
7
4
1
stop
```

**3. A list of unknown length.** Somebody counts the devices in a room, and presses only Enter when there are no more:

```python
devices = []
while True:
    name = input("Device (Enter to finish)? ")
    if name == "":
        break
    devices.append(name)
print(f"{len(devices)} devices: {devices}")
```

<!-- typed: screen | phone | -->
```text
Device (Enter to finish)? screen
Device (Enter to finish)? phone
Device (Enter to finish)?
2 devices: ['screen', 'phone']
```

The `if` stands *before* the `append`. The other way round, the empty text would end up in the list.

**4. Slow down a guesser.** Many logins make you wait longer after each wrong password. Here the waiting time grows from 1 second, always times 4:

```python
wait = 1
total = 0
tries = 0
while wait < 1000:
    total += wait
    wait = wait * 4
    tries += 1
print(f"{tries} wrong tries cost {total} seconds")
```

```text
5 wrong tries cost 341 seconds
```

You hardly notice 1 or 4 seconds after a typo. A program that wants to try thousands of passwords is stopped by it.

**5. Now you.** `break` in a `for` loop: which lines appear?

```python
for file in ["plan.txt", "game.exe", "notes.txt"]:
    print("checking", file)
    if file == "game.exe":
        print("stop!")
        break
print("finished")
```

<details><summary>Answer</summary>

```text
checking plan.txt
checking game.exe
stop!
finished
```

`notes.txt` is never checked, because `break` leaves the loop in the second round. `finished` isn't indented, so it's printed in any case.

</details>

## Predict

Open [`quiz.txt`](quiz.txt). Its first 3 questions show a short program. Write down what it prints **before** you run anything. A wrong guess is useful: it shows you what to look at again.
When you've written your guess, make a file `try.py`, type the program into it, and run it. Did it do what you thought?

## Guided practice

Open [`guided.py`](guided.py) and run it (`py guided.py`). Part one: a worm (a program that copies itself) doubles the number of infected computers every hour. Part two asks you for a color. If it never stops, press `Ctrl+C`, and look at your loop.

The bottom of the file checks your work: `[ok]` means that a step is right, and `[not yet]` comes with a hint. Fill in one gap, save, run it, and look again. You're finished when it says `All done.` It isn't graded, and you don't have to understand the checking part.

## Your turn

Finish [`exercise.py`](exercise.py). It's a door with a password. The first two lines stay:

```python
secret = "tulip"
limit = 3
```

Ask for the password until it's right, but at most `limit` times. After a wrong try, say how many are left. This is what it looks like when the third one is right:

```
Password? rose
Wrong. 2 left.
Password? Tulip
Wrong. 1 left.
Password? tulip
Welcome.
```

And when all three are wrong:

```
Password? a
Wrong. 2 left.
Password? b
Wrong. 1 left.
Password? c
Wrong. 0 left.
Locked.
```

* Capitals count here: it's a password.
* After the right one, it doesn't ask again.
* `Locked.` is printed only when nobody got in.

The grader also tries other values for `secret` and `limit`. (A password in the program is only for practice. 6j shows why.)

Check it from the main course folder (`cd ..\..\..` takes you there):

```powershell
py check.py 5k
```

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| it prints the same line forever | nothing in the loop changes the condition | `Ctrl+C`. Then look for the line that should change it. Is it indented? |
| `KeyboardInterrupt` | you pressed `Ctrl+C` | nothing. That's how it should be |
| `SyntaxError: 'break' outside loop` | the `break` isn't indented enough, so it's below the loop | move it to the right |
| it asks once more after the last try | the border again (5g): `<=` in place of `<` | count with your finger, for a limit of 1 |
| `Welcome.` and then `Locked.` | the last lines always run | an `if` with an `else` after the loop, and a variable that remembers if it worked |
| it always says `Wrong` | you compare with `"secret"`, a text | the name without quotes |

Something else? See [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md). If you've been at this for more than 120 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now answer the other questions in [`quiz.txt`](quiz.txt), without looking back. Save, then check: `py check.py 5k`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Your program hangs. How do you find out if it's an infinite loop, or if it's waiting for you?

<details><summary>One good answer</summary>Look at the last line on the screen. If there's a question, or the cursor blinks after a line without anything new, it may be waiting in an <code>input</code>: type something. If lines keep coming, or nothing reacts, it's a loop: <code>Ctrl+C</code>. The traceback says in which line it was.</details>

## Stop point
✅ Good place to stop, or carry on with [5l: functions](../5l_functions/README.md). You now have the three building blocks of every program: values, decisions and loops.

## Optional challenge
Write a guessing game: the program has a secret number, and after every guess it says `higher` or `lower`. With 100 numbers, how many guesses do you need at most, if you always guess in the middle? (Not graded.)

---
← [5j: for loops](../5j_for_loops/README.md) · Next: **[5l: functions →](../5l_functions/README.md)**
