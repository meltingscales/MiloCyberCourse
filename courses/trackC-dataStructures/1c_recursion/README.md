# C1c: A function that calls itself

[README](../../../README.md) › [Courses](../../README.md) › [trackC](../README.md) › **C1c: a function that calls itself**

**Time:** 45–75 min · **Before you start:** [C1b: counting steps](../1b_counting_steps/README.md), [5m: return values](../../course5-pythonFromZero/5m_return_values/README.md), and [5n: dictionaries](../../course5-pythonFromZero/5n_dictionaries/README.md)

**Ready?** Can you say what a function *returns*, and what it only prints? If you mix them up, reread [5m](../../course5-pythonFromZero/5m_return_values/README.md) first: here everything depends on it.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From C1b: in a sorted list, you halve again and again. How many more looks do you need when the list is twice as long?
   <details><summary>Answer</summary>One more.</details>
2. From C1a: in <code>team.add(ada)</code>, what is <code>self</code> inside the method <code>add</code>?
   <details><summary>Answer</summary>The object in front of the dot: team.</details>
3. From 1c: what does the path <code>..\pictures\cat.jpg</code> tell the computer?
   <details><summary>Answer</summary>Go up one folder, then into pictures, and there it's cat.jpg.</details>

## Why it matters
A folder holds folders, which hold folders. Nobody knows how deep that goes, so no fixed number of loops is enough. A backup or a virus scanner has to handle it anyway.

## You will be able to
- write a function that calls itself, and that stops
- follow the calls on paper
- go through things that are inside each other

## New words
- **[recursion](../../course0-computerFoundations/GLOSSARY.md#recursion)**: a function solves a problem by calling itself for a smaller part of it.
- **[base case](../../course0-computerFoundations/GLOSSARY.md#base-case)**: the smallest case, which is solved without another call.

## The idea

**1. A problem that contains itself.** How big is a folder? Add up the sizes of its files, and the sizes of the folders in it. And how big is *such* a folder? That's the same question again, only smaller:

```mermaid
flowchart TD
    H["photos"] --> A["cat.jpg: 3"]
    H --> B["holiday"]
    H --> C["work"]
    B --> D["sea.jpg: 5"]
    B --> E["day 2"]
    E --> F["boat.jpg: 4"]
```

In words: `photos` holds a file and two folders. `holiday` holds a file and another folder, and `work` is empty. So `photos` is 3 + 9 + 0 = 12, if somebody tells you that `holiday` is 9. That somebody is your own function. This is called [recursion](../../course0-computerFoundations/GLOSSARY.md#recursion).

**2. Two halves, always.**

* The [**base case**](../../course0-computerFoundations/GLOSSARY.md#base-case): the smallest problem. Here you know the answer without asking anybody. Without it, the calls never end.
* The **step**: do a small part yourself, and let a call of the same function do the rest. The rest has to be *smaller*.

```python
def add_up(n: int) -> int:  # n + (n - 1) + ... + 1
    if n == 0:              # the base case
        return 0
    return n + add_up(n - 1)    # the step
```

If the base case is missing, or if the rest never gets smaller, Python gives up after about 1,000 calls that are waiting for each other: `RecursionError: maximum recursion depth exceeded`.

**3. Each call waits for the one it made.**

![add_up(3) waits for add_up(2), then add_up(1), then add_up(0). That one returns 0, and the results go back up: 1, 3 and 6](calls.svg)

In words: on the way down, nothing has been added yet. The first call to finish is the last one that was made. Then the results travel back up. Each call has its own `n`, just like each object in C1a has its own values.
When you write such a function, you don't have to think through all of the levels. Trust the call: "suppose it already works for the smaller one. What do I do with its result?"

**4. Things in things.** When a list can hold lists, you do two things: a loop over the parts, and a call for each part.

```python
def count_words(thing: str | list) -> int:
    if not isinstance(thing, list):     # a word, not a list
        return 1
    count = 0
    for part in thing:
        count += count_words(part)
    return count
```

In words: `isinstance(thing, list)` asks "is this a list?", and answers True or False. The result of each call has to go *somewhere*, here into `count`. A call whose result nobody uses does its work for nothing.
You need no special case for an empty list: the loop doesn't run, and 0 comes back.
The hint `str | list` means: a text or a list. It doesn't say what's in the list, because that can be both again.

**5. Handing something down.** Sometimes a call has to know where it is, for example the path up to here. Then give the function one more parameter, with a default value for the start: `def show(folder: dict, path: str = "") -> None`. One level down, you call it with a longer path. (`path + name + "/"`: this is 1c again, the course's lesson about paths.)
Two tools for the exercise: `name.endswith(".log")` asks how a text ends. `found.extend(others)` puts each value of the list `others` at the end of `found`. `append` would put the whole list in as *one* value.

## Demo

**Where:** the terminal in VS Code, in this lesson's folder. **Goal:** watch the calls go down and come back.

```powershell
cd courses\trackC-dataStructures\1c_recursion
py demo.py
```

Read [`demo.py`](demo.py), and write down what `add_up(3)` will print. Then run it. **You should see:**

```text
add_up(3) starts
    add_up(2) starts
        add_up(1) starts
            add_up(0) starts
            add_up(0) returns 0
        add_up(1) returns 1
    add_up(2) returns 3
add_up(3) returns 6
3 + 2 + 1 = 6

len(box) is 4
count_words(box) is 5
```

`len(box)` only sees the four things right in the box. The recursive function opens the boxes inside, too.
Now change `if n == 0` to `if n == 10`, run it again, and look at the last line of the long error message. (To start over: Discard changes.)

## More examples

More functions that call themselves. Read the first one even if you skip the others.

**1. Before the call, or after it?** Two lines print, and the call stands in between:

```python
def dive(meters: int) -> None:
    if meters == 0:
        print("on the ground")
        return
    print("down", meters)
    dive(meters - 1)
    print("up", meters)

dive(3)
```

```text
down 3
down 2
down 1
on the ground
up 1
up 2
up 3
```

What stands *before* the call happens on the way down. What stands *behind* it has to wait until everything below is finished, so it comes out in the opposite order.

**2. A base case that you jump over.** This function counts down in steps of 2:

```python
def hops(n: int) -> int:
    if n == 0:
        return 0
    return 1 + hops(n - 2)

print(hops(8))
try:
    print(hops(7))
except RecursionError:
    print("7 never gets to 0")
```

```text
4
7 never gets to 0
```

There is a base case, and the rest does get smaller. But from 7 it goes 5, 3, 1, -1, -3 and on. With `if n <= 0:`, nothing can jump past it.

**3. Who gets the message?** In a phone chain, everybody calls the people on their own list:

```python
calls = {"ada": ["ben", "cleo"], "ben": ["dan"], "cleo": ["eve", "finn"]}

def reached(person: str) -> int:
    count = 1
    for other in calls.get(person, []):
        count += reached(other)
    return count

print(reached("ada"))
print(reached("cleo"))
print(reached("dan"))
```

```text
6
3
1
```

`dan` calls nobody, so `get` gives an empty list, and the loop doesn't run. That's the base case, without an `if`. After an attack, people ask the same question: this account was taken over. What could be reached from there, and from there?
(If `dan` called `ada`, it would never end. This works only when nobody comes twice.)

**4. Now you.** What does this give for 4070? And what does the function find out about a number?

```python
def f(n: int) -> int:
    if n < 10:
        return 1
    return 1 + f(n // 10)

print(f(4070))
```

<details><summary>Answer</summary>

4. <code>n // 10</code> takes the last digit away: 4070, 407, 40, 4. The last one is smaller than 10, so it gives 1, and each call above adds 1. The function counts the digits.

</details>

## Your turn

Write the three functions in [`folders.py`](folders.py). A folder is a dictionary there, and a file is a number. The hint `dict[str, int | dict]` says so: the keys are texts, and behind each one is a number or another dictionary. `folder.items()` gives you each name together with what it leads to.

Start with `total_size`: it's built like `count_words`. For `depth`, ask: what's the deepest one of the folders inside, and what if there are none? `find_files` needs part 5.

Before you run them, draw the folder `PC` from the top of the file like the picture in part 1. Then `py folders.py`.

Then go back with `cd ..\..\..`, and check: `py check.py C1c`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `RecursionError: maximum recursion depth exceeded` | the base case is missing, or you call it with the same folder again | call it with the thing *inside*, not with `folder` |
| the result is `None`, or `unsupported operand ... 'NoneType'` | one way through the function has no `return` | check each `if` branch |
| only the files at the top are counted | the result of the call isn't used | `total += total_size(thing)` |
| a list in a list: `['a.log', ['b.log']]` | `append` instead of `extend` | `found.extend(...)` |
| the paths are too short: `web.log` | the path isn't handed down | give the call `path + name + "/"` |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py C1c`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How do you know that a recursive function will end some day?

<details><summary>One good answer</summary>There's a base case that returns without a call, and each call gets something smaller than the one before. Something that keeps getting smaller has to arrive at the smallest case.</details>

## Stop point
✅ Good place to stop, or carry on with [C6e: The binary search tree](../6e_bst/README.md).

## Optional challenge
Your real folders work the same way. Look up `Path.iterdir()` and `is_dir()` in Python's `pathlib`, and print the total size of your course folder. Only read, don't change anything. (Not graded.)

---
← [C6g: Snake](../6g_snake/README.md) · Next: **[C6e: The binary search tree →](../6e_bst/README.md)**
