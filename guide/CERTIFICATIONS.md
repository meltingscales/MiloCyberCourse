# Certificates: what this course does for them

[README](../README.md) › [Start here](START-HERE.md) › **Certificates**

A **certificate** here is proof that you passed an exam about computers or security. Some employers ask for one.
(It has nothing to do with the [certificate](../courses/course0-computerFoundations/GLOSSARY.md#certificate) of a website.)

**This course is a taste, not exam preparation.** It teaches the everyday part of some exam topics, by doing. If you pass every lesson
here, you aren't ready for any of these exams yet. You do have a good start, and you know which topics you like.

You don't need to read this page to do the course. Come back when somebody mentions an exam, or when you're curious.

## Which exams we looked at

An exam has a public list of **objectives**: the things you should know or be able to do. We went through three lists, and chose
the objectives that you need at work and can practice on your own PC.

| Exam | About | We chose |
|---|---|---|
| CompTIA **Network+** (N10-009) | how networks work, and repairing them | 11 of 25 objectives |
| CompTIA **Security+** (SY0-801) | the broad start in security | 15 of 27 |
| ISC2 **Certified in Cybersecurity**, "CC" | the first ideas of security, for beginners | 12 of 19 |

"Chose" doesn't mean "finished". Of most of these objectives, we teach only a part.

We looked at these on 28 December 2026. Exams get new versions, and old ones stop. So always look at the exam's own page first:
[Network+](https://www.comptia.org/en-us/certifications/network/) · [Security+](https://www.comptia.org/en-us/certifications/security/v8/) ·
[CC](https://www.isc2.org/certifications/cc)

```mermaid
flowchart LR
    A["All objectives<br>of an exam"] --> B["The ones we chose"] --> C["The part that<br>our lessons teach"]
    A --> D["The rest: study it<br>somewhere else"]
    B --> D
```

In words: an exam asks more than we chose, and of what we chose, we teach a part. All the rest is for a book or another course.

## What you get here, and what you don't

| | In this course | Not in this course |
|---|---|---|
| **Networks** | addresses, cutting a network in halves (/25, /26), a safe Wi-Fi, [ports](../courses/course0-computerFoundations/GLOSSARY.md#port), [DNS](../courses/course0-computerFoundations/GLOSSARY.md#dns), [firewalls](../courses/course0-computerFoundations/GLOSSARY.md#firewall), finding out why a connection fails ([course2](../courses/course2-networks/README.md)) | cables, setting up switches, planning Wi-Fi for a building, routing between networks, harder subnet calculations, cloud |
| **Security** | the basic ideas, kinds of attackers, passwords and rights, [encryption](../courses/course0-computerFoundations/GLOSSARY.md#encryption), [phishing](../courses/course0-computerFoundations/GLOSSARY.md#phishing), reading logs, responding to an incident ([course3](../courses/course3-securityFoundations/README.md), [course7](../courses/course7-practicalSecurity/README.md), [course8](../courses/course8-linux/README.md)) | cloud, company policies, laws and contracts, plans for a disaster, risks of AI |

We left out **CompTIA A+** (two exams for a helpdesk job) on purpose. It asks a lot about repairing computers, phones and printers, and you can't learn that here.

To see every objective with its lessons, run this in the VS Code terminal, from the course folder:

```powershell
py scripts/cert_report.py          # what the course teaches
py scripts/cert_report.py --milo   # the same, and which of those lessons you passed
```

It's long, so scroll up to read it from the top. "Passed" means that your answers were right that day. It doesn't mean that you still know it: that's what
[your daily review](CHECKING-YOUR-WORK.md#your-daily-review-5-minutes) is for.

## Before you book an exam

An exam costs money, and a second try usually does too. So book only when all of this is true:

- [ ] I looked at the exam's own page **today**: which version is it, until when can I take it, what does it cost?
- [ ] I went through the official objectives, and studied the ones that this course leaves out.
- [ ] I passed several practice tests **with a clock running**, and with questions that I hadn't seen before. Doing the same test again mostly shows that you remember the test.
- [ ] I practiced tasks where you *do* something, such as setting up a firewall. The CompTIA exams have those too.
- [ ] I know my weakest topics, studied them again, and tested myself on them with new questions.
- [ ] I talked about it with Henry, and we both think it's a good moment.

**Never use "brain dumps"**: lists of real exam questions that somebody leaked. It's cheating, you can lose your certificate for it, and the answers are often wrong.
It also teaches you nothing you can use at work. If a site promises "the real questions", close it. Good practice tests say that they wrote their own questions.

No exam in sight? That's fine. What you can do counts more than a certificate, and your work in this course is something you can show.

---

Next to a certificate, or in place of one: [your portfolio](PORTFOLIO.md). Back to the [README](../README.md) · [Start here](START-HERE.md) · [the course list](../courses/README.md)
