# 7h: Watching the network

[README](../../../README.md) › [Courses](../../README.md) › [course7](../README.md) › **7h: watching the network**

**Time:** 40–60 min · **Before you start:** [7g: a week of logins](../7g_login_log/README.md)

**Ready?** Can you say what a DNS question is? If not, reread [2d](../../course2-networks/2d_dns/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 7g: how do you recognize a program in a log?
   <details><summary>Answer</summary>By its rhythm: exactly every hour, also at night. People aren't that regular.</details>
2. From 2d: what does DNS do?
   <details><summary>Answer</summary>It turns a name into an address.</details>
3. From 2f: what's the difference between GET and POST?
   <details><summary>Answer</summary>GET asks for something, POST sends something.</details>

## Why it matters
Every program that wants something from the internet first asks for a name. Whoever watches those questions sees what a computer is doing, even when everything is encrypted.

## You will be able to
- see which hosts a web page really talks to
- read a list of DNS questions
- recognize a rhythm that no human makes

## New words
- **[developer tools](../../course0-computerFoundations/GLOSSARY.md#developer-tools)**: a part of every browser that shows what a page does behind the screen: `F12`.
- **[beacon](../../course0-computerFoundations/GLOSSARY.md#beacon)**: a program that reports to its owner again and again, at fixed times.

## The idea

> 🎫 **From Sam, in the workshop:** "My PC is slow since last week. Omar says that you can see what it's doing?"

**1. One page, many conversations.** You open one news page. Your browser then gets pictures, styles, statistics and ads, often from companies you've never heard of. That's 2i again, and now you can watch it: press `F12`, and choose **Network**.

```mermaid
sequenceDiagram
    participant B as your browser
    participant N as news.example
    participant C as cdn.news.example
    participant T as tracker.ad-market.example
    B->>N: GET /today
    N-->>B: 200, the page
    B->>C: GET bridge.jpg
    C-->>B: 200, a picture
    B->>T: GET pixel.gif?page=today&visitor=81f3
    T-->>B: 200, 1 invisible dot
```

In words: the page comes from the news site and the picture from its own second server. The last one is different. It's a picture of one invisible dot, and asking for it tells the ad company which page you read. Many sites have one, and it's not an attack. But now you know who's watching.

**2. DNS tells on you.** With HTTPS nobody can read *what* you do on a site. But the DNS question before it, "what's the address of `news.example`?", often isn't encrypted. So a company can keep a list of all the names that its computers ask for. It's one of the most useful logs there is.

**3. Programs have a rhythm.** People click in fits and starts. A program that reports to its owner does it like a clock. That's called a **beacon**:

![Two rows of dots on a line from 10:00 to 10:30. In the top row, a person's questions, with irregular gaps. In the bottom row, one program's questions, exactly one minute apart.](rhythm.svg)

In words: the top row is what an ordinary PC asks for, at uneven moments. The bottom row is one name, asked for exactly every minute. (In your exercise, the rhythm is a different one.)

Two signs together make it suspicious: an exact rhythm, *and* names with random letters in front, like `k7wm2xq9tnba.something.example`. Why random? The answer to such a question can't come from a cache (2d), so every single one reaches the attacker. The letters themselves can also be data that's being smuggled out.

**4. A sign isn't proof.** Updates, clocks and chat programs also have a rhythm. So you don't say "it's a virus". You say "this computer asks for this name in an exact rhythm, and I can't explain it", and then you look at the computer (0d): which program is doing it?

## Try it

**In your browser:** press `F12`, click **Network** (in Firefox too), and then load a news site again with `F5`. How many lines are there? Click on **Domain** to sort them (if you don't see that column, right-click on the header of the table to add it). How many different companies are there? Close it with `F12`.

**In the terminal:** your PC remembers the names that it asked for a short time ago:

```powershell
ipconfig /displaydns
Resolve-DnsName example.com
```

Do you recognize them all? Don't be alarmed by strange names: Windows and your programs have many of their own.

This is your own computer, so you may look as much as you like. On a network that isn't yours, watching other people's traffic without permission is against the law in most countries (3l).

## Your turn

[`page.txt`](page.txt) is one page in the Network tab, and [`names.csv`](names.csv) has half an hour of DNS questions from the office. Open the second one in a spreadsheet and sort it by name. Answer the questions in [`answers.txt`](answers.txt), save, and check from the main course folder: `py check.py 7h`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the Network tab is empty | it only shows what happens while it's open | load the page again with `F5` |
| "five other companies: this site is hacked" | that's how most sites work | annoying, but normal |
| "every minute, so it's malware" | many good programs are regular too | it's a reason to look, not proof |

## Explain it back
The connection is encrypted. What can the owner of the Wi-Fi still see?

<details><summary>One good answer</summary>Often the names of the websites, from the DNS questions, and when and how much you send. Not the pages themselves, and not your passwords.</details>

## Stop point
✅ Good place to stop, or carry on with [7i: which update first?](../7i_updates/README.md).

## Optional challenge
Open the same news site with and without an ad blocker, and compare the number of requests in the Network tab. (Not graded.)

---
← [7g: a week of logins](../7g_login_log/README.md) · Next: **[7i: which update first? →](../7i_updates/README.md)**
