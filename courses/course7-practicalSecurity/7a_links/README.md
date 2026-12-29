# 7a: Taking a link apart

[README](../../../README.md) › [Courses](../../README.md) › [course7](../README.md) › **7a: taking a link apart**

**Time:** 30–45 min · **Before you start:** [course3: security foundations](../../course3-securityFoundations/README.md)

**Ready?** Can you read who owns a name, starting from the right? If not, reread [2d](../../course2-networks/2d_dns/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3h: what's the best way to check a message that you don't trust?
   <details><summary>Answer</summary>In a way that the sender doesn't control: go to the website as you always do, or call a number that you already have.</details>
2. From 2d: how do you read who owns a name?
   <details><summary>Answer</summary>From the right: the last two parts are the registered name.</details>
3. From 2f: what are the parts of a URL?
   <details><summary>Answer</summary>The protocol, the host, sometimes a port, the path, and sometimes something after a question mark.</details>

## Why it matters
"Is this link safe?" is the question you'll hear most, at work and at home. You can answer it without clicking, if you know which part to look at.

## You will be able to
- take any link apart without opening it
- recognize five tricks that hide the real owner
- write a dangerous link down safely

## New words
- **[lookalike domain](../../course0-computerFoundations/GLOSSARY.md#lookalike-domain)**: a name that looks like another one, to fool people.
- **[defang](../../course0-computerFoundations/GLOSSARY.md#defang)**: to write a link so that nobody can click it by accident.

## The idea

> 🎫 **From Mia, in the shop:** "I collected some links from my mail this week. Which ones can I trust?"

**1. Only one part tells you who owns it.** This is 2d and 2f again, used as a tool:

![A long link taken apart. The host coastbank.example.member-area.example is marked, and in it the last two parts, member-area.example, are orange: that is the owner. The path login and the part after the question mark say nothing about the owner.](link-parts.svg)

In words: the **host** is everything between `//` and the next `/`. Its last two parts are the owner: here `member-area.example`. The words before and after that can say anything.

(Some countries use three parts, like `shop.co.uk`. There, the owner is the last *three*.)

**2. Five ways to hide the owner:**

| Trick | Looks like | Really goes to |
|---|---|---|
| a known name in front | `coastbank.example.login-now.example` | `login-now.example` |
| a known name before an **@** | `coastbank.example@203.0.113.7` | `203.0.113.7`. What's before the @ is only a user name |
| a known name in the path | `login-now.example/coastbank.example/` | `login-now.example` |
| a letter that looks the same | `coаstbank.example`, with a Russian а | a completely different name. Computers write it as `xn--...` |
| a **redirect**: a good site that sends you on | `news.example/go?to=...` | whatever is after `to=` |

A name that's made to look like another one is a **lookalike domain**. A small typo works too: `coastbnak.example`.

**3. Strange signs after the `?`.** In a link, some characters are written as a `%` and two digits: `%3A` is a colon and `%2F` is a slash. So `https%3A%2F%2F` is `https://`. That's an encoding (3f), not a secret.

**4. Write it down safely.** In a ticket or a report, somebody could click on your example. So write `hxxps` in place of `https`, and `[.]` in place of every dot: `hxxps://login-now[.]example`. That's called **defanging**: you take the teeth out.

```mermaid
flowchart TD
    L["a link"] --> H["find the host:<br>from // to the next /"] --> A{"an @ in it?"}
    A -->|"yes"| A2["only look at<br>what's after it"] --> R
    A -->|"no"| R["read the last two parts:<br>that's the owner"] --> Q{"a second address<br>after the ?"}
    Q -->|"yes"| Q2["take that one<br>apart as well"]
    Q -->|"no"| D["is this the owner<br>that you expected?"]
    Q2 --> D
```

In words: find the host, skip everything before an @, read the last two parts, and look whether there's a second address after the question mark. Then ask: is this the owner I expected?

## More examples

Optional: four more links, all of them made up. The real museum is `citymuseum.example`.

**1. Two good ones that look different.** `https://tickets.citymuseum.example/today` and `https://citymuseum.example/tickets/today`. In the first one, "tickets" is in the host, in the second one it's in the path. The host ends in `citymuseum.example` both times, so both belong to the museum. Different isn't suspicious by itself.

**2. A hyphen isn't a dot.** `https://citymuseum-tickets.example/today`

| Read from the right | |
|---|---|
| host | `citymuseum-tickets.example` |
| last two parts | `citymuseum-tickets.example` |
| is that the museum? | no. It's one long name, and anybody can buy it |

Only a **dot** separates parts. With `tickets.citymuseum.example`, the museum decides. With a hyphen, whoever bought the name decides.

**3. A colon after the host.** What does the tool say to a longer link?

```
py desk.py link "https://files.citymuseum.example:8443/plan%20for%20june.pdf"

protocol:         https
host:             files.citymuseum.example
last two parts:   citymuseum.example
port:             8443
path:             /plan for june.pdf
```

`:8443` is the port (2h), and it doesn't change the owner. `%20` is a space. It's an unusual link, and it does belong to the museum.

**4. Now you.** A mail about a parking permit shows the blue text `https://citymuseum.example/parking`. You hold the mouse over it, without clicking, and at the bottom you read: `https://citymuseum.example-parking.example/map`. Who owns the page, and how do you write it in a ticket?

<details><summary>Answer</summary>

The host is `citymuseum.example-parking.example`, and its last two parts are `example-parking.example`. That's the owner, and not the museum. The hyphen makes it hard to see: "example-parking" is one word. And the blue text is only text, like the words in a letter: the sender can write anything there.

In the ticket: `hxxps://citymuseum[.]example-parking[.]example/map`

</details>

## Try it

This course has a small tool that takes a link apart. It works offline and never opens anything:

```powershell
cd courses\course7-practicalSecurity
py desk.py link "https://coastbank.example.login-now.example/start"
py desk.py link "https://news.example/go?to=https%3A%2F%2Flogin-now.example"
```

Always put the link between "quotes". A `&` or `?` means something to the terminal.

The tool shows the parts, and *you* decide. (For links like `shop.co.uk`, its "last two parts" is one part too short.)

## Your turn

Mia's links are in [`links.txt`](links.txt). Take each one apart, first by eye and then with the tool. Answer the questions in [`answers.txt`](answers.txt) and save. Then go back to the main course folder with `cd ..\..` and check: `py check.py 7a`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "it says coastbank, so it's the bank" | the word can be anywhere | only the end of the host counts |
| opening the link "to have a look" | the visit itself tells them that your address works, and the page may attack your browser | take it apart, don't open it |
| part of the link is missing in the tool | the terminal cut it at the `&` | put "quotes" around it |

## Explain it back
Why is `coastbank.example.login-now.example` not from Coastbank?

<details><summary>One good answer</summary>Whoever owns login-now.example can put any words they like in front of it. The owner is at the right side.</details>

## Stop point
✅ Good place to stop, or carry on with [7b: what an email doesn't show you](../7b_email_headers/README.md).

## Optional challenge
Take three links from your own mailbox (copy them with a right-click, don't open them), and take them apart. Many go through a redirect of a mailing company: who owns the first host? (Not graded.)

---
← [course7](../README.md) · Next: **[7b: what an email doesn't show you →](../7b_email_headers/README.md)**
