# 5r: Reading and writing files

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5r: reading and writing files**

**Time:** 45–70 min · **Before you start:** [5q: Imports and modules](../5q_modules/README.md)

**Ready?** Can you go through a list of texts, and take each one apart with `.split()`? If not, reread 5j first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5q: what does <code>import tools</code> do?
   <details><summary>Answer</summary>It runs the file tools.py once. Then you can use its functions with <code>tools.</code> in front.</details>
2. From 5j: <code>for port in [22, 80]:</code> What is <code>port</code> in the second round?
   <details><summary>Answer</summary>80. In each round, it's the next thing in the list.</details>
3. From 1c: what does a relative path start from?
   <details><summary>Answer</summary>From the folder that you're in at the moment.</details>

## Why it matters
When a program ends, its variables are gone. What should stay has to go into a file. Logs, lists and reports are files, and most of the small programs in a security team do just this: read a big file, and write a short one.

## You will be able to
- read a text file line by line
- write a new file, and add to one that's there
- say why Python doesn't find a file that you can see

## The idea
**1. Read a file line by line.** Say `guests.txt` has a name in each line:

```python
with open("guests.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

`open` opens the file, and `file` is your name for it. `with` closes it again at the end of the indented block, even if something goes wrong. The loop gives you one line after the other. (`encoding="utf-8"` says how letters are stored. Always write it, or an é may come out as nonsense on another computer.)

![The file with the lines ada and ben, as a row of characters: a, d, a, line break, b, e, n, line break. Each round of the loop takes the characters up to a line break](lines.svg)

In words: a file is one long row of characters. Where a line ends, there's an invisible character, the line break. You write it as `\n`. It belongs to the line that the loop gives you, so the first `line` isn't `"ada"`, but `"ada\n"`. `.strip()` cuts it off. Do that first, always.

An empty line isn't nothing, either: it's a line with only a line break. After `.strip()`, it's the empty text `""`.

If you want the whole file as one text, use `file.read()`.

**2. Write a file.** The second value for `open` is the **mode**:

| Mode | It means | If the file is already there |
|---|---|---|
| (nothing) | read | that's what you want. If not: `FileNotFoundError` |
| `"w"` | write a new file | **its old content is gone**, at once, without a question |
| `"a"` | add at the end (*append*) | the old content stays |

```python
with open("list.txt", "w", encoding="utf-8") as file:
    file.write("milk\n")
    file.write("bread\n")
```

`print` begins a new line by itself. `file.write` doesn't: you write the `\n` yourself. It also only takes texts, so a number has to go into an f-string.

**3. Which folder?** `"guests.txt"` is a relative path (1c). It starts from the folder that the *terminal* is in, and not from the one with your program. So go to the program's folder first, with `cd`, and then run it.

In VS Code, the ▶ button starts programs from the folder that you opened, which is the main course folder. Then Python looks for the file there, and you get a `FileNotFoundError`, although you can see the file next to your program. Use the terminal for this lesson. (F5 works too: this course sets it up so that it starts in the program's folder.)

## Demo
Look at [`doors.txt`](doors.txt), and read [`demo.py`](demo.py). Then go to this folder in the terminal, and run `py demo.py`:

```text
5 entries, 3 at the front door
At the front door:
- kim
- ada
- zoe
End of the list
```

Line by line:

* The loop reads `doors.txt`. `.strip()` cuts off the line break, and `if line != "":` skips the empty line.
* `line.split()` makes three texts, and they're unpacked into three names (5o).
* Then `demo_out.txt` is written with `"w"`. Each `write` has its own `\n`.
* The next `open` uses `"a"`, so the last line is added at the end.
* `file.read()` gets the whole file. It ends with a line break, and `print` adds one more. That's why there's an empty line at the end.

Open `demo_out.txt` in VS Code. Then run the demo again. Why is the file still as short as before? (`"w"` started a new one.)

## More examples

Skip these if you like. All of them write their own small file first, so you can copy them into a new file and run them.

**1. See the invisible character.** One line, with and without `.strip()`:

```python
with open("door.txt", "w", encoding="utf-8") as file:
    file.write("open\n")

with open("door.txt", encoding="utf-8") as file:
    for line in file:
        print(len(line), len(line.strip()))
        print(line == "open", line.strip() == "open")
```

```text
5 4
False True
```

`open` has 4 letters, and the fifth character is the line break. If you forget the `.strip()`, your `if` never fits, and you get no error either.

**2. All in one line.** Three devices, one after the other:

```python
with open("list.txt", "w", encoding="utf-8") as file:
    for name in ["router", "camera", "phone"]:
        file.write(name)

with open("list.txt", encoding="utf-8") as file:
    print(file.read())
```

```text
routercameraphone
```

`write` only writes what you give it. The repair is an f-string with a line break at its end:

```python
with open("list.txt", "w", encoding="utf-8") as file:
    for name in ["router", "camera", "phone"]:
        file.write(f"{name}\n")

with open("list.txt", encoding="utf-8") as file:
    for line in file:
        print("-", line.strip())
```

```text
- router
- camera
- phone
```

**3. From one file into another.** This is a very common job: out of a long file, you want only the lines that matter. Here it's `doors.txt` from the demo, and everything that Ada did goes into a file of its own:

```python
found = 0
with open("doors.txt", encoding="utf-8") as source:
    with open("ada.txt", "w", encoding="utf-8") as target:
        for line in source:
            if "ada" in line:
                target.write(line)
                found += 1
print(found, "lines copied")
```

```text
2 lines copied
```

Two files are open at the same time, and each one has its own name. There's no `\n` in the `write` this time. `line` still has its own, because nobody stripped it. And `doors.txt` isn't changed: evidence stays as it is.

**4. Now you.** What's in the file at the end?

```python
for word in ["one", "two", "three"]:
    with open("notes.txt", "w", encoding="utf-8") as file:
        file.write(f"{word}\n")

with open("notes.txt", encoding="utf-8") as file:
    print(file.read().strip())
```

<details><summary>Answer</summary>

```text
three
```

The `open` stands *in* the loop. So the file is opened three times, and each `"w"` throws away what was there. Two repairs: open it once, above the loop. Or use `"a"`, if the old lines should stay.

</details>

## Predict
Open [`quiz.txt`](quiz.txt). The questions q1 to q3 show short programs. Work out in your head what they print, and write it down. Only then type one of them into a file of your own, and run it. A wrong guess is useful: it shows you what to look at again.

## Guided practice
Open [`guided.py`](guided.py). You write names into a file, read them back, and add one. Fill one gap, save, and run it:

```
py guided.py
```

It says `[ok]` or `[not yet]` for each step, with a hint. At the end it says `All done.` It isn't graded.

## Your turn
Open [`exercise.py`](exercise.py), and have a look at [`login.txt`](login.txt). The first function counts the failed logins for each name, as in 5n, but now from a file. The second one writes a report. Afterwards, open `report_out.txt`, and compare it with the text at the top.

```
py exercise.py
```

Check it from the main course folder: `py check.py 5r`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `FileNotFoundError: ... 'login.txt'` | the terminal is in another folder | `cd` into this lesson's folder, then run it |
| `ValueError: not enough values to unpack (expected 3, got 0)` | an empty line | skip it before you take it apart |
| everything stands in one long line | the line breaks are missing | `\n` at the end of each `write` |
| there are empty lines between the printed lines | the line break from the file, and the one from `print` | `.strip()` |
| only the last line is in the file | the `open` with `"w"` is in the loop, so each round starts a new file | open it once, and loop inside |

If you've been at this for more than 140 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now the rest of [`quiz.txt`](quiz.txt), without looking back. Save, then check from the main course folder: `py check.py 5r`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Your program should add a line to a log every day. Which mode do you take, and what goes wrong with the other one?

<details><summary>One good answer</summary>"a", because it adds at the end. With "w", the file starts new each time, so there'd only ever be the line of today. And nobody asks before the old lines are gone.</details>

## Stop point
✅ Good place to stop, or carry on with [5s: A big problem in small functions](../5s_small_functions/README.md).

## Optional challenge
Write a program that puts a number in front of each line of `doors.txt`, and saves the result in a new file. (Not graded.)

---
← [5q: Imports and modules](../5q_modules/README.md) · Next: **[5s: A big problem in small functions →](../5s_small_functions/README.md)**
