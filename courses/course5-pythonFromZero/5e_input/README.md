# 5e: input

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5e: input**

**Time:** 30–45 min · **Before you start:** [5d: operators](../5d_operators/README.md)

**Ready?** Can you write an f-string with a variable in it? If not, reread [5c](../5c_variables/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5d: you have 23 screws, and each lock needs 4. What do <code>23 // 4</code> and <code>23 % 4</code> tell you?
   <details><summary>Answer</summary>5 locks are possible, and 3 screws are left over.</details>
2. From 5b: what's the difference between <code>7</code> and <code>"7"</code>?
   <details><summary>Answer</summary>The first one is a number, the second one is a text with one character.</details>
3. From 0f: there are four kinds of problem: setup, folder, typo and permission. Which one is <code>No such file or directory</code>?
   <details><summary>Answer</summary>Folder: you're in another folder than the file, or the name is wrong.</details>

## Why it matters
Until now, your programs did the same thing every time. With `input` they can ask. And what people type is never quite what you expect: a space too many, capitals where you don't want them. Cleaning it up is a job for the program, not for the people.

## You will be able to
- ask a question and use the answer
- clean up what somebody typed: spaces and capitals

## New words
- **[input](../../course0-computerFoundations/GLOSSARY.md#input)**: what a program gets from outside, for example what somebody types.
- **[method](../../course0-computerFoundations/GLOSSARY.md#method)**: an instruction that belongs to a value, written behind it with a dot: `name.lower()`.

## The idea

**1. The program asks, and waits.** `input("...")` shows the question and stops. Nothing happens until somebody types an answer and presses Enter. The answer comes back to the place where `input(...)` stands, so store it in a variable:

![The program runs name = input("Name? "). Somebody types Kim and presses Enter. "Kim" is stored under the name](input.svg)

In words: first the question appears. Then the program waits. When somebody types Kim and presses Enter, `input("Name? ")` turns into the text `"Kim"`, and that is stored under `name`.

<!-- typed: Kim -->
```python
name = input("Name? ")
print(f"Hello, {name}!")
```
```text
Name? Kim
Hello, Kim!
```

Leave a space at the end of the question, or the answer sticks to it. (If a program seems to hang, look whether it's waiting for you.)

**2. You always get a text.** Even if somebody types digits. The program can't know if `0042` is meant as a number, or as a badge. So:

<!-- typed: 12 -->
```python
rooms = input("Rooms? ")
print(rooms + rooms)
```
```text
Rooms? 12
1212
```

This is 5b again: `+` glues texts together. How to make a number out of it comes in the next lesson.

**3. Cleaning up.** A text can do things for you. You write a dot behind it, and then what you want. That's called a **method**:

| You write | What you get | `"  Kim LEE "` becomes |
|---|---|---|
| `text.strip()` | without spaces at both ends | `"Kim LEE"` |
| `text.lower()` | small letters only | `"  kim lee "` |
| `text.upper()` | capitals only | `"  KIM LEE "` |

You get a *new* text. The old one doesn't change, so store the result. You can also put one behind the other. Python goes from left to right:

```python
typed = "  Kim LEE "
clean = typed.strip().lower()
print(f"[{clean}]")
print(f"[{typed}]")
```
```text
[kim lee]
[  Kim LEE ]
```

The `[ ]` here are just characters, so that you can see where the text ends. That's a good trick when you're looking for spaces.

Never forget the brackets: `typed.strip` without `()` is only the name of the thing, and does nothing.

## Demo

**Where:** this lesson's folder. **Goal:** see what happens to an untidy answer. Open [`demo.py`](demo.py) in VS Code and run it with ▶, or type this in the terminal, from the main course folder:

```powershell
cd courses\course5-pythonFromZero\5e_input
py demo.py
```

```python
city = input("In which city is your office? ")
room = input("Which room? ")

city = city.strip()
room = room.strip().upper()
print(f"Send the parcel to {city}, room {room}.")
print(f"The label has {len(city)} letters for the city.")
```

Type `  Oslo` with a few spaces in front, and then `b12`. **You should see:**

<!-- typed:   Oslo | b12 -->
```text
In which city is your office?   Oslo
Which room? b12
Send the parcel to Oslo, room B12.
The label has 4 letters for the city.
```

* The program stops twice, once for each `input`.
* `city = city.strip()` stores the clean text under the same name.
* `room.strip().upper()` first takes the spaces away, and then makes capitals.

Now take the line `city = city.strip()` out with a `#`, and run it again with the same answers. How many letters does the city have now?

**To start over:** change what you like, and run it again. In GitHub Desktop, *Discard changes* brings the old file back.

## More examples

Skip these if you like. If you run one, type your own answers as well, and try to surprise the program.

**1. Three questions, one line.** A form for a ticket. You can ask as often as you want, as long as each answer gets a name of its own:

```python
who = input("Who are you? ")
device = input("Which device? ")
problem = input("What's wrong? ")
print(f"{who} / {device} / {problem}")
```

<!-- typed: Lea | printer 4 | paper jam -->
```text
Who are you? Lea
Which device? printer 4
What's wrong? paper jam
Lea / printer 4 / paper jam
```

A person types a whole sentence? No problem. The answer goes up to the moment when somebody presses Enter.

**2. Somebody only presses Enter.** Then you get an empty text, and not an error:

```python
city = input("City? ")
print(f"[{city}] has {len(city)} letters.")
```

<!-- typed:  -->
```text
City?
[] has 0 letters.
```

The program can't see that something is missing. In 5h you'll learn how to check for it.

**3. `strip` only cleans the ends.** The spaces in the middle stay:

```python
typed = "   back    door  "
print(f"[{typed.strip()}]")
print(f"[{typed.strip().upper()}]")
```

```text
[back    door]
[BACK    DOOR]
```

**4. One form for everybody.** People type the number of a laptop in their own way. If all of it becomes capitals, you can find it again later:

```python
first = " lt-Ab12"
second = "LT-AB12 "
print(first.strip().upper())
print(second.strip().upper())
```

```text
LT-AB12
LT-AB12
```

Two people, two ways of typing, and the same text at the end. That's worth a lot when you search a list with 500 laptops.

**5. Now you.** Somebody types `29`. What does the second line say?

```python
age = input("How old are you? ")
print("Next year:", age + "1")
```

<details><summary>Answer</summary>

<!-- typed: 29 -->
```text
How old are you? 29
Next year: 291
```

`age` is the text `"29"`, and `"1"` is glued to it. That's 262 years more, and not one. The next lesson repairs it.

</details>

## Predict

Open [`quiz.txt`](quiz.txt). Its first 2 questions show a short program. Write down what it prints **before** you run anything. A wrong guess is useful: it shows you what to look at again.
When you've written your guess, make a file `try.py`, type the program into it, and run it. Did it do what you thought?

## Guided practice

Open [`guided.py`](guided.py) and run it (`py guided.py`). It's the little form for a visitor's badge. It asks you two questions first. Answer what you like. The checks then try their own answers.

The bottom of the file checks your work: `[ok]` means that a step is right, and `[not yet]` comes with a hint. Fill in one gap, save, run it, and look again. You're finished when it says `All done.` It isn't graded, and you don't have to understand the checking part.

## Your turn

Finish [`exercise.py`](exercise.py). A new colleague starts on Monday, and needs a login name. Ask two questions, in this order: the first name, and then the last name. Then print two lines:

```
First name? Kim
Last name? Moreno
Login name: kim.moreno
Mail address: kim.moreno@example.com
```

* Everything in the login name is in small letters.
* It also has to work when somebody types spaces before or after the name.
* You can choose the words of the two questions. Put them inside `input(...)`, because the grader wants to see only two `print` lines.

Check it from the main course folder (`cd ..\..\..` takes you there):

```powershell
py check.py 5e
```

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| nothing happens, and the cursor blinks | the program waits for your answer | type something, and press Enter |
| `<built-in method lower of str object at 0x...>` | the brackets are missing | `name.lower()` |
| the spaces are still there | `name.strip()` alone changes nothing: it gives you a new text | `name = name.strip()` |
| your answer ends up in the terminal: `Kim : The term 'Kim' is not recognized` | the program had already ended | run it again, and wait for the question |
| `EOFError: EOF when reading a line` | the program asked, but there was nobody to answer, for example in an output panel | run it in the terminal |

Something else? See [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md). If you've been at this for more than 90 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now answer the other questions in [`quiz.txt`](quiz.txt), without looking back. Save, then check: `py check.py 5e`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does a program clean up what people type, when it could say "no spaces, please"?

<details><summary>One good answer</summary>People don't see a space at the end, so they'd get an error that they can't understand. Taking it away costs one <code>.strip()</code>. (It's different when something is really wrong: then the program should say so.)</details>

## Stop point
✅ Good place to stop, or carry on with [5f: text into numbers](../5f_converting/README.md).

## Optional challenge
`.title()` makes `kim moreno` into `Kim Moreno`. Try it with a few names. Is it always right? What about "McDonald"? (Not graded.)

---
← [5d: operators](../5d_operators/README.md) · Next: **[5f: text into numbers →](../5f_converting/README.md)**
