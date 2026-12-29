# D9: Secrets, error pages and passwords

[README](../../../README.md) › [Courses](../../README.md) › [trackD](../README.md) › **D9: secrets, error pages and passwords**

**Time:** 75–120 min · **Before you start:** [D8: files](../D8_files/README.md)

**Ready?** What does a website store in place of your password, when it does it right? If you don't know, reread [3g](../../course3-securityFoundations/3g_passwords/README.md).

> **Only at home.** You attack a small practice app on your own computer, which was written for this. Trying the same on somebody else's website is a crime in most countries, even if nothing breaks ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From D8: what's safer: to repair the file name of a visitor, or to make a new one?
   <details><summary>Answer</summary>To make a new one. Then nothing in the old name can do harm.</details>
2. From 3g: what is a salt, and what is it good for?
   <details><summary>Answer</summary>Random text that's added to each password before hashing. Two people with the same password then have different hashes.</details>
3. From 3j: what should never be in a log?
   <details><summary>Answer</summary>Passwords, card numbers and private messages. Many people can read a log.</details>

## Why it matters
Most attacks begin with looking around. An error page that shows the program, a password in a log, a key on GitHub: nobody had to break anything to get them. In 2012, hashes of about 6.5 million passwords from LinkedIn appeared on the web, without salts, made with a fast hash. Many were guessed within days.

## You will be able to
- build an error page that helps you, and not an attacker
- keep a secret out of the program
- store passwords so that a stolen list is hard to use

## New words
- **[stack trace](../../course0-computerFoundations/GLOSSARY.md#stack-trace)**: the long error message with the lines of the program.
- **[slow hash](../../course0-computerFoundations/GLOSSARY.md#slow-hash)**: a hash that needs time on purpose, for storing passwords.

## The idea

**1. Two readers, two messages.** When an app crashes, Python makes a [stack trace](../../course0-computerFoundations/GLOSSARY.md#stack-trace): files, lines, values. For you it's gold. For an attacker too. So the two get different texts:

```mermaid
flowchart LR
    C["the app crashes"] --> N["make a number:<br>3f9a2c1b"]
    N --> V["for the visitor:<br>Something went wrong.<br>Our number: 3f9a2c1b"]
    N --> L["for the log:<br>3f9a2c1b, and<br>all the details"]
```

In words: the visitor gets a friendly sentence with a number. The same number stands in the log, next to the details. If the visitor calls you and says the number, you find the line.

**2. A secret doesn't belong in the program.** Programs get copied: to colleagues, to GitHub, into backups. And Git keeps every old version ([course6](../../course6-git/README.md)), so deleting the line later doesn't help. Then only a *new* secret helps. Give it to the app from outside, for example in an [environment variable](../../course0-computerFoundations/GLOSSARY.md#environment-variable). That's a value that belongs to the terminal and not to the file:

```python
code = os.environ.get("CLUB_ADMIN_CODE")      # None, if nobody has set it
```

Think about the case that nobody has set it. Then the door stays closed. (`None` again, as in D7!)

**3. Passwords: a salt, and a slow hash.** [3g](../../course3-securityFoundations/3g_passwords/README.md) said what to store: a [salt](../../course0-computerFoundations/GLOSSARY.md#salt) and a [hash](../../course0-computerFoundations/GLOSSARY.md#hash). Now you build it. One thing is new. A normal hash like SHA-256 is made to be fast, and that helps whoever stole the list: they can try billions of guesses. So for passwords there are [slow hashes](../../course0-computerFoundations/GLOSSARY.md#slow-hash). Python has `hashlib.scrypt`:

```python
salt = secrets.token_bytes(16)
result = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1).hex()
```

`n` says how much work it is. An honest login needs one calculation, so nobody notices. An attacker needs one for each guess, and because of the salt, all over again for each person. The salt isn't a secret. You store it next to the hash, or you couldn't check the password later.

(In 2026, OWASP recommends `n=2**17` for real apps. We take less, so that the checks don't take forever. In a real app, you'd also use a finished library.)

**4. Say little, write down the right things.** "No such member" tells an attacker which names exist. "Wrong name or password" tells nothing. In the log, write who, what, when and if it worked ([3j](../../course3-securityFoundations/3j_logs/README.md)), but never the password, not even a wrong one. It's often the right one with a typo, or the one for another website.

And here are the headers that real websites add. You know the first one from D6:

| Header | Tells the browser |
|---|---|
| `Content-Security-Policy: default-src 'self'` | don't run scripts that stand in the page |
| `X-Content-Type-Options: nosniff` | don't guess what kind of file it is |
| `Strict-Transport-Security: max-age=31536000` | for a year, only come over HTTPS |
| `Cache-Control: no-store` | don't keep a copy of this page (good for private pages) |

## Demo

**Where:** a terminal in the folder `courses\trackD-webSecurity`. **Goal:** feel the difference between fast and slow. [`demo.py`](demo.py) isn't a web app, so you start it directly:

```powershell
py D9_secrets_and_errors/demo.py
```

**You should see** something like this (your numbers are different):

```
The same password, for two people, each with their own salt:
  ada: salt 2d0368a24164...  hash 2e1d2247635479419d5817a6...
  ben: salt 079f923e2b11...  hash 2e66cf84295e00ecfcbf1d4c...
The same password and the SAME salt give the same hash: True
One guess with SHA-256: 0.0002 ms
One guess with scrypt:  29.1 ms
So scrypt makes guessing about 141,374 times slower
```

What takes an attacker one day with SHA-256 would take centuries with scrypt, on the same computer.

## More examples

Four short stories about things that say too much. None of them is needed for the exercise.

**1. An error page, read by a stranger.** This one is made up. It comes from the website of a library:

```
File "C:\Users\petra\Desktop\library-new\loans.py", line 48, in search
    rows = db.execute("SELECT titel, reader FROM loans_2026 WHERE ...
sqlite3.OperationalError: no such column: titel
```

There's no password in it, and it still helps an attacker:

| They read | They learn |
|---|---|
| `C:\Users\petra\Desktop` | the server is somebody's own Windows computer, and there's an account `petra` |
| `loans_2026`, `reader` | the names of a table and a column, for an SQL injection |
| `sqlite3` | which database it is, so which tricks work |

In the log, the same three lines help Petra to find her typo in a minute.

**2. "False" is true.** An environment variable is always a text. Somebody wants to switch the details off:

```python
import os

os.environ["SHOW_DETAILS"] = "False"        # as if you had set it in the terminal

if os.environ.get("SHOW_DETAILS"):
    print("details for everybody!")

if os.environ.get("SHOW_DETAILS") == "yes":
    print("this line isn't printed")
```

```text
details for everybody!
```

Every text that isn't empty counts as true, also the text `False`. Compare with one exact word. Then a typo, or nothing at all, means *off*, and that's the safe side.

**3. What the salt costs an attacker.** Somebody stole the list of a club with 1,000 members, and tries the 10,000 most common passwords. One scrypt takes 0.03 seconds:

```python
one_list = 10_000 * 0.03
print("without salt:", round(one_list / 60), "minutes")
print("with a salt: ", round(one_list * 1_000 / 60 / 60), "hours")
```

```text
without salt: 5 minutes
with a salt:  83 hours
```

Without a salt, each guess is calculated once and compared with all 1,000 hashes. With a salt, it has to be calculated again for each member. The salt isn't secret, and it still makes the work 1,000 times bigger.

**4. Now you.** Three lines from a log. One of them is a secret in disguise. Which one?

```
a)  login ok: 'ben' from 192.0.2.8
b)  reset mail sent to 'ben': https://club.example/reset?key=91be07d4
c)  error 7c11a0f2 in /events: ZeroDivisionError
```

<details><summary>Answer</summary>

<strong>b</strong>. Whoever opens this address may choose a new password for Ben, so the key in it is worth as much as his password. And many people can read a log: administrators, a backup, a company that stores logs. Write "reset mail sent to 'ben'", and leave out the address. Session ids and tokens don't belong there either.

</details>

## Your turn

[`vulnerable.py`](vulnerable.py) is the members' page of a boat club.

1. **Attack.** Start it with `py web_lab.py D9 vulnerable`. Click on News, and make the page crash by changing the address. Read the error page like an attacker: what does it tell you that opens another door? Write both values into [`attack.py`](attack.py), and run `py web_lab.py D9 attack`. Also register, log in with a wrong password, and look at the terminal.
2. **Repair.** [`fixed.py`](fixed.py) has four tasks. Do one after the other, and start the app in between. For the second one, set a code in the same terminal before you start the app:
   ```powershell
   $env:CLUB_ADMIN_CODE = "a code of your own"
   py web_lab.py D9 fixed
   ```

☕ After the second task is a good place for a break.

Check from the main course folder: `py check.py D9`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'web_lab'` | the app was started with VS Code's ▶ | apps start with `py web_lab.py ...`, in the folder `trackD-webSecurity` |
| `TypeError: ... must be bytes, not str`, or `a bytes-like object is required` | scrypt works with bytes | `password.encode()` makes bytes out of a text |
| the login always fails | the check uses a new salt | take the salt from the stored text: `stored.split("$")`, then `bytes.fromhex(...)` |
| the page of the treasurer opens without any code | `None == None` | ask `if ADMIN_CODE is None` first |
| the code isn't found, although you set it | it only counts in that terminal | set it in the terminal in which you start the app |
| `FILLMEIN` in the grader's message after a repair | the comment is still there | delete the comment with `FILLMEIN` |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py D9`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A colleague wants to store passwords with SHA-256, "because it can't be turned back". What's missing?

<details><summary>One good answer</summary>Nobody needs to turn it back. An attacker guesses, hashes the guess and compares, and with a fast hash that's billions of tries. So: a salt for each person, and a slow hash like scrypt.</details>

## Stop point
✅ Good place to stop, or carry on with [D10: project: a shop with seven holes](../D10_shop/README.md).

## Optional challenge
Open the developer tools (`F12`) on a website that you use, choose **Network**, reload the page and click on the first line. Which of the four headers does the website send? (Looking at the headers of a page that you open anyway is normal use, not a test.) (Not graded.)

---
← [D8: files: paths and uploads](../D8_files/README.md) · Next: **[D10: project: a shop with seven holes →](../D10_shop/README.md)**
