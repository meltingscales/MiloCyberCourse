# 2j: Project: network diagnosis

[README](../../../README.md) › [Courses](../../README.md) › [course2](../README.md) › **2j: project: network diagnosis**

**Time:** 45–75 min · **Before you start:** [2i: what happens when you open a website](../2i_open_a_website/README.md)

**Ready?** Can you tell in order what happens when you open a website? If not, reread [2i](../2i_open_a_website/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2i: the browser says "your connection is not private". Which step failed?
   <details><summary>Answer</summary>The secure connection (TLS): something is wrong with the certificate, or with the date on your PC.</details>
2. From 2e: what does `TcpTestSucceeded : False` tell you?
   <details><summary>Answer</summary>Nothing answered at that port: the program isn't running, or a firewall blocks it.</details>
3. From 0f: what's the first thing to do with an error message?
   <details><summary>Answer</summary>Read it, all of it: what does it say, and which kind of problem is it?</details>

## Why it matters
This is real work: helpdesks and security teams do it every day. And the way of thinking, step by step from near to far, works for far more than networks.

## You will be able to
- find the cause of a network problem step by step
- tell which tool answers which question
- write down what you found, so that somebody else can use it

## The idea

**1. Go from near to far, one step at a time.** Don't guess, and don't restart everything. Ask these questions in order. The first "no" is where the problem is:

```mermaid
flowchart TD
    A{"1. Do I have a real address?<br><b>ipconfig /all</b>"} -->|"no: 169.254..."| A1["no answer from DHCP"]
    A -->|"yes"| B{"2. Do I reach my router?<br><b>ping</b> the gateway"}
    B -->|"no"| B1["Wi-Fi, cable or router"]
    B -->|"yes"| C{"3. Do I reach the internet?<br><b>ping</b> an outside address"}
    C -->|"no"| C1["behind the router:<br>the provider. <b>tracert</b> shows where it stops"]
    C -->|"yes"| D{"4. Do names work?<br><b>nslookup</b>"}
    D -->|"no"| D1["DNS"]
    D -->|"yes"| E{"5. Does the service answer?<br><b>Test-NetConnection -Port</b>"}
    E -->|"no"| E1["that server, or a firewall"]
    E -->|"yes"| F["6. Read what the browser says:<br>certificate? status code?"]
```

In words:
1. `ipconfig /all`: do I have a normal address? 169.254 means that DHCP didn't answer.
2. `ping` the default gateway: does my own network work?
3. `ping` an address on the internet: does it work behind the router? If not, `tracert` shows how far you get.
4. `nslookup` a name: does DNS work?
5. `Test-NetConnection <name> -Port 443`: does the service on that server answer?
6. Then it's something in the browser: a certificate, or a status code.

**2. New tool: `tracert`** shows the routers on the way to an address, one per line. Lines with only `* * *` got no answer. If it stops right after your own router, the problem is at your provider.
(Some routers never answer. A few stars in the middle, with answers after them, mean nothing.)

**3. Ask "who else has it?"** One PC, or everybody? One website, or all of them? That's often the quickest clue. If your phone works on the same Wi-Fi, the router and the provider are fine.

## More examples

Four more tickets, shorter than the ones below, and with other causes. Read them if you want to see the checklist at work first.

**1. "The website is down!"** You go through the list for one PC:

| Step | Result |
|---|---|
| 1. address | `10.6.0.41`, normal |
| 2. ping the gateway | answers |
| 3. ping outside | answers |
| 4. nslookup | gives an address |
| 5. port 443 | `True` |
| 6. the browser | `404` |

Everything works, the server included. The person clicked an old bookmark, and that page has moved. Next step: open the front page, and search from there.

**2. It stops early.** The PC has `10.6.0.41`. `ping 10.6.0.1`, its gateway, says `Request timed out` four times. All colleagues are online. So it stops at step 2, and only for this PC: look at its cable or Wi-Fi. There's no point in testing DNS now. It *would* fail too, but only because nothing gets through.

**3. Stars that mean nothing.**

```text
Tracing route to 198.51.100.77 over a maximum of 30 hops

  1     2 ms     1 ms     1 ms  10.6.0.1
  2     9 ms     8 ms     9 ms  192.0.2.1
  3     *        *        *     Request timed out.
  4    17 ms    16 ms    17 ms  198.51.100.77

Trace complete.
```

Is line 3 the problem? No: line 4 is the goal, and it was reached *through* number 3. That router passes data on, and just doesn't answer questions about itself.

**4. Now you.** On floor 2 nobody reaches anything: no websites, and not the file server on floor 1 either. Floor 1 is fine. Where do you look, and what can you rule out without touching a PC?

<details><summary>Answer</summary>

Rule out the provider, DNS and the websites: floor 1 uses the same ones, and they work. Look at what only floor 2 shares: its switch, or the cable from there to floor 1. "Who else has it?" did most of the work.

</details>

## Try it

Run the checklist on your own PC while everything works, so you know what "good" looks like:

```powershell
ipconfig /all
ping 192.168.1.1
nslookup example.com
Test-NetConnection example.com -Port 443
tracert -d example.com
```

In the second line, use your *own* default gateway. `-d` makes `tracert` faster, because it doesn't look up names. Stop it with Ctrl+C if it takes too long.

## Your turn

Five colleagues need help. Each ticket has their complaint, and the output of the commands they ran. Go through the checklist for each one, and find the **first** step that fails:

[`ticket1.txt`](ticket1.txt) · [`ticket2.txt`](ticket2.txt) · [`ticket3.txt`](ticket3.txt) · [`ticket4.txt`](ticket4.txt) · [`ticket5.txt`](ticket5.txt)

Write your answers in [`answers.txt`](answers.txt), save, and check: `py check.py 2j`.

**For your portfolio (not graded):** write a short report about one ticket, for a colleague who knows nothing about networks. Four lines are enough:

> * **Problem:** what did the person notice?
> * **What I checked:** which steps worked, and which one failed?
> * **Cause:** what is wrong, and how do I know?
> * **Next step:** what should be done, and by whom?

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| starting at the end ("it must be the website") | you skip the step that fails | always begin at step 1 |
| `ping` fails, but the website works | some servers don't answer a ping on purpose | test the port instead (step 5) |
| changing three things at once | if it works again, you don't know why | change one thing, test, and write it down |

## Explain it back
Why is "can I reach an address, but not a name?" such a useful question?

<details><summary>One good answer</summary>It splits the problem in two. If the address works, then the PC, the Wi-Fi, the router and the provider are all fine, and only DNS is left.</details>

## Stop point
✅ Good place to stop, or carry on with [2k: the assessment](../2k_assessment/README.md).

## Optional challenge
Ask your mentor to break something small on purpose (like turning off the Wi-Fi, or a wrong DNS server) and find it with the checklist. (Not graded.)

---
← [2i: what happens when you open a website](../2i_open_a_website/README.md) · Next: **[2k: the assessment →](../2k_assessment/README.md)**
