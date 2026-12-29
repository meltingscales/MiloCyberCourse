# D2: Forms, and what the visitor sends

[README](../../../README.md) › [Courses](../../README.md) › [trackD](../README.md) › **D2: forms, and what the visitor sends**

**Time:** 45–75 min · **Before you start:** [D1: how a web app answers](../D1_first_app/README.md)

**Ready?** Where in `request` is the value from `/room?name=lab`? If you don't know, reread [D1](../D1_first_app/README.md).

> **Only at home.** You attack a small practice app on your own computer, which was written for this. Trying the same on somebody else's website is a crime in most countries, even if nothing breaks ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From D1: what does the table of routes do?
   <details><summary>Answer</summary>It says which function answers which method and path.</details>
2. From 2f: what is the difference between a page that has no link, and a page that's protected?
   <details><summary>Answer</summary>Anybody who guesses the address gets a page without a link. A protected page is refused by the server.</details>
3. From 5p: what does <code>int("two")</code> do, and how does a program survive it?
   <details><summary>Answer</summary>It raises a ValueError. With try and except ValueError, the program goes on.</details>

## Why it matters
Around the year 2000, researchers found that several shop programs put the price into a hidden field of the page, and believed whatever came back. Customers could choose what they paid. It's one of the oldest mistakes on the web, and it's still made: the program trusts what the browser sends.

## You will be able to
- build a form, and read what it sends
- send a request that the form would never send
- check on the server, so that it doesn't matter what somebody sends

## New words
- **[form](../../course0-computerFoundations/GLOSSARY.md#form)**: fields on a page that a visitor fills in and sends.
- **[input validation](../../course0-computerFoundations/GLOSSARY.md#input-validation)**: checking what comes in, before you use it.

## The idea

**1. A form sends names and values.** This is a [form](../../course0-computerFoundations/GLOSSARY.md#form) in HTML:

```html
<form method="post" action="/book">
  <input type="hidden" name="place" value="roof">
  <input type="number" name="days" min="1" max="7">
  <button>Book</button>
</form>
```

`action` says where it goes, and each `name` becomes a key in a dictionary:

| `method` | The values travel | Your function finds them in | Used for |
|---|---|---|---|
| `get` | in the address, after the `?` | `request["query"]` | looking something up |
| `post` | in the body of the request | `request["form"]` | changing something: order, send, delete |

**2. The browser belongs to the visitor.** The form above only takes 1 to 7 days, and the price of a place isn't even visible. But who makes sure of that? The *browser*, on the visitor's computer. A visitor can change the page (every browser has tools for it), or send a request without any form:

![An honest visitor uses the form, and the browser checks. Somebody else sends days=90 or days=banana without a form. Both arrive at your function](two-ways.svg)

In words: your function gets names and texts, and can't see how they were made. `min`, `max` and `required` help honest people to avoid typos. They protect nothing. The same goes for `type="hidden"`: it only means that the page doesn't show it. ([2f](../../course2-networks/2f_http/README.md) said: hidden isn't protected.)

**3. So the server checks everything itself.** This is called [input validation](../../course0-computerFoundations/GLOSSARY.md#input-validation). Two rules are enough for most cases:

* **Name what's allowed, and refuse the rest.** `if kind not in PRICES` is such an [allowlist](../../course0-computerFoundations/GLOSSARY.md#allowlist). A list of what's forbidden always misses something.
* **Don't ask the visitor for what you know already.** The visitor says *what* they want, and how many. The price comes from your own data.

A check has three questions: is it there, is it the right kind (a whole number?), and is it in the right range?

## Demo

**Where:** a terminal in the folder `courses\trackD-webSecurity`. **Goal:** send what the form doesn't allow. [`demo.py`](demo.py) sells parking places.

```powershell
py web_lab.py D2 demo --show
```

Open <http://localhost:8080>, and type 90 into the field. **You should see** that the browser refuses. Now book 3 days, and look at the terminal: the last line of the request is `place=roof&days=3`. That's all the server gets.

Next, change the page itself. Right-click on the field with the number, and choose **Inspect**. The [developer tools](../../course0-computerFoundations/GLOSSARY.md#developer-tools) open, with the HTML of the field. Double-click on the `7` in `max="7"`, make it `700`, and press Enter. Now type 90, and book.

**You should see** `roof, 90 days: 360 euros`. Nothing on the server has changed. You only changed your own copy of the page.

## More examples

Extra practice with input that nobody expected. The programs run on their own, without `web_lab.py`.

**1. Empty isn't the same as missing.** A form asks for a city. Three requests arrive:

```python
for form in ({"city": "Rome"}, {"city": ""}, {}):
    city = form.get("city", "")
    if city == "":
        print(form, "-> please tell us the city")
    else:
        print(form, "->", city)
```

```text
{'city': 'Rome'} -> Rome
{'city': ''} -> please tell us the city
{} -> please tell us the city
```

The second visitor left the field empty. The third request never had a field, so it probably didn't come from the form. `.get("city", "")` makes both cases the same, and one check is enough.

**2. The allowlist is too strict for people.** A delivery can go `home` or to the `shop`:

```python
WAYS = {"home": 5, "shop": 0}

for typed in ("home", " Home ", "moon"):
    way = typed.strip().lower()
    print(repr(typed), typed in WAYS, way in WAYS)
```

```text
'home' True True
' Home ' False True
'moon' False False
```

`repr` shows the quotes, so that you see the spaces. First clean, then compare the *cleaned* text, and go on with that one. The list stays short, and people may type a big letter. The moon is still refused.

**3. What counts as a whole number?** More than you'd think:

```python
for text in ("7", " 7 ", "1_0", "-2", "2.5", "seven"):
    try:
        print(repr(text), "is", int(text))
    except ValueError:
        print(repr(text), "is refused")
```

```text
'7' is 7
' 7 ' is 7
'1_0' is 10
'-2' is -2
'2.5' is refused
'seven' is refused
```

`1_0` is 10 for Python. That's no problem, as long as you check the range of the *number* that comes out, and not the look of the text.

**4. Now you.** A shop sends gift boxes. Its form sends four fields: `address`, `ribbon` (yes or no), `weight` and `shipping_cost`. Which of them should the server take from the visitor?

<details><summary>Answer</summary>

<code>address</code> and <code>ribbon</code>: only the visitor knows those. (Still check them: is there an address, and is <code>ribbon</code> really yes or no?) The shop knows the weight of its own box, and calculates the cost from it. If a visitor may send the weight, everybody's box weighs 1 gram.

</details>

## Your turn

[`vulnerable.py`](vulnerable.py) is the ticket shop of a museum, with holes.

1. **Attack.** Start it with `py web_lab.py D2 vulnerable --show`. Order two tickets, and look at what the form sends. Then find the two values for [`attack.py`](attack.py): with the first one you pay nothing, and with the second one the shop owes *you* money. You can try them in the browser with **Inspect**, or in the terminal:
   ```powershell
   py web_lab.py D2 attack
   ```
2. **Repair.** [`fixed.py`](fixed.py) is a copy with the same holes. The description at the top says what it has to do. Then run your attack on it: `py web_lab.py D2 attack fixed`.

Check from the main course folder: `py check.py D2`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'web_lab'` | the app was started with VS Code's ▶ | apps start with `py web_lab.py ...`, in the folder `trackD-webSecurity` |
| the attack page shows 500 and `ValueError` | the shop tries to make a number out of your text | both values have to be whole numbers |
| your repair takes `-7` | only one end is checked | from 1 *and* up to 5 |
| the repair crashes without `price` | it still reads the field | leave the field out, and use `PRICES[kind]` |
| `FILLMEIN` in the grader's message after a repair | the comment is still there | delete the comment with `FILLMEIN` |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py D2`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A colleague says: "Our form only allows 1 to 5 tickets, so nobody can order 100." What do you answer?

<details><summary>One good answer</summary>The form runs in the visitor's browser, and they can change it, or send a request without it. It helps with typos. The check that counts is the one on the server.</details>

## Stop point
✅ Good place to stop, or carry on with [D3: cookies and sessions](../D3_sessions/README.md).

## Optional challenge
Send the request from PowerShell, without any browser: `curl.exe -d "kind=adult&number=2&price=1" http://localhost:8080/order`, while the shop is running. (Not graded.)

---
← [D1: how a web app answers](../D1_first_app/README.md) · Next: **[D3: cookies and sessions →](../D3_sessions/README.md)**
