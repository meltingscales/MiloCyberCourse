# D5: SQL injection

[README](../../../README.md) › [Courses](../../README.md) › [trackD](../README.md) › **D5: SQL injection**

**Time:** 60–90 min · **Before you start:** [D4: who may see this?](../D4_access/README.md), and SQL's `WHERE` ([G1](../../trackG-sql/G1_select/README.md) and [G2](../../trackG-sql/G2_where_order/README.md); [G4](../../trackG-sql/G4_join/README.md) isn't needed, but it helps to picture bigger databases)

**Ready?** Which rows does `SELECT name FROM people WHERE team = 'sales' OR team = 'desk'` give? If you don't know, reread [G2](../../trackG-sql/G2_where_order/README.md).

> **Only at home.** You attack a small practice app on your own computer, which was written for this. Trying the same on somebody else's website is a crime in most countries, even if nothing breaks ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From D4: an app shows a link only to managers. Why isn't that enough?
   <details><summary>Answer</summary>The address behind it still works for everybody. The function itself has to check.</details>
2. From D2: what is the rule for prices, roles and other things that the server knows already?
   <details><summary>Answer</summary>Never take them from the visitor. Look them up in your own data.</details>
3. From G2: in <code>WHERE a OR b</code>, which rows do you get?
   <details><summary>Answer</summary>All rows where at least one of the two is true.</details>

## Why it matters
In 2015, attackers took the data of about 157,000 customers of the British phone company TalkTalk. The hole was an SQL injection on an old page, a kind of attack that had been known for more than ten years. The repair is one character long.

## You will be able to
- read a command from the database's point of view
- change what a command means, with nothing but a text
- repair it, so that no text can do that any more

## New words
- **[SQL injection](../../course0-computerFoundations/GLOSSARY.md#sql-injection)**: input that becomes a part of an SQL command, and changes what it does.
- **[query parameter](../../course0-computerFoundations/GLOSSARY.md#query-parameter)**: a `?` in an SQL command, whose value travels separately.

## The idea

**1. A text ends at the quote.** Many apps build an SQL command out of pieces, with an f-string:

```python
sql = f"SELECT name, phone FROM people WHERE secret = 0 AND team = '{team}'"
```

For the database, a text begins at one `'` and ends at the next. It gets the finished command, and doesn't know who wrote which part:

![With the input sales, there's one text between two quotes. With x' OR secret = 1 --, the visitor's quote ends the text, and the rest becomes a part of the command](quote.svg)

In words: the visitor typed a quote, and that ended the text early. What follows is read as SQL. This is an [SQL injection](../../course0-computerFoundations/GLOSSARY.md#sql-injection).

**2. Two tools are enough to begin.**

| You type | It does |
|---|---|
| `'` | ends the text |
| `--` | makes the rest of the line a comment, so that whatever comes after it (such as the programmer's own last quote) doesn't matter |

Between the two, you write what you want. With `OR`, you add rows ([G2](../../trackG-sql/G2_where_order/README.md)): the condition is true if *one* side is true. And if a number stands in the command without quotes, you don't even need the `'`.

In C, `;` did the same in a shell ([B3e](../../trackB-C/3e_dangerous/README.md), if you did that track). It's one idea: **data turned into a command**.

**3. The repair: a question mark.** Don't glue. Write a `?` where the value belongs, and give the value separately, in a list:

```python
sql = "SELECT name, phone FROM people WHERE secret = 0 AND team = ?"
rows = query(DB, sql, [team])
```

The `?` is a [query parameter](../../course0-computerFoundations/GLOSSARY.md#query-parameter). The database first reads the command, and knows what it means. Then it gets the value, which is only a value. A quote in it is a quote. You write no quotes around the `?`.

If the value needs a `%`, as with `LIKE`, then the `%` belongs to the value: `["%" + text + "%"]`.

**4. Why not forbid the quote?** Then O'Neil can't log in, and the attacker writes `or` in place of `OR`, or needs no quote at all. A list of forbidden things always misses one (D2). With `?`, nobody has to guess what an attacker may think of.

There's one gap: a `?` can only stand for a *value*, not for the name of a table or column. If a visitor may choose the column to sort by, compare it with an [allowlist](../../course0-computerFoundations/GLOSSARY.md#allowlist) of your own first.

## Demo

**Where:** a terminal in the folder `courses\trackD-webSecurity`. **Goal:** see the command change. [`demo.py`](demo.py) is a phone list. It shows the SQL on the page.

```powershell
py web_lab.py D5 demo
```

Open <http://localhost:8080>. In the first field ("glued"), search for `sales`. **You should see** Ada and Ben, and the command. Now search for this, in the same field:

```
x' OR secret = 1 --
```

**You should see** `The boss at home: 555-0100`, and this command:

```
SELECT name, phone FROM people WHERE secret = 0 AND team = 'x' OR secret = 1 --'
```

Paste the same text into the second field ("with ?"). **You should see** no result: there's no team with that strange name. The command has only a `?` in it.

## More examples

Optional. The programs use `sqlite3`, the database that comes with Python. `web_lab.py` uses it as well, behind `query()`. Each one starts with a new, tiny database in memory.

**1. No attacker, and still a crash.** A bar is called `Bar d'Or`:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE places (name TEXT, seats INTEGER)")
db.execute("INSERT INTO places VALUES (?, ?)", ["Bar d'Or", 24])

name = "Bar d'Or"
glued = f"SELECT seats FROM places WHERE name = '{name}'"
print(glued)
try:
    print(db.execute(glued).fetchall())
except sqlite3.OperationalError as error:
    print("error:", error)

print(db.execute("SELECT seats FROM places WHERE name = ?", [name]).fetchall())
```

```text
SELECT seats FROM places WHERE name = 'Bar d'Or'
error: unrecognized token: "'"
[(24,)]
```

(`fetchall()` gives all rows, as a list.) The glued text ends after `Bar d`. What's left, `Or'`, makes no sense: its quote begins a new text that never ends. With the `?`, the quote is an ordinary letter. An error like this one in a log is worth a look, even if nobody meant any harm.

**2. Quotes around the `?`.** An old command had quotes, and somebody put the `?` between them:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE places (name TEXT, seats INTEGER)")
db.execute("INSERT INTO places VALUES ('Lido', 60), ('Roma', 8), ('Mira', 24)")

try:
    print(db.execute("SELECT seats FROM places WHERE name = '?'", ["Roma"]).fetchall())
except sqlite3.ProgrammingError as error:
    print("error:", error)

print(db.execute("SELECT seats FROM places WHERE name = ?", ["Roma"]).fetchall())
```

```text
error: Incorrect number of bindings supplied. The current statement uses 0, and there are 1 supplied.
[(8,)]
```

Between quotes, a `?` is only a question mark: the command looks for a place with the name `?`. So it has room for 0 values, and you gave it 1. That's what the error says. Take the quotes away. With `?`, you never have to think about quotes again, and that's the point of it.

**3. Now you.** Three lines from three apps. Which one can be attacked?

```
a)  query(DB, "SELECT * FROM bills WHERE year = 2026")
b)  query(DB, f"SELECT * FROM bills WHERE team = '{team}' AND year = ?", [year])
c)  query(DB, "SELECT * FROM bills WHERE team = ? AND year = ?", [team, year])
```

<details><summary>Answer</summary>

<strong>b</strong>. It has a <code>?</code>, so it looks modern. But that protects only the year. The team is still glued in, and one place is enough. In a), nothing comes from a visitor at all. When you read code, don't look for a question mark. Look for an <code>f"</code> or a <code>+</code> in the command, and ask where that value comes from.

</details>

## Your turn

[`vulnerable.py`](vulnerable.py) is a help desk. The terminal shows every SQL command that it makes.

1. **Attack.** Start it with `py web_lab.py D5 vulnerable`. There are three places to attack, and [`attack.py`](attack.py) says what each one should do. For each one: read the command in the code, write it on paper with your text in it, and mark where the text ends *now*. Try it with `py web_lab.py D5 attack`.
2. **Repair.** Change the three commands in [`fixed.py`](fixed.py). Then `py web_lab.py D5 attack fixed`.

Also try the honest visitor: `o'neil`, with the password `green-door-4`. In the app with the holes, this login crashes. That's how such holes are often found: a normal name breaks the page.

Check from the main course folder: `py check.py D5`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'web_lab'` | the app was started with VS Code's ▶ | apps start with `py web_lab.py ...`, in the folder `trackD-webSecurity` |
| `OperationalError: unrecognized token`, or `near "...": syntax error` | the finished command isn't correct SQL | write it on paper with your text in it. Is there a quote left over? |
| `Wrong name or password` as admin | the password is still checked | what makes the rest of the line disappear? |
| `Incorrect number of bindings supplied` | the number of `?` and of values is different, or a `?` stands between quotes | one value for each `?`, and no quotes around it |
| the search finds nothing after the repair | the `%` signs are missing | they belong to the value: `"%" + text + "%"` |
| `FILLMEIN` in the grader's message after a repair | the comment is still there | delete the comment with `FILLMEIN` |

If you've been at this for more than 180 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py D5`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A programmer says: "I remove all quotes from the input, so we're safe." Name two problems.

<details><summary>One good answer</summary>Names like O'Neil stop working. And where a number stands in the command without quotes, an attacker needs none. With a question mark in the command, the input can't become a part of it at all.</details>

## Stop point
✅ Good place to stop, or carry on with [D6: scripts in a page](../D6_scripts/README.md).

## Optional challenge
Can you make the search of `vulnerable.py` show the *passwords* of the users? `UNION SELECT` adds the rows of a second question to the first one. Both need the same number of columns. (Not graded.)

---
← [D4: who may see this?](../D4_access/README.md) · Next: **[D6: scripts in a page →](../D6_scripts/README.md)**
