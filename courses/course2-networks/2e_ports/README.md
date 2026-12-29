# 2e: Ports, TCP and UDP

[README](../../../README.md) › [Courses](../../README.md) › [course2](../README.md) › **2e: ports, TCP and UDP**

**Time:** 30–45 min · **Before you start:** [2d: DNS](../2d_dns/README.md)

**Ready?** Can you look up a name with `nslookup`? If not, reread [2d](../2d_dns/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2d: what's the difference between "Non-existent domain" and "request timed out"?
   <details><summary>Answer</summary>The first is an answer: that name doesn't exist. The second means that the DNS server didn't answer at all.</details>
2. From 2b: what does it mean when a program connects to `localhost`?
   <details><summary>Answer</summary>It connects to this same computer. Nothing goes over the network.</details>
3. From 0d: how can you find out which program belongs to a PID?
   <details><summary>Answer</summary>In Task Manager's Details tab, or with <code>tasklist</code>.</details>

## Why it matters
An attacker's first question about a computer is: which ports are open? It should be yours too.

## You will be able to
- say what a port is, and name three common ones
- see which programs on your PC are listening
- explain the difference between TCP and UDP

## New words
- **[port](../../course0-computerFoundations/GLOSSARY.md#port)**: a number that says which program on a computer the data is for.
- **[protocol](../../course0-computerFoundations/GLOSSARY.md#protocol)**: an agreed way for programs to talk to each other.
- **[TCP and UDP](../../course0-computerFoundations/GLOSSARY.md#tcp-and-udp)**: two ways to send data: TCP checks that everything arrives, UDP just sends.

## The idea

**1. The address finds the computer, the port finds the program.** One server can run a website, a mail service and more, all at the same address. The **port** number says which one you want. An apartment building is a good picture: the IP address is the building, the port is the door.

```mermaid
flowchart LR
    C["client"] -->|"203.0.113.80, port 443"| W
    C -->|"203.0.113.80, port 22"| S
    subgraph B["one computer: 203.0.113.80"]
        W["door 443<br>web server"]
        S["door 22<br>remote login (SSH)"]
        X["door 80<br>web server, plain HTTP"]
    end
```

In words: both arrows go to the same address, but to different ports, so they reach different programs.

Each kind of service has a **protocol** (its rules for talking) and a usual port:

| Port | Protocol | For |
|---|---|---|
| 22 | SSH | logging in to another computer, safely |
| 53 | DNS | finding addresses |
| 80 | HTTP | websites, not encrypted |
| **443** | **HTTPS** | websites, encrypted |
| 3389 | RDP | Windows Remote Desktop |

You write it after a colon: `203.0.113.80:443`. In a web address you normally leave it out, because the browser knows them.

**2. Listening.** A server program waits at its port: it's **LISTENING**. Every listening port is a door somebody can knock on, so a good rule is: *if you don't need it, close it*.
It also matters *where* it listens. `0.0.0.0:3389` means "for everybody on the network", and `127.0.0.1:5432` means "only for this computer".

**3. TCP or UDP?** These are the two ways to send the data itself:

```mermaid
sequenceDiagram
    participant A as TCP: sender
    participant B as TCP: receiver
    A->>B: hello, can we talk? (SYN)
    B-->>A: yes, go ahead (SYN-ACK)
    A->>B: fine! (ACK)
    A->>B: part 1, part 2, part 3
    B-->>A: I got them all
```

In words: with **TCP**, both sides first agree to talk (the "three-way handshake"). After that, the receiver confirms what it got, and what's lost is sent again.

**UDP** skips all that: it sends and doesn't look back. That's faster, and it's right when late data is useless: calls, games, live video, and short questions like DNS.
TCP is a registered letter, UDP is a postcard. The web, mail and file downloads mostly use TCP. (The newest version of HTTP runs on UDP, and does its own checking.)

## More examples

A few more doors to look at, if you like. The output is made up.

**1. Read a line from left to right.**

```text
  TCP    192.168.20.7:51544     198.51.100.30:22       ESTABLISHED     7720
```

This PC (`192.168.20.7`) has a connection with `198.51.100.30`, at port 22. That's SSH, so somebody is probably logged in to that other computer. The program that does it has PID 7720, and Task Manager can tell you its name (0d).
The 51544 is only a number that Windows picked for its own end of this conversation. The *known* port, here 22, tells you what it's about.

**2. Who can knock?**

```text
  TCP    127.0.0.1:8000         0.0.0.0:0              LISTENING       5204
  TCP    0.0.0.0:22             0.0.0.0:0              LISTENING       3380
```

Both are waiting. The first listens on `127.0.0.1`, so only programs on this PC can reach it. The second listens on `0.0.0.0`: everybody on the network can knock. Look at that one first, and ask whether it's needed.

**3. TCP or UDP?** Ask: is a missing piece worth waiting for?

| What | Missing piece? | So |
|---|---|---|
| sending a contract by mail | a missing page is a disaster | TCP |
| a baby monitor, live | the next second is already here | UDP |
| "which address has this name?" | one small question: just ask again | UDP |

**4. Now you.** You test one server twice. Is it switched off? What do you know now?

```text
files.example.org   port 443   TcpTestSucceeded : True
files.example.org   port 22    TcpTestSucceeded : False
```

<details><summary>Answer</summary>

It's on: something answered at door 443. At door 22 nobody answered *you*. Either no program listens there, or something on the way, like a firewall, stops you. For a server on the internet, that second door may well be closed on purpose.

</details>

## Try it

**1. Start a server of your own.** From the main course folder:

```powershell
py courses/course2-networks/practice_server.py
```

It says it's running, and it keeps running. It only listens on `127.0.0.1`, so nobody else can reach it.

**2. Find its door.** Open a **second** terminal (the **+** in VS Code's terminal panel), and run:

```powershell
netstat -ano | findstr 8080
```

`netstat` lists connections, and `findstr` keeps only the lines with 8080. The columns are: protocol, local address, remote address, **state**, and the PID of the program.

**3. Test a port on another computer:**

```powershell
Test-NetConnection example.com -Port 443
```

`TcpTestSucceeded : True` means that something answered at that door. Only test computers that are yours, or that are meant to be visited, like a public website. Trying lots of ports on somebody else's computer isn't OK.

**4.** Stop the server with **Ctrl+C** in the first terminal. Run the `netstat` line again: the door is gone.

Some questions use a saved list, **[`netstat.txt`](netstat.txt)**.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 2e`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `Port 8080 is already in use` | the practice server (or something else) is running already | find the other terminal, and press Ctrl+C there |
| `can't open file ... practice_server.py` | you're in another folder (1e) | `cd` to the main course folder first |
| `netstat` shows nothing for 8080 | the server isn't running | start it in one terminal, and use a second one for `netstat` |

## Explain it back
Why can one computer run a website and a remote-login service at the same address?

<details><summary>One good answer</summary>They listen on different ports. The address brings the data to the computer, and the port number to the right program.</details>

## Stop point
✅ Good place to stop, or carry on with [2f: HTTP: asking for a page](../2f_http/README.md).

## Optional challenge
Run `netstat -ano | findstr LISTENING` on your own PC, pick one PID and look it up in Task Manager. What is it? (Not graded.)

---
← [2d: DNS: from name to address](../2d_dns/README.md) · Next: **[2f: HTTP: asking for a page →](../2f_http/README.md)**
