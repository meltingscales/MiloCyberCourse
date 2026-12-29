# 5i: Lists

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5i: lists**

**Time:** 35–60 min · **Before you start:** [5h: if, elif, else](../5h_if_else/README.md)

**Ready?** Can you write an `if` with an `else`, with the right spaces in front of the lines? If not, reread [5h](../5h_if_else/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5h: an <code>if</code>, two <code>elif</code> and an <code>else</code>: how many of the four parts run?
   <details><summary>Answer</summary>Exactly one: the first whose question is <code>True</code>, or else the <code>else</code>.</details>
2. From 5e: what does <code>"  Kim ".strip()</code> give?
   <details><summary>Answer</summary><code>"Kim"</code>: the text without the spaces at both ends.</details>
3. From 2e: why do you close ports that nobody needs?
   <details><summary>Answer</summary>Behind every open port, a program is listening. Each one is a door that somebody can try.</details>

## Why it matters
Open ports, blocked users, today's tickets: security is full of lists, and you never know in advance how long they are. You don't want a variable for each entry. You want one name for all of them.

## You will be able to
- put many values under one name, and get one of them back
- add to a list, and ask if something is in it
- turn a line of text into a list

## New words
- **[list](../../course0-computerFoundations/GLOSSARY.md#list)**: several values in a row, under one name.
- **[index](../../course0-computerFoundations/GLOSSARY.md#index)**: the number of a place in a list. The first one is 0.

## The idea

**1. A row of values.** Square brackets, and commas between the values:

![The list users with the names ada, ben, cleo and dan. Their indexes are 0 to 3, or -4 to -1 counted from the end](index.svg)

In words: each value has a number, its **index**. The first one has the index 0, so the fourth and last one has the index 3. From the end, you count -1, -2, and so on.

```python
users = ["ada", "ben", "cleo", "dan"]
print(users[0])
print(users[-1])
print(len(users))
```
```text
ada
dan
4
```

Why does it start at 0? Think of the index as "how many steps from the start?" For the first one, that's no step. You get used to it. `len` counts the entries, as you know it from texts.

If you ask for a place that isn't there, like `users[4]`, you get an `IndexError: list index out of range`. The last index is always one less than the length.

A single value of a list is a value like any other: you can print it, compare it, or calculate with it. (By the way: texts have indexes too. `"Rome"[0]` in 5b was exactly that.)

**2. Changing a list.** `append` puts one more value at the end. With an index and `=`, you replace one:

```python
ports = [22, 80]
ports.append(443)
ports[0] = 2222
print(ports)
```
```text
[2222, 80, 443]
```

Here's a difference from the methods in 5e: `append` changes the list *itself*. So you write only `ports.append(443)`. If you write `ports = ports.append(443)`, your list is gone.

A list can start empty, with `[]`, and grow from there.

**3. Is it in there?** `in` is a question with `True` or `False`, so it works well with `if`:

```python
blocked = ["mallory", "eve"]
name = "eve"
if name in blocked:
    print(f"{name} may not come in.")
print("ada" in blocked)
print("ada" not in blocked)
```
```text
eve may not come in.
False
True
```

The value has to fit exactly. `22` isn't in `["22", "80"]`, because one is a number, and the others are texts (5g).

**4. From a line to a list.** People type several things in one line, and logs come as lines, too. `.split()` cuts a text at the spaces, and gives you a list of texts:

```python
line = "kim failed 192.0.2.15"
parts = line.split()
print(parts)
print(parts[2])
```
```text
['kim', 'failed', '192.0.2.15']
192.0.2.15
```

Several spaces in a row count as one, and spaces at the ends are ignored. The parts are always texts, even if they look like numbers.

## Demo

**Where:** this lesson's folder. **Goal:** see a list grow, and ask it questions. Open [`demo.py`](demo.py) in VS Code and run it with ▶, or type this in the terminal, from the main course folder:

```powershell
cd courses\course5-pythonFromZero\5i_lists
py demo.py
```

```python
line = input("Who is in the office today? ")
people = line.split()
print(f"{len(people)} people: {people}")
print(f"First: {people[0]}, last: {people[-1]}")

if "kim" not in people:
    people.append("kim")
    print("Kim just arrived.")

people[0] = "boss"
print(people)
```

Type `ada ben cleo`. **You should see:**

<!-- typed: ada ben cleo -->
```text
Who is in the office today? ada ben cleo
3 people: ['ada', 'ben', 'cleo']
First: ada, last: cleo
Kim just arrived.
['boss', 'ben', 'cleo', 'kim']
```

* `split` made a list with three texts out of one line.
* `people[-1]` is the last one, however many there are.
* `append` put `kim` at the end. Now there are four.
* `people[0] = "boss"` replaced the first one.

Try it with only one name. Try it with `kim` in the line. And what happens if you just press Enter? (Then there is no first one. Read the error: it's a friend.)

**To start over:** change what you like, and run it again. In GitHub Desktop, *Discard changes* brings the old file back.

## More examples

These are for you if lists still feel new. Write the indexes 0, 1, 2 above the entries on paper. That helps every time.

**1. Calculate with single entries.** `minutes[0]` is a normal number, so you can use it like one:

```python
minutes = [12, 45, 8, 30]
print(minutes[0] + minutes[2])
print(minutes[1] > minutes[-1])
```

```text
20
True
```

12 and 8 make 20. And 45 is more than 30, the last one.

**2. You can't replace what isn't there.** A new list for the people who wait at the help desk:

```python
queue = []
queue[0] = "mia"
```

Python stops with `IndexError: list assignment index out of range`. The list is empty, so there's no place 0 yet. `append` makes a new place, and `=` only changes one that's there:

```python
queue = []
queue.append("mia")
queue.append("tom")
queue[0] = "lea"
print(queue)
```

```text
['lea', 'tom']
```

**3. `in` for a text, and `in` for a list.** Is Ann on the list?

```python
line = "joanna ben"
print("ann" in line)
print("ann" in line.split())
```

```text
True
False
```

In a text, `in` looks for the letters anywhere, and there's an "ann" in "jo**ann**a". In a list, it compares whole entries. When you check names, use the list.

**4. A line from a log.** Every line of this made-up log has the same order: date, time, name, what happened.

```python
line = "2026-03-14 07:55 sam login failed"
parts = line.split()
if parts[-1] == "failed":
    print(f"{parts[2]} had a problem at {parts[1]}")
```

```text
sam had a problem at 07:55
```

`parts[2]` is the name, because you count from 0. `[-1]` is the last word, whatever the line's length is.

**5. Now you.** What does this print?

```python
jobs = ["scan", "backup"]
jobs.append("report")
jobs[1] = "update"
print(jobs[1], jobs[-1], len(jobs))
```

<details><summary>Answer</summary>

```text
update report 3
```

`append` makes it three entries. Then `backup`, at index 1, is replaced. Replacing doesn't make the list longer.

</details>

## Predict

Open [`quiz.txt`](quiz.txt). Its first 4 questions show a short program. Write down what it prints **before** you run anything. A wrong guess is useful: it shows you what to look at again.
When you've written your guess, make a file `try.py`, type the program into it, and run it. Did it do what you thought?

## Guided practice

Open [`guided.py`](guided.py) and run it (`py guided.py`). It's the list of tickets on somebody's desk. The checks change the list at the top.

The bottom of the file checks your work: `[ok]` means that a step is right, and `[not yet]` comes with a hint. Fill in one gap, save, run it, and look again. You're finished when it says `All done.` It isn't graded, and you don't have to understand the checking part.

## Your turn

Finish [`exercise.py`](exercise.py). A scanner has found open ports on a server, and somebody types them in one line, with spaces between them, like `22 80 8080`. Do this, in this order:

1. Ask for the line, and make a list of it.
2. Port `443` (HTTPS) should be there. If it isn't in the list, put it at the end.
3. Print the number of ports, the first one, and the last one:
   ```
   Ports: 4
   First: 22
   Last: 443
   ```
4. If port `23` is in the list, print one more line. Telnet is a very old way to log in, and it sends passwords without encryption:
   ```
   WARNING: telnet is open
   ```

You don't need `int` here, because you don't calculate. But then `443` and `23` have to be texts in your program as well.

Check it from the main course folder (`cd ..\..\..` takes you there):

```powershell
py check.py 5i
```

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `IndexError: list index out of range` | there's no such place in the list | the last index is the length minus 1. Or use `[-1]` |
| `AttributeError: 'NoneType' object has no attribute ...` | you wrote `ports = ports.append(...)` | only `ports.append(...)` |
| `TypeError: 'builtin_function_or_method' object is not subscriptable` | square brackets where round ones belong: `ports.append[...]` | `ports.append("443")` |
| 443 is there twice | you asked for the number `443`, and the list has texts | `"443" not in ports` |
| a warning for 8023, or 2323 | you looked for 23 in the whole line, and not in the list | first `.split()`, and then ask the list |

Something else? See [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md). If you've been at this for more than 120 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now answer the other questions in [`quiz.txt`](quiz.txt), without looking back. Save, then check: `py check.py 5i`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why is `ports[len(ports)]` always an error?

<details><summary>One good answer</summary>Counting starts at 0, so with 4 entries the last index is 3. <code>ports[4]</code> would be a fifth one. The last one is <code>ports[len(ports) - 1]</code>, or shorter: <code>ports[-1]</code>.</details>

## Stop point
✅ Good place to stop, or carry on with [5j: for loops](../5j_for_loops/README.md).

## Optional challenge
`people[1:3]` gives you a piece of a list. Find out in the REPL which entries you get, and what `people[:2]` and `people[2:]` do. (Not graded.)

---
← [5h: if, elif, else](../5h_if_else/README.md) · Next: **[5j: for loops →](../5j_for_loops/README.md)**
