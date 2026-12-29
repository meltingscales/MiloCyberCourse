# D6: Scripts in a page

[README](../../../README.md) › [Courses](../../README.md) › [trackD](../README.md) › **D6: scripts in a page**

**Time:** 60–90 min · **Before you start:** [D4: who may see this?](../D4_access/README.md) (D5 isn't needed for this one)

**Ready?** What does the word `HttpOnly` in a cookie do? If you don't know, reread [D3](../D3_sessions/README.md).

> **Only at home.** You attack a small practice app on your own computer, which was written for this. Trying the same on somebody else's website is a crime in most countries, even if nothing breaks ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From D4: kim is logged in, and types another number into the address. Which question must the app ask before it shows the page?
   <details><summary>Answer</summary>If this thing belongs to kim (or if kim's role may see it).</details>
2. From D3: why does a cookie with <code>role=manager</code> prove nothing?
   <details><summary>Answer</summary>The visitor can write anything into their own cookies. The role has to come from the server's data.</details>
3. From 3d: why do you want several layers of protection, and not one very good one?
   <details><summary>Answer</summary>Each layer can fail. Then the next one still helps.</details>

## Why it matters
In 2005, a user of the website MySpace wrote a script into his own profile. Everybody who looked at it became his friend, and got the script into their profile too. After less than a day, it was over a million people. Nobody had clicked on anything strange: they had only looked at a page.

## You will be able to
- show that a page runs what a visitor wrote
- write a visitor's text into a page, so that it stays a text
- add a second layer that stops scripts anyway

## New words
- **[cross-site scripting (XSS)](../../course0-computerFoundations/GLOSSARY.md#cross-site-scripting-xss)**: a visitor's text that runs as a script in other people's browsers.
- **[escaping](../../course0-computerFoundations/GLOSSARY.md#escaping)**: writing special signs in another way, so that they're shown and don't do anything.

## The idea

**1. A page is text, and the text can come from a visitor.** Your app glues pages together: some marks from you, some words from a visitor. The browser gets the finished text, and doesn't know who wrote which part. If a visitor writes `<b>Hello</b>`, the word becomes bold. (If you did D5: it's the same idea with another reader. There it was the database, here it's the browser.)

**2. HTML can carry programs.** Between `<script>` and `</script>` stands a small program in the language JavaScript, and the browser runs it. That's normal: most websites use it. But if a *visitor* can write one into your page, it's an attack, called [cross-site scripting](../../course0-computerFoundations/GLOSSARY.md#cross-site-scripting-xss), or XSS:

![Mallory writes a message with a script. The app stores it. Ada opens the page, her browser runs the script, and the script can send requests with Ada's cookie](who-runs-it.svg)

In words: the script doesn't run on the server, and not at the attacker's place. It runs in the browser of everybody who opens the page, and it may do what *they* may do. `HttpOnly` (D3) hides the cookie from it, but the script can still press the buttons.

To show that it works, people use `alert(1)`. That's a harmless script that opens a little window with a 1 in it.

**3. The repair: escape when you write it into the page.** Some signs have a meaning in HTML. Each has another spelling that only *looks* like the sign. Python's module `html` does this [escaping](../../course0-computerFoundations/GLOSSARY.md#escaping) for you:

| The visitor writes | `html.escape()` makes | The visitor sees |
|---|---|---|
| `<` | `&lt;` | `<` |
| `>` | `&gt;` | `>` |
| `&` | `&amp;` | `&` |
| `"` | `&quot;` | `"` |

**Do it at the place where the text goes into the page**, for every text that isn't yours. Not when you store it: a name in the database should be the name. And not twice, or the visitor sees `&lt;`.

Quotes matter as well. In `<input value="...">`, a `"` ends the value, and what follows is read as HTML. That's why a text in there needs `html.escape()` too, and why your page needs quotes around the value.

**4. A list of bad words doesn't work, but a second layer does.** Somebody could remove every `<script>`. But there's also `<ScRiPt>`, and a picture with a script for the case that it doesn't load (`onerror`), and much more. Escaping doesn't need to know them.

What if you forget one place? For that, there's a second layer ([3d](../../course3-securityFoundations/3d_layers/README.md)). The server sends a header, the [Content Security Policy](../../course0-computerFoundations/GLOSSARY.md#content-security-policy-csp):

```python
return answer(body, headers={"Content-Security-Policy": "default-src 'self'"})
```

It tells the browser: only run scripts that come as a file from this website, and none that stand in the page itself. Then the attacker's script is in the page, but the browser refuses to run it.

## Demo

**Where:** a terminal in the folder `courses\trackD-webSecurity`. **Goal:** see the same text twice. [`demo.py`](demo.py) is a guest book that shows every message without escaping, and then with it.

```powershell
py web_lab.py D6 demo
```

Open <http://localhost:8080>, and sign with this message:

```html
<h1>I'm BIG</h1>
```

**You should see** a big heading in the first list, and in the second list exactly what you typed. Now press `Ctrl+U`: the browser shows the text of the page. **You should see** `&lt;h1&gt;I&#x27;m BIG&lt;/h1&gt;` near the end.

## More examples

Optional. Nothing here needs a browser, only Python and your eyes.

**1. An ordinary sentence.** Escaping isn't only for attacks:

```python
import html

print(html.escape("Is 5 > 3 & 2 < 4?"))
```

```text
Is 5 &gt; 3 &amp; 2 &lt; 4?
```

On the page, the visitor sees the sentence exactly as it was written.

**2. A name that gets longer and longer.** One programmer escapes when the name is *stored*. Another one escapes when it's *shown*:

```python
import html

name = "Marks & Moor"
stored = html.escape(name)
shown = html.escape(stored)
print(stored)
print(shown)
```

```text
Marks &amp; Moor
Marks &amp;amp; Moor
```

The page now shows `Marks &amp; Moor` to everybody, and a letter that's printed from the database says the same. The rule from part 3 avoids it: store the name as it is, and escape once, at the page.

**3. Escaping without quotes doesn't help.** A page puts the word back into a field, but the programmer forgot the quotes around the value:

```python
import html

word = "x onfocus=alert(1)"
print(f"<input value={html.escape(word)}>")
print(f'<input value="{html.escape(word)}">')
```

```text
<input value=x onfocus=alert(1)>
<input value="x onfocus=alert(1)">
```

`html.escape()` found nothing to change: there's no `<` and no quote in the word. In the first line, the value ends at the space, and `onfocus=` becomes a new part of the field: a script that runs when somebody clicks into it. In the second line, it's all one harmless value.

**4. Now you.** No attacker, only a colleague. Ada writes this into a chat that doesn't escape:

```
if a<b then stop the machine
```

What do the others see on the page? And why could that be dangerous in a factory?

<details><summary>Answer</summary>

They see only <code>if a</code>. For the browser, <code>&lt;b</code> begins the mark for bold text, and it reads everything up to the next <code>&gt;</code> as a part of that mark. The warning is gone, and nobody gets an error. With <code>html.escape()</code>, the whole sentence is there. So a missing escape isn't only a hole: it also loses honest people's words.

</details>

## Your turn

[`vulnerable.py`](vulnerable.py) is the lost and found of a school.

1. **Attack.** Start it with `py web_lab.py D6 vulnerable`, and work in the browser. First, add a message that opens a window with `alert(1)`. Then do the same with the search box. That one is harder: look at the page with `Ctrl+U`, and find where your word lands. Write both texts into [`attack.py`](attack.py).
2. **Repair.** Change [`fixed.py`](fixed.py), and send the header. Try your attacks on it in the browser, and also the honest message `Tom & Jerry <3`.

Check from the main course folder: `py check.py D6`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'web_lab'` | the app was started with VS Code's ▶ | apps start with `py web_lab.py ...`, in the folder `trackD-webSecurity` |
| the message shows `&lt;` on the page | it was escaped twice | once, where it goes into the page |
| the search attack only fills the box | your text is still inside `value="..."` | which sign ends the value, and which one ends the `<input`? |
| no window opens, but `Ctrl+U` shows the script | a browser extension or the header stops it | try it without extensions, and check that you started `vulnerable` |
| everybody's old message comes back | that's stored XSS: it's in the list | start the app again, and the list is fresh |
| `FILLMEIN` in the grader's message after a repair | the comment is still there | delete the comment with `FILLMEIN` |

If you've been at this for more than 180 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py D6`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A programmer escapes the messages, but not the names: "a name is short, nobody puts a script in there". What do you say?

<details><summary>One good answer</summary>The app doesn't check what a name looks like, so anything can be in there, and one place is enough. Escape every text that you didn't write yourself, wherever it goes into a page.</details>

## Stop point
✅ Good place to stop, or carry on with [D7: a click you didn't mean](../D7_csrf/README.md).

## Optional challenge
Add the header to `vulnerable.py`'s `page()`, without any escaping (and undo it afterwards). Which of your attacks still open a window? What can an attacker still do with `<h1>` and `<form>`? (Not graded.)

---
← [D5: SQL injection](../D5_sql_injection/README.md) · Next: **[D7: a click you didn't mean →](../D7_csrf/README.md)**
