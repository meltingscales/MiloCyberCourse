# 2h: Firewalls

[README](../../../README.md) › [Courses](../../README.md) › [course2](../README.md) › **2h: firewalls**

**Time:** 25–35 min · **Before you start:** [2g: HTTPS and certificates](../2g_https/README.md)

**Ready?** Can you say what a port is? If not, reread [2e](../2e_ports/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2g: which three things does a browser check in a certificate?
   <details><summary>Answer</summary>That it's for this exact name, that today is between its dates, and that a trusted authority signed it.</details>
2. From 2e: why should you close ports you don't need?
   <details><summary>Answer</summary>Every listening program is a door that somebody can knock on, and it may have a weak spot.</details>
3. From 2c: what does `192.168.1.0/24` mean?
   <details><summary>Answer</summary>The whole network of addresses that start with 192.168.1.</details>

## Why it matters
A firewall is the most common security tool there is: one is running on your PC right now. One rule in the wrong place can open a company to the world, or take it offline.

## You will be able to
- read a list of firewall rules
- predict what happens to a connection
- say what a firewall can't do

## New words
- **[firewall](../../course0-computerFoundations/GLOSSARY.md#firewall)**: a guard that allows or blocks network traffic, by rules.

## The idea

**1. A guard with a list.** A **firewall** looks at each connection: where from, where to, which port. Then it **allows** or **blocks** it. There's one in your router, one in Windows, and big ones between company networks.

**Inbound** means coming in, **outbound** means going out. Your home router normally blocks everything inbound that you didn't ask for, and lets outbound through. That's why you can open websites, while strangers can't connect to your laptop.

```mermaid
flowchart LR
    Y["your PC"] -->|"outbound: a request"| F["firewall"] --> W["website"]
    W -->|"the answer to it:<br>allowed"| F
    X["a stranger"] -->|"inbound, nobody asked:<br>blocked"| F
```

In words: your own request goes out, and its answer may come back in. A connection that a stranger starts from outside is stopped.

**2. The first match wins.** Many firewalls read their rules from top to bottom. The first rule that fits decides, and the rest isn't looked at:

```mermaid
flowchart TD
    A["from the internet<br>to port 3389"] --> R1{"rule 1:<br>port 443?"}
    R1 -->|"no"| R2{"rule 2: from the office,<br>port 3389?"}
    R2 -->|"no: not from the office"| R3{"rule 3:<br>port 3389?"}
    R3 -->|"yes"| B["BLOCK, and stop reading"]
```

In words: a connection from the internet to port 3389 doesn't match rule 1 or rule 2, but it does match rule 3, so it's blocked. Rule 4 isn't read anymore.

So the *order* matters. And the last rule is nearly always "block everything else": what isn't allowed on purpose, is forbidden. That's called **default deny**.
(Not every firewall works by order. In Windows' own firewall, a block rule beats an allow rule, wherever it is in the list.)

**3. What it can't do.** A firewall checks the door, not what's carried through it. If port 443 is open for your website, attacks on that website come in through 443 too. And if you open a bad attachment yourself, the malware can simply go *out*.
So a firewall is one layer of several, never the only one. You'll meet that idea again in course3, as **defense in depth**.

When Windows asks "allow this app to communicate on these networks?", a program wants to accept *inbound* connections. If you don't know why, say no. You can always allow it later.

## More examples

Rules get clearer when you walk through them. Here's another small list, with some connections to try. (Optional.)

```text
rule  from              to port   what to do
1     10.0.5.0/24       22        allow
2     anywhere          22        block
3     anywhere          80        allow
4     anywhere          any       block
```

**1. Three connections.**

| From, to port | Rule by rule | Result |
|---|---|---|
| `10.0.5.77`, 22 | rule 1: address fits, port fits | allow |
| `203.0.113.9`, 22 | rule 1: wrong address. Rule 2 fits | block |
| `203.0.113.9`, 25 | 1, 2 and 3: no. Rule 4 fits everything | block |

The *from* **and** the *port* both have to fit. In the second row, the right port alone wasn't enough for rule 1.

**2. Two rules in the wrong order.** Somebody swaps rules 1 and 2. Now `10.0.5.77` calls port 22, and the first rule says "anywhere, 22: block". Finished. The people in 10.0.5 are locked out, although their rule is still in the list. So put the exception *above* the general rule.

**3. The way out.** The rule for outbound traffic says: "to anywhere, port 443: allow". A browser uses it. So does a bad program that somebody opened by accident, when it sends files to `198.51.100.200`, port 443. For the firewall, the two look the same: right port, so allowed. That's why the firewall is only one layer.

**4. Now you.** A supplier at `198.51.100.40` has to reach port 8443. A colleague adds this as rule 5, at the bottom, and it doesn't work. Why? And where should it go?

<details><summary>Answer</summary>

Rule 4 matches everything, so rule 5 is never read. Put it anywhere above "block everything else". And write the supplier's address in *from*, not "anywhere": only they need that door.

</details>

## Try it

See your own firewall: open the Start menu, type **Windows Security**, and choose **Firewall & network protection**. It should be on for all three kinds of network. Only look, and don't change anything.

The questions use the rules of a small office: **[`rules.txt`](rules.txt)**. Go through them from top to bottom, with your finger on the screen if it helps.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 2h`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| reading on after a rule matched | the first match decides | stop at the first rule that fits |
| turning the firewall off because something doesn't work | now everything is open | allow the one program or port you need |
| "we have a firewall, so we're safe" | it doesn't look inside what's allowed | updates, passwords and backups are still needed |

## Explain it back
Why is "block everything else" the last rule, and not the first?

<details><summary>One good answer</summary>The first match wins. At the top, it would match everything, and no other rule would ever be read.</details>

## Stop point
✅ Good place to stop, or carry on with [2l: Wi-Fi at home and at work](../2l_wifi/README.md).

## Optional challenge
Write rules for your own home: who may connect to your printer, and from where? Three rules are enough. (Not graded.)

---
← [2g: HTTPS and certificates](../2g_https/README.md) · Next: **[2l: Wi-Fi at home and at work →](../2l_wifi/README.md)**
