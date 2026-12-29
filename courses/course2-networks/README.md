# course2: How the internet and networks work

[README](../../README.md) › [Courses](../README.md) › **course2: networks**

How does a web page get from a computer on the other side of the world to your screen? And when it doesn't, where does it go wrong?
Security work is full of addresses, ports and names, so this course comes before the security courses.

**Before you start:** [course1](../course1-terminal/README.md). You'll type a handful of commands, and no programming is needed.
**Total time:** about 6–10 hours, spread over several sessions.
**Mentor checkpoint** at the end: go over your diagnosis report (2j) and the assessment (2k) together.

```mermaid
flowchart LR
    A["2a, 2b, 2c<br>networks and<br>addresses"] --> C["2d, 2e<br>names<br>and ports"] --> E["2f, 2g<br>the web"] --> F["2h<br>firewalls"] --> W["2l, 2m<br>Wi-Fi, and<br>cutting a network"] --> G["2i<br>the whole story"] --> H["2j<br>diagnosis"] --> I["2k<br>assessment"]
```

In words: first networks and addresses, then names and ports, then the web and firewalls, then Wi-Fi and cutting a network into pieces. 2i puts it all together, 2j uses it to solve problems, and 2k checks what stuck.

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| 2a | [What a network is](2a_what_is_a_network/README.md) | clients and servers, routers, Wi-Fi vs the internet | 20–30 min |
| 2b | [IP addresses](2b_ip_addresses/README.md) | private and public addresses, `ipconfig`, localhost | 25–40 min |
| 2c | [The same network or not](2c_same_network/README.md) | masks, the gateway, DHCP | 25–40 min |
| 2d | [DNS: from name to address](2d_dns/README.md) | `nslookup`, and reading a link from the right | 25–40 min |
| 2e | [Ports, TCP and UDP](2e_ports/README.md) | `netstat`, your own server, TCP vs UDP | 30–45 min |
| 2f | [HTTP: asking for a page](2f_http/README.md) | URLs, requests, headers, status codes | 40–60 min |
| 2g | [HTTPS and certificates](2g_https/README.md) | encryption, certificates, what the lock means | 25–35 min |
| 2h | [Firewalls](2h_firewalls/README.md) | rules, and why their order matters | 25–35 min |
| 2l | [Wi-Fi at home and at work](2l_wifi/README.md) | WPA2 and WPA3, the router's own settings, a false network in a café | 25–40 min |
| 2m | [Cutting a network into pieces](2m_subnets/README.md) | /25 and /26, which piece an address is in, and why | 30–45 min |
| 2i | [What happens when you open a website](2i_open_a_website/README.md) | the whole story in one diagram | 20–35 min |
| 2j | [Project: network diagnosis](2j_diagnosis/README.md) | five trouble tickets, one checklist | 45–75 min |
| 2k | [The assessment](2k_assessment/README.md) | 18 questions and a case, in two versions | 45–75 min |

**Why 2l and 2m before 2i?** They were added later, and a lesson keeps its letter forever, because your progress is saved under it. Follow the order of the table, not the alphabet.

## How it works

* You try the commands on your own PC. Your output differs from everybody else's, so the *questions* are about saved output, which is the same for everyone. All of that is made up.
* 2e and 2f use a small web server, [`practice_server.py`](practice_server.py), that runs on your own PC. Only your own PC can reach it.
* Check a lesson from the main course folder with `py check.py 2a` (change `2a` to the lesson).

> **Stay on your own side.** Everything in this course only looks at your own computer, or asks a public website for a page, as a browser does.
> Don't scan or test computers that aren't yours, unless their owner said in writing that you may.

**Next course:** [course3: security foundations](../course3-securityFoundations/README.md).

## Connects to

* **[trackF (PowerShell)](../trackF-powershell/README.md):** F6 reads a security log with an IP address on every line. Now you know what those are.
* **[trackG (SQL)](../trackG-sql/README.md):** G10 finds attackers by their source address.
* **[course3](../course3-securityFoundations/README.md)** builds on 2c, 2g, 2h and 2m: segmentation, encryption and defense in depth.
* **[course7](../course7-practicalSecurity/README.md)** uses 2d for suspicious links, 2l for what a Wi-Fi owner can see, 2g for certificates and 2f for web server logs.
* **[trackE (cryptography)](../trackE-crypto/README.md):** E9 tries every key, the way 2l's attacker guesses a short Wi-Fi password.
* **[course8](../course8-linux/README.md)** runs real services on Linux: 2e's listening ports and 2h's rules come back.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
