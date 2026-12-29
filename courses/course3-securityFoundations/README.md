# course3: Security foundations

[README](../../README.md) › [Courses](../README.md) › **course3: security foundations**

What are we protecting, from whom, and what comes first? This course gives you the words and the way of thinking that all security work uses.
There's hardly any typing in it: you read situations, decide, and explain why.

**Before you start:** [course2](../course2-networks/README.md). No programming is needed.
**Total time:** about 8–12 hours, spread over several sessions.
**Mentor checkpoint** at the end: go over your security review (3m) and the assessment (3n) together.

```mermaid
flowchart LR
    A["3a, 3b, 3o<br>what matters,<br>the risks,<br>and who attacks"] --> B["3c, 3d<br>controls<br>and layers"] --> C["3e, 3f, 3g<br>access, hashes,<br>passwords"] --> D["3h, 3i<br>people, updates,<br>backups"] --> E["3j, 3k<br>logs and<br>incidents"] --> F["3l<br>the rules"] --> G["3m<br>project"] --> H["3n<br>assessment"]
```

In words: first what matters, what can go wrong and who's behind it, then how to protect it, then the most important controls one by one, then what to do when it goes wrong anyway. 3l is about what you may and may not do. 3m puts it all together, and 3n checks what stuck.

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| 3a | [What security protects](3a_what_we_protect/README.md) | assets, and the three goals: confidentiality, integrity, availability | 20–30 min |
| 3b | [Threats, weak spots and risk](3b_risk/README.md) | threat, vulnerability, exploit, and a risk score in a spreadsheet | 30–45 min |
| 3o | [Who attacks, and why](3o_who_attacks/README.md) | criminals, insiders, activists, states and bored people, and what that changes | 25–35 min |
| 3c | [Controls and the attack surface](3c_controls/README.md) | prevent, detect, recover; which doors to close | 25–35 min |
| 3d | [Least privilege and layers](3d_layers/README.md) | an access review, and why one lock is never enough | 25–35 min |
| 3e | [Who are you, and what may you do?](3e_who_are_you/README.md) | authentication, authorization, roles | 25–35 min |
| 3f | [Encoding, hashing and encryption](3f_encode_hash_encrypt/README.md) | Base64, SHA-256, keys, and checking a file | 40–60 min |
| 3g | [Passwords and MFA](3g_passwords/README.md) | salts, guessing, password managers, a second factor | 30–45 min |
| 3h | [Phishing and social engineering](3h_phishing/README.md) | the tricks, reading a sender, what to do after a click | 30–45 min |
| 3i | [Updates and backups](3i_patches_and_backups/README.md) | which update goes first, the 3-2-1 rule | 25–35 min |
| 3j | [Logs: what happened?](3j_logs/README.md) | reading a log, and seeing a break-in in it | 30–45 min |
| 3k | [When it goes wrong: incident response](3k_incident_response/README.md) | six steps, evidence, a timeline | 30–45 min |
| 3l | [The law and the rules](3l_law_and_ethics/README.md) | permission, scope, responsible disclosure | 20–30 min |
| 3m | [Project: a security review](3m_security_review/README.md) | review a small company, then handle its incident | 60–90 min |
| 3n | [The assessment](3n_assessment/README.md) | 19 questions and a case, in two versions | 45–75 min |

**Why 3o before 3c?** It was added later, and a lesson keeps its letter forever, because your progress is saved under it. Follow the order of the table, not the alphabet.

## How it works

* Every company, person and message in this course is made up.
* 3f and 3g use a small lab, [`crypto_lab.py`](crypto_lab.py), that runs on your own PC. Use made-up texts in it, never your real passwords.
* Check a lesson from the main course folder with `py check.py 3a` (change `3a` to the lesson).

> **This is a taste of Security+, not a preparation for it.** You'll know many of its ideas after this course. The exam asks for much more.

**Next course:** two are open now, and you can choose: [course6: Git](../course6-git/README.md) or [course7: practical security](../course7-practicalSecurity/README.md). [course4: your development environment](../course4-devEnvironment/README.md) opens after course3 too, and leads to Python. See the [course list](../README.md).

## Connects to

* **[course0](../course0-computerFoundations/README.md):** 0b's disguised file is back in 3h, and 0e's least privilege in 3d.
* **[course2](../course2-networks/README.md):** names (2d), ports (2e), certificates (2g) and firewalls (2h) are used all the time here. 3o's attackers meet 2m's separate networks.
* **[trackF (PowerShell)](../trackF-powershell/README.md)** and **[trackG (SQL)](../trackG-sql/README.md):** F6 and G10 find 3j's break-in pattern in a much longer log, automatically. G11 is 3i's list of waiting updates.
* **[course9](../course9-dataAutomation/README.md):** 9e counts leaked passwords (3g), and 9l sorts phishing mails with rules (3h).
* **[course7](../course7-practicalSecurity/README.md)** turns all of this into practice: suspicious links, hashes, login logs, a timeline. 7k's report has a part for what you don't know yet, as 3o asks.
* **[course6](../course6-git/README.md)** uses 3f's hashes as commit ids, and 3k's steps in an investigation (6l).
* **[course8](../course8-linux/README.md)** uses 3c, 3d and 3i to make a Linux server safer.
* **[trackE (cryptography)](../trackE-crypto/README.md)** shows what's inside 3f's encryption, with a pencil. It opens right after this course.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
