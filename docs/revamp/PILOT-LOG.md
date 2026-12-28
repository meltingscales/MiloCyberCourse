# Pilot log

**Audience:** Henry (who fills it in while watching Milo) and AI agents (who fix what's in it).
Part of the [revamp roadmap](../REVAMP-ROADMAP-2026.md#continuous-pilot-with-milo-priority-9).

**How to use it:**
* Watch Milo do the lessons **without filling in missing steps silently**. When you have to explain something, that's a blocker: log it.
* One row per blocker, even small ones (a confusing word counts). Add it at the time; it's easy to forget later.
* After each lesson, Milo runs `py feedback.py 0a`; at the end of the session, `py feedback.py --export` prints it all. Copy the blockers in here, not the raw text: this repo is public.
* **Retested**: the date Milo tried the fixed lesson (or a similar task) without help, and whether it worked.
* **Agents:** before starting a phase, fix every row with an empty **Fixed in** column first, then fill in the commit.

**Kinds:**
* **concept**: the lesson didn't teach something it needed (or taught it too fast)
* **setup**: a tool, install, folder or permission problem, not the lesson itself
* **wording**: the idea was taught, but a sentence, word or instruction was unclear
* **too big**: too many new things at once, or it took much longer than its stated time
* **missing visual**: a picture or worked example would have made it clear
* **needs practice**: the lesson was fine, but one exercise wasn't enough
* **grader**: a right answer was rejected, a hint was unhelpful, or the results table confused Milo

## Sessions

Rough timing per session: it shows whether the `minutes` in `curriculum.toml` are realistic.

| Date | Lessons done | Time taken | Mood / energy at the end | Notes |
|------|--------------|------------|--------------------------|-------|
|      |              |            |                          |       |

## Blockers

| # | Date | Lesson | What blocked (what Milo said or did) | Kind | Fix | Fixed in | Retested |
|---|------|--------|--------------------------------------|------|-----|----------|----------|
| 1 |      |        |                                      |      |     |          |          |

<!-- Example row:
| 1 | 2026-12-20 | 1c | Typed `.\letters\mom.txt` for q2; the answer key only had `letters\mom.txt` | grader | add `./letters/mom.txt` as an alternative in tools/gen_course01.py | abc1234 | 2026-12-28, yes |
-->

## Answers the grader should have accepted

When Milo gives a reasonable answer that `check_answers` rejects, list it here exactly as typed. Agents add it as an alternative
(`a | b`) in the solutions repo's `tools/gen_course01.py` and rerun it.

| Lesson | Question | Milo's answer | Added? |
|--------|----------|---------------|--------|
|        |          |               |        |

## Milo's own words

Anything Milo says about the course in general: what was fun, what felt pointless, what they want more of.
These shape Phase 2 more than any single blocker.

*
