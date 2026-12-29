# 2d: DNS: from name to address

[README](../../../README.md) › [Courses](../../README.md) › [course2](../README.md) › **2d: DNS: from name to address**

**Time:** 25–40 min · **Before you start:** [2c: the same network or not](../2c_same_network/README.md)

**Ready?** Can you say what a default gateway is for? If not, reread [2c](../2c_same_network/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2c: where does your PC send data for an address outside its own network?
   <details><summary>Answer</summary>To the default gateway, the router.</details>
2. From 2b: what is `127.0.0.1`?
   <details><summary>Answer</summary>This computer itself, also called localhost.</details>
3. From 0b: which part of `invoice.pdf.exe` tells you what it really is?
   <details><summary>Answer</summary>The part after the <em>last</em> dot. In a domain name too, the end matters most.</details>

## Why it matters
Fake names are behind most phishing. If you can read a domain name properly, you see through nearly all of them. And "it's always DNS" is a running joke among network people, because it so often is.

## You will be able to
- explain what DNS does
- read the output of `nslookup`
- see who really owns a name in a link

## New words
- **[DNS](../../course0-computerFoundations/GLOSSARY.md#dns)**: the internet's address book: it finds the address that belongs to a name.
- **[domain name](../../course0-computerFoundations/GLOSSARY.md#domain-name)**: a name that somebody registered, like example.com.

## The idea

**1. People remember names, computers need addresses.** **DNS** (Domain Name System) is what connects the two. Before your browser can connect to `www.example.com`, your PC asks a **DNS server**: which address is that?

```mermaid
sequenceDiagram
    participant PC as Your PC
    participant D as DNS server
    participant W as Web server (203.0.113.80)
    PC->>D: which address is www.example.com?
    D-->>PC: 203.0.113.80
    PC->>W: may I have the page? (now it knows where to ask)
    W-->>PC: here it is
```

In words: first the PC asks the DNS server for the address. Then, separately, it connects to that address and asks for the page. DNS never sends the page itself.
It's like looking up a phone number and then making the call. (A difference: your PC remembers the answer for a while, in a **cache**, so it doesn't ask every time.)

**2. Reading `nslookup`.** This command asks DNS and shows the answer. It has two blocks, and that confuses everybody the first time:

![The first block, Server and Address, is the DNS server you asked. The second block, Name and Address, is the answer](nslookup.svg)

In words: the first two lines are *who you asked*, the DNS server. The last two lines are *the answer*: the name and its address. "Non-authoritative" only means that the answer came from a cache.

Two ways it can go wrong look alike, but mean very different things:

| You see | It means |
|---|---|
| `Non-existent domain` | the DNS server works, and says: that name doesn't exist. Usually a typo |
| `DNS request timed out` | the DNS server itself didn't answer |

**3. Read a name from the right.** In `login.shop.example.com`, somebody registered **`example.com`**. Whoever owns it can put anything they like in *front* of it:

![In paypal.com.account-check.example the part that counts is at the end: account-check.example](read-from-the-right.svg)

In words: `paypal.com.account-check.example` has nothing to do with PayPal. The registered name is at the end, `account-check.example`, and its owner put "paypal.com" in front to fool you.

So with a link: find the first single `/` after `https://`, and look at what's just *before* it.
(With some endings, like `.co.uk`, the registered name has three parts: `example.co.uk`.)

## More examples

Three more names and one more lookup, for who wants them.

**1. More than one answer.** (Made up.)

```text
PS C:\Users\sam> nslookup files.example.org
Server:  dns.office.example
Address:  10.8.0.2

Non-authoritative answer:
Name:    files.example.org
Addresses:  198.51.100.61
          198.51.100.62
```

The first block is still *who you asked*, 10.8.0.2. The name has two addresses, and both are right: two servers share the work. If one of them fails, the other still answers.

**2. Only a dot cuts a name.** Read from the right, and cut at the dots:

| Name | Registered part | Whose is it? |
|---|---|---|
| `harbor.bank.example` | `bank.example` | the owner of bank.example made "harbor" |
| `harbor-bank.example` | `harbor-bank.example` | somebody else, perhaps a stranger |

A hyphen is just a character in the name. So these two have nothing to do with each other.

**3. Behind the slash doesn't count.** Who owns this?

```text
https://travel.example/bank.example/login
```

Find the first single `/` after `https://`. Just before it stands `travel.example`, and that's the owner. The `bank.example` behind the slash is only the name of a page, and an owner can call a page anything.

**4. Now you.** "DNS is broken again", says a colleague, "the page of `rooms.example.net` doesn't open." You run `nslookup rooms.example.net`, and it answers `Address:  203.0.113.71`. Is your colleague right?

<details><summary>Answer</summary>

No. DNS had one job, to find the address, and it did it. The problem comes after that: the way to 203.0.113.71, or the server there. You've already ruled out one step, with one command.

</details>

## Try it

```powershell
nslookup example.com
```

Which part is the DNS server, and which is the answer? Your addresses will differ from the ones on this page. (You may see several addresses, and long IPv6 ones too.)

Then try a name that doesn't exist: `nslookup this-name-does-not-exist.example`

The questions use two saved lookups: **[`lookup-ok.txt`](lookup-ok.txt)** and **[`lookup-fails.txt`](lookup-fails.txt)**.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 2d`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| giving the first address as the answer | that's the DNS server | the answer is below, next to `Name:` |
| "the website is down", when only the name can't be found | DNS and the website are two different things | try another name; if that fails too, it's DNS |
| trusting a link because it *contains* a known name | anybody can put it in front | read from the right |

## Explain it back
Someone gets a link to `https://microsoft.com.secure-login.example/reset`. How do you explain that it isn't Microsoft's?

<details><summary>One good answer</summary>The part just before the first single slash decides: <code>secure-login.example</code>. Everything in front of it can be made up by whoever owns that name.</details>

## Stop point
✅ Good place to stop, or carry on with [2e: ports, TCP and UDP](../2e_ports/README.md).

## Optional challenge
Look at the last three links you got by e-mail. Rest your mouse on them *without clicking*, and read the name from the right. (Not graded.)

---
← [2c: the same network or not](../2c_same_network/README.md) · Next: **[2e: ports, TCP and UDP →](../2e_ports/README.md)**
