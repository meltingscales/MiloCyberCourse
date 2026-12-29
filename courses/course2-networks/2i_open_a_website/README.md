# 2i: What happens when you open a website

[README](../../../README.md) › [Courses](../../README.md) › [course2](../README.md) › **2i: what happens when you open a website**

**Time:** 20–35 min · **Before you start:** [2h: firewalls](../2h_firewalls/README.md)

**Ready?** Can you say what DNS, a port and a certificate do, in one sentence each? If not, reread [2d](../2d_dns/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2h: what does "the first match wins" mean?
   <details><summary>Answer</summary>The firewall reads the rules from the top, and the first one that fits decides.</details>
2. From 2f: whose problem is a status code that starts with 5?
   <details><summary>Answer</summary>The server's.</details>
3. From 2c: how does your PC know its DNS server?
   <details><summary>Answer</summary>It got it from DHCP, together with its address and gateway.</details>

## Why it matters
"What happens when you type a web address and press Enter?" is a famous question in job interviews. After this lesson you can answer it.

## You will be able to
- tell the whole story, from name to page
- see in which step a problem or a delay is

## New words
- **[cache](../../course0-computerFoundations/GLOSSARY.md#cache)**: a copy that's kept for a while, so it doesn't have to be fetched again.

## The idea

Nothing here is new. This lesson puts everything you've learned in a row.

**1. The whole story.** You type `https://www.example.com` and press Enter:

```mermaid
sequenceDiagram
    participant B as Your PC
    participant D as DNS server
    participant W as Web server
    B->>D: 1. which address is www.example.com?
    D-->>B: 203.0.113.80
    B->>W: 2. connect to 203.0.113.80, port 443 (TCP)
    W-->>B: yes, go ahead
    B->>W: 3. let's encrypt this. Who are you? (TLS)
    W-->>B: here's my certificate
    Note over B: name, dates and issuer OK?
    B->>W: 4. GET / (HTTP, now encrypted)
    W-->>B: 5. 200 OK + the page
    Note over B: 6. the browser draws the page, and asks for its pictures the same way
```

In words:
1. **Name to address** (2d): the PC asks DNS for the address.
2. **Connect** (2b, 2c, 2e): it opens a TCP connection to that address, on port 443. The address is on another network, so everything goes through the gateway, and firewalls on the way must allow it (2h).
3. **Make it safe** (2g): both sides agree on encryption, and the browser checks the certificate.
4. **Ask** (2f): the browser sends the HTTP request.
5. **Answer** (2f): the server sends a status code and the page.
6. **Draw**: the browser shows the page. A page often needs dozens of pictures and scripts, and each one is another request.

**2. Why the second time is faster.** Your PC and browser keep copies: of DNS answers, of pictures, of whole pages. Such a **cache** saves steps. It's also why you sometimes see an old version of a site.

**3. Every step can fail in its own way.** That's what makes this story so useful:

| Step | If it fails you see |
|---|---|
| 1. DNS | "server not found", "can't find the address" |
| 2. connect | "took too long to respond", "refused to connect" |
| 3. TLS | "your connection is not private" |
| 4–5. HTTP | a page with 403, 404 or 500 |

## More examples

Want to use the story a few more times? Here are four short cases, all made up.

**1. Where did the time go?**

```text
DNS        310 ms
connect     14 ms
secure      28 ms
wait        60 ms
```

The web server is quick: 60 ms. Nearly all the time went into finding the address. So making the *website* faster wouldn't help. Look at the DNS server. And the second visit will feel fine, because the address is then in the cache.

**2. An error also says what worked.** The steps come in order, so the step that fails proves the ones before it:

| The browser shows | Worked | Stopped at |
|---|---|---|
| "can't find the address" | nothing yet | 1, DNS |
| "refused to connect" | DNS | 2, connect |
| "your connection is not private" | DNS, connect | 3, TLS |
| a page with "404" | DNS, connect, TLS | 5, the server's answer |

**3. Two people, two websites.** A company moves its site to a new server. An hour later, Kim sees the new site, and Sam still sees the old one. Nobody did anything wrong. Sam's PC looked up the address this morning, and still has the *old* answer in its cache. After a while it asks again, and gets the new one.

**4. Now you.** Instead of a name, you type `https://203.0.113.15` into your browser. Which step is skipped? And at which step will it probably go wrong?

<details><summary>Answer</summary>

Step 1: there's no name, so there's nothing to ask DNS. Connecting works. Then comes step 3: a certificate is nearly always for a *name*, like www.example.com, and you typed a number. The names don't match, so the browser warns.

</details>

## Try it

Watch it happen. Open a new tab in your browser, press **F12**, choose the **Network** tab, and go to <https://example.com>. Click on the first request and find **Timing**: DNS lookup, connection, SSL (that's TLS), and waiting for the server.

The questions use a saved, simplified log: **[`trace.txt`](trace.txt)**.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 2i`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| thinking DNS sends the page | it only gives the address | the page comes from the web server |
| "refused to connect" means DNS is broken | the PC already had an address by then | look at step 2: the server or a firewall |
| no DNS step in the Timing tab | the answer was in the cache | that's normal the second time |

## Explain it back
Tell the whole story, out loud, without looking: what happens after you press Enter?

<details><summary>One good answer</summary>Name to address with DNS. Connect to that address on port 443. Agree on encryption and check the certificate. Send the HTTP request. Get a status code and the page. Draw it, and fetch the pictures.</details>

## Stop point
✅ Good place to stop, or carry on with [2j: project: network diagnosis](../2j_diagnosis/README.md).

## Optional challenge
Draw the story on paper, from memory, and compare it with the diagram. (Not graded.)

---
← [2m: cutting a network into pieces](../2m_subnets/README.md) · Next: **[2j: project: network diagnosis →](../2j_diagnosis/README.md)**
