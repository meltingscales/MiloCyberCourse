# D7: A click you didn't mean

[README](../../../README.md) › [Courses](../../README.md) › [trackD](../README.md) › **D7: a click you didn't mean**

**Time:** 60–90 min · **Before you start:** [D6: scripts in a page](../D6_scripts/README.md)

**Ready?** What does a browser do with a cookie, each time it asks the same website for something? If you don't know, reread [D3](../D3_sessions/README.md).

> **Only at home.** You attack a small practice app on your own computer, which was written for this. Trying the same on somebody else's website is a crime in most countries, even if nothing breaks ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From D6: where does an XSS script run: on the server, or in a browser?
   <details><summary>Answer</summary>In the browser of everybody who opens the page.</details>
2. From D3: what does the server know about you, when a request with your cookie arrives?
   <details><summary>Answer</summary>It finds the session with this id, and takes the request as yours.</details>
3. From 3h: a mail wants you to click on a link right now. What do you do?
   <details><summary>Answer</summary>Don't use anything from the message. Go to the website the way you always do.</details>

## Why it matters
In 2008, researchers at Princeton described how a page on the web could make a visitor's browser send money from their account at the bank ING Direct. The visitor didn't type anything, and no password was stolen. They were only logged in at the same time. (The bank repaired it.)

## You will be able to
- build a trap page for your own practice app
- explain why the server believes it
- protect a form with a token, and a cookie with `SameSite`

## New words
- **[CSRF](../../course0-computerFoundations/GLOSSARY.md#csrf)**: another website makes your browser send a request that you didn't want.
- **[CSRF token](../../course0-computerFoundations/GLOSSARY.md#csrf-token)**: a secret in your own form, which another website can't know.
- **[SameSite](../../course0-computerFoundations/GLOSSARY.md#samesite)**: a word in a cookie that says if it goes along when another website sends the request.

## The idea

**1. The cookie goes along, whoever asked.** A page can hold a form that goes to *another* website, and a small script that sends it. The browser then looks at where the request *goes*, and adds the cookies of that website:

![Ada is logged in to the lamp in one tab. A page with cats in the other tab sends a hidden form to the lamp. The browser adds the lamp's cookie, and the lamp goes on](cookie-goes-along.svg)

In words: Ada never pressed the button. But the request has her cookie, so the lamp thinks that she did. This is CSRF, cross-site request forgery. A forged request is one that looks real. Like [phishing](../../course3-securityFoundations/3h_phishing/README.md), it uses your rights and not a hole in your password. Only this time, a visit is enough.

**2. GET must never change anything.** A link in a mail, a picture in a page: all of them are GET requests, and the browser makes them without asking. If `/contact/delete?name=ben` deletes something, then a link is enough for an attack. So: **GET shows, POST changes.** That's a rule for every app, but it isn't enough yet: the trap above uses POST.

**3. A secret in the form: the token.** The other website can *send* a form to you, but it can't *read* your pages. So put something into your form that only your page knows, a [CSRF token](../../course0-computerFoundations/GLOSSARY.md#csrf-token):

```html
<form method="post" action="/lamp">
  <input type="hidden" name="token" value="5d0c81...">
```

The server makes the token with `secrets`, keeps it in the visitor's session, and writes it into each form. When the form comes back, it compares. No token or a wrong one: `403`.

Three things have to be right. The token is random. It belongs to *one* session, because an attacker can log in too and look at their own token. And a missing token is always wrong. ⚠️ If neither the session nor the form has one, both are `None`, and `None == None` is true!

**4. The browser helps: [SameSite](../../course0-computerFoundations/GLOSSARY.md#samesite).** This word in the cookie says when it goes along with requests that begin at *another* website:

| | a link that the visitor clicks | a form (POST), a picture |
|---|---|---|
| `SameSite=Strict` | no | no |
| `SameSite=Lax` | yes | no |
| `SameSite=None; Secure` | yes | yes |

`Lax` is right for most apps. Many browsers take it even if you write nothing, but not all of them do. So write it, and use the token as well: two layers, as in D6. Look at the first column, too: `Lax` doesn't save an app that deletes things with GET.

(Our practice apps say `SameSite=None`, so that you can see the attack.)

## Demo

**Where:** a terminal in the folder `courses\trackD-webSecurity`. **Goal:** a lamp that somebody else switches on. [`demo.py`](demo.py) is the lamp, and [`demo_trap.html`](demo_trap.html) is the page with the cats.

```powershell
py web_lab.py D7 demo --show
```

1. Open <http://localhost:8080> in Chrome, Edge or Firefox, and log in. **You should see** `The lamp is off`.
2. In the file explorer, go to the folder `D7_csrf`, and drag `demo_trap.html` into a new tab of the *same* browser. Wait two seconds.
3. **You should see** `The lamp is on`. In the terminal, look at the last `POST /lamp`: it has the cookie.

Open `demo_trap.html` in VS Code. It's a form with a hidden field, and one line of script that sends it.

## More examples

A few more situations from real life. If the lamp made it clear, go straight to your turn.

**1. Too strict for a shop.** A shop sets its cookie to `SameSite=Strict`. Ada is logged in. She clicks on the link "See your order" in a mail, and the shop says: "Please log in." She's confused. What happened?

The click came from another website (her webmail), so the browser left the cookie at home. When she then clicks on a link *inside* the shop, the cookie goes along, and she's logged in after all. Nothing was broken. For most shops, `Lax` is the better choice: the link works, and a foreign form still doesn't. `Strict` fits pages that nobody reaches from a mail, such as an admin page.

**2. A right token, from the wrong person.** The app checks whether the token is *one that it knows*:

```python
TOKENS = {"ada": "a81f", "mallory": "77c0"}     # short, so that you can read them

sent = "77c0"                                   # the trap sends this, with Ada's cookie
print("is it one of ours?", sent in TOKENS.values())
print("is it Ada's?      ", sent == TOKENS["ada"])
```

```text
is it one of ours? True
is it Ada's?       False
```

Mallory has an account too, so she has a real token: her own. The first question lets her trap through. The right question is always: is this the token of *this* session?

**3. No attacker at all.** A company sends a newsletter. The mail has a link `/unsubscribe?mail=ben@example.com`, and a visit to it unsubscribes Ben at once. On Monday, 300 people of the same company are gone from the list. Nobody clicked.

The reason is their mail filter: it opens every link in a mail to look for viruses. That's a GET request, and GET is supposed to be harmless. The repair: the link only *shows* a page, "Do you want to unsubscribe?", with a button. The button sends a POST.

**4. Now you.** A photo app has these pages. Which of them need a token?

```
GET  /photos?year=2026
POST /photo/title       (changes the title)
GET  /photo?id=7
POST /photo/share       (makes a photo public)
```

<details><summary>Answer</summary>

The two with POST, because they change something. A stranger's page can't do harm with the other two: the browser may load them, but the stranger doesn't get to read the answer. Sharing is the worst one here. Imagine that a visit to a page with cats makes your photos public.

</details>

## Your turn

[`vulnerable.py`](vulnerable.py) is a very small bank. Your account is `kim`, with the password `tulip-7`.

1. **The trap.** Look at the bank with `py web_lab.py D7 vulnerable --show`. Which request deletes a contact? Which one sends money, and with which fields? Then complete [`trap.html`](trap.html): a link that deletes the contact `ada`, and a form that sends 100 euros to `mallory`. Try it in the browser, or with:
   ```powershell
   py web_lab.py D7 attack
   ```
   (`attack.py` is finished here: it logs kim in, and opens your trap.)
2. **The repair.** The description at the top of [`fixed.py`](fixed.py) has three parts. Do them in this order, and look at the bank in the browser after each one. Then `py web_lab.py D7 attack fixed`.

Check from the main course folder: `py check.py D7`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'web_lab'` | the app was started with VS Code's ▶ | apps start with `py web_lab.py ...`, in the folder `trackD-webSecurity` |
| the trap says `cookies: none` | the address starts with `http://127.0.0.1:8080` | write `localhost`. For the browser, those are two different websites |
| the trap in the browser shows `401 Log in first` | you're logged in in another browser, or the bank was started again | log in once more, in the same browser. Safari and some strict settings refuse such cookies: use the terminal then |
| the money isn't sent | a field has the wrong name | compare each `name` with the form in the bank |
| honest visitors get `This form didn't come from our page` | one form has no token, or each page makes a new one | make the token once for each session, and write it into every form |
| `delete` shows `There's no page here` | the link still sends GET | a small form with a button for each contact |
| `FILLMEIN` in the grader's message after a repair | the comment is still there | delete the comment with `FILLMEIN` |

If you've been at this for more than 200 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py D7`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A friend says: "I use a very strong password, so nobody can send money from my account." What did they forget?

<details><summary>One good answer</summary>The attacker doesn't need the password. My friend is logged in already, and the browser sends the cookie along with a request that another page started. The bank has to check that the form really came from its own page.</details>

## Stop point
✅ Good place to stop, or carry on with [D8: files: paths and uploads](../D8_files/README.md).

## Optional challenge
Find a setting on a website that you use, one that needs your password again before it changes (for example the mail address). Why is that also a protection against CSRF? (Not graded.)

---
← [D6: scripts in a page](../D6_scripts/README.md) · Next: **[D8: files: paths and uploads →](../D8_files/README.md)**
