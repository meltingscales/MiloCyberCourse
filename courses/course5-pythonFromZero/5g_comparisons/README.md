# 5g: Comparisons, True and False

[README](../../../README.md) › [Courses](../../README.md) › [course5](../README.md) › **5g: comparisons, True and False**

**Time:** 30–45 min · **Before you start:** [5f: text into numbers](../5f_converting/README.md)

**Ready?** Can you ask for a number and add 1 to it? If not, reread [5f](../5f_converting/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 5f: how do you ask for a whole number in one line?
   <details><summary>Answer</summary><code>n = int(input("..."))</code>. <code>input</code> gives a text, and <code>int</code> makes the number.</details>
2. From 5d: what does <code>n % 2</code> tell you about <code>n</code>?
   <details><summary>Answer</summary>0 means even, 1 means odd: it's what's left when you make pairs.</details>
3. From 3g: what makes a password good: strange characters, or length?
   <details><summary>Answer</summary>Length. Four random words are hard to guess and easy to remember. And a different one for every website.</details>

## Why it matters
A login is a comparison: is this the right password? A firewall is one, too: is this port 443? Everything that a program decides starts with a question that has two possible answers.

## You will be able to
- ask Python yes-or-no questions
- keep the answer in a variable
- avoid the two classic traps: `=` and `==`, and numbers that are texts

## New words
- **[boolean](../../course0-computerFoundations/GLOSSARY.md#boolean)**: a value that is either `True` or `False`. Python calls the type `bool`.

## The idea

**1. A comparison is a question.** The answer is always `True` or `False`:

| Python | The question | `7 ... 5` |
|---|---|---|
| `a == b` | are they equal? | `False` |
| `a != b` | are they different? | `True` |
| `a > b` | is a bigger? | `True` |
| `a < b` | is a smaller? | `False` |
| `a >= b` | bigger, or the same? | `True` |
| `a <= b` | smaller, or the same? | `False` |

`=` and `==` are two different things. One `=` *stores* a value. Two `==` *ask*.

**2. The border matters.** Say an account is locked after 5 failed logins. Is it locked *at* 5?

![A line with the numbers 3 to 7. failed >= 5 is True from 5 on. failed > 5 is True only from 6 on](border.svg)

In words: `failed >= 5` is `True` at 5. `failed > 5` isn't: there it starts at 6. Most mistakes in comparisons are here, one step beside the border. So always try three values: one below, the border itself, and one above.

**3. `True` and `False` are values.** You can store them, just like numbers and texts. They're called **booleans**. They have a capital letter and no quotes:

```python
failed = 6
locked = failed >= 5
print(locked)
print(f"Locked: {locked}")
```
```text
True
Locked: True
```

A good name for such a variable sounds like a statement that's true or false: `locked`, `is_admin`, `too_long`.

**4. Comparing texts.** `==` wants *exactly* the same characters. Capitals and spaces count:

```python
print("Kim" == "kim")
print("Kim".lower() == "kim")
print("5" == 5)
print("9" > "10")
```
```text
False
True
False
True
```

* The third one compares a text with a number. They're never equal.
* The last one is a trap. Between texts, `<` and `>` go by the alphabet, character by character, and "9" comes after "1". So after `input`, convert first (5f), and then compare.

## Demo

**Where:** this lesson's folder. **Goal:** see a few questions and their answers. Open [`demo.py`](demo.py) in VS Code and run it with ▶, or type this in the terminal, from the main course folder:

```powershell
cd courses\course5-pythonFromZero\5g_comparisons
py demo.py
```

```python
free_gb = int(input("Free space on the disk, in GB? "))
answer = input("Is the backup disk connected (yes/no)? ")

enough = free_gb >= 50
connected = answer.strip().lower() == "yes"
print(f"Enough space: {enough}")
print(f"Connected: {connected}")
print(f"Exactly 50: {free_gb == 50}")
```

Type `50` and `Yes`. **You should see:**

<!-- typed: 50 | Yes -->
```text
Free space on the disk, in GB? 50
Is the backup disk connected (yes/no)? Yes
Enough space: True
Connected: True
Exactly 50: True
```

* `enough = free_gb >= 50` has one `=` and one comparison. First Python answers the question, and then it stores the answer.
* `.strip().lower()` makes sure that `Yes`, `YES` and ` yes ` all count.
* You can put a comparison directly into an f-string.

Run it again with 49 and 51. That's "one below, the border, one above".

**To start over:** change what you like, and run it again. In GitHub Desktop, *Discard changes* brings the old file back.

## More examples

Optional. Before you look at an output, say `True` or `False` for each line.

**1. From a sentence to a sign.** Some people write a rule, and you have to turn it into Python:

| The rule says | In Python |
|---|---|
| "at least 18 years old" | `age >= 18` |
| "under 18" | `age < 18` |
| "more than 3 bags" | `bags > 3` |
| "anything except Monday" | `day != "Monday"` |

If you aren't sure, put the number itself in. Is somebody who is exactly 18 "at least 18"? Yes, so the `=` belongs to it.

```python
age = 18
print(age >= 18, age < 18)
```

```text
True False
```

**2. A trap with floats.** 0.7 and 0.1 make 0.8. Or do they?

```python
print(0.7 + 0.1 == 0.8)
print(70 + 10 == 80)
```

```text
False
True
```

It's the tiny error from 5b, far behind the point. `==` is strict and sees it. So don't use `==` between floats. With money, you can count in cents: those are whole numbers.

**3. Is the download the right one?** The website shows the hash of a file (3f), and you calculated the hash of your copy. (These two are shortened, and made up.)

```python
website = "4be01c77d2"
mine = "4BE01C77D2"
print(website == mine)
print(website == mine.lower())
```

```text
False
True
```

PowerShell shows hashes in capitals, and many websites show them in small letters. For the hash, that's the same value. For Python, it's another text. So bring both to the same form before you compare. Without that, you'd throw a good file away.

**4. Now you.** Somebody typed a name, and there's a space behind it. What do these three lines print?

```python
typed = "root "
print(typed == "root")
print(typed.strip() == "root")
print(len(typed) == len("root"))
```

<details><summary>Answer</summary>

```text
False
True
False
```

You can't see the space on the screen, but `==` and `len` can. If two texts look the same and `==` says `False`, look for spaces and capitals first.

</details>

## Predict

Open [`quiz.txt`](quiz.txt). Its first 3 questions show a short program. Write down what it prints **before** you run anything. A wrong guess is useful: it shows you what to look at again.
When you've written your guess, make a file `try.py`, type the program into it, and run it. Did it do what you thought?

## Guided practice

Open [`guided.py`](guided.py) and run it (`py guided.py`). It looks at a connection: which port, and how much data? It asks nothing. The checks change the two values at the top and run it again.

The bottom of the file checks your work: `[ok]` means that a step is right, and `[not yet]` comes with a hint. Fill in one gap, save, run it, and look again. You're finished when it says `All done.` It isn't graded, and you don't have to understand the checking part.

## Your turn

Finish [`exercise.py`](exercise.py). Somebody chooses a new password, and types it twice. Ask for the password, and then for the same password again. Then print three lines, each with `True` or `False`:

```
Long enough: True
Has capitals: False
Typed the same twice: True
```

* **Long enough:** 12 characters or more.
* **Has capitals:** you can find out with what you know. Take the password, and make small letters out of it. Is that still the same text? If it isn't, there was a capital in it.
* **Typed the same twice:** here, a capital or a space matters. Don't clean anything up: a space can be a part of a password.

Try it with 11, 12 and 13 characters. (And don't use a real password of yours. A practice program shows it on the screen.)

Check it from the main course folder (`cd ..\..\..` takes you there):

```powershell
py check.py 5g
```

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `SyntaxError: ... Maybe you meant '==' or ':=' instead of '='?` | one `=` where you ask a question | `==` |
| `TypeError: '>=' not supported between instances of 'str' and 'int'` | a text is compared with a number | `int(...)`, or `len(...)` if you want the length |
| it's `False` for `Yes` | `"Yes"` and `"yes"` are different texts | `.lower()` before you compare |
| `NameError: name 'true' is not defined` | Python writes it with a capital | `True` |
| right for 11 and 13, wrong for 12 | the border: `>` in place of `>=` | read the sentence again: does 12 count? |

Something else? See [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md). If you've been at this for more than 90 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Now answer the other questions in [`quiz.txt`](quiz.txt), without looking back. Save, then check: `py check.py 5g`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A colleague's program says that a password with 9 characters is longer than one with 10. What could be wrong?

<details><summary>One good answer</summary>Maybe it compares texts and not numbers. Between texts, "9" is bigger than "10", because the first character decides, like in a dictionary. <code>int(...)</code> or <code>len(...)</code> gives real numbers.</details>

## Stop point
✅ Good place to stop, or carry on with [5h: if, elif, else](../5h_if_else/README.md).

## Optional challenge
Find out in the REPL what `True + True` is. Then think of a way to count how many of three questions were answered with `True`. (Not graded.)

---
← [5f: text into numbers](../5f_converting/README.md) · Next: **[5h: if, elif, else →](../5h_if_else/README.md)**
