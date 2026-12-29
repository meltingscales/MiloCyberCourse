"""9n: the monthly security report of Harbor Bikes. Portfolio project.

It reads five files and writes two:

  logins.csv      time, account, address, result ("ok" or "fail"). Sorted by time
  checked.csv     day, address, result ("harmless" or "attack"), reason: alarms that a person has already looked at
  computers.csv   computer, owner, last_update
  mails.csv       day, reported_by, result ("phishing", "advertising", "harmless"), clicked ("yes" or "no")
  words.txt       your own words

  report.md       the report, for the director
  alarms.csv      the table of the alarms, for Omar

Expected output of `py report.py`:
    697 logins, 11 alarms at a limit of 10
      2026-11-02  192.0.2.201      30 failed  false alarm  the monthly test of this alarm
      2026-11-08  203.0.113.50     60 failed  medium       nobody here knows this address
      2026-11-10  192.0.2.200      47 failed  false alarm  the backup still had its old password
      2026-11-11  192.0.2.200      47 failed  false alarm  the backup still had its old password
      2026-11-12  192.0.2.200      47 failed  false alarm  the backup still had its old password
      2026-11-17  198.51.100.23    66 failed  high         Pia was asleep at that time
      2026-11-20  203.0.113.140    14 failed  medium       not checked yet
      2026-11-21  203.0.113.140    14 failed  medium       not checked yet
      2026-11-22  203.0.113.140    14 failed  medium       not checked yet
      2026-11-25  192.0.2.18       11 failed  false alarm  Lea came back from her holiday
      2026-11-28  198.51.100.90    24 failed  medium       not checked yet
    limit  5: 13 alarms, 7 of them false
    limit 10: 11 alarms, 5 of them false
    limit 20:  7 alarms, 4 of them false
    limit 50:  2 alarms, 0 of them false
    old computers: TILL-1 (182 days), LAPTOP-02 (104 days), TILL-2 (32 days), PC-09 (31 days)
    mails: {'reported': 14, 'phishing': 7, 'clicked': 2}
    wrote alarms.csv and report.md
"""
import csv
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
LIMIT = 10                          # this many failed logins from one address on one day raise an alarm
LIMITS = [5, 10, 20, 50]            # for the comparison in the report
TODAY = datetime(2026, 12, 1)
OLD = 30                            # a computer without an update for more than this many days is on the list
Table = list[dict[str, str]]         # what read_table gives you: one dictionary per row, and every value is text


# ---------------- ready to use ----------------
def read_table(path: Path) -> Table:
    """A CSV as a list of dictionaries (9a)."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def read_words(path: Path) -> dict[str, str]:
    """words.txt as a dictionary: {"summary": "...", "to_do": "...", "unknown": "..."}"""
    words = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if ":" in line and not line.startswith("#"):
            name, _, text = line.partition(":")
            words[name.strip()] = text.strip()
    return words


def md_table(header: list[str], rows: list[list] | list[tuple]) -> str:
    """A Markdown table as text: md_table(["Name", "Age"], [["Ada", 36], ["Ben", 41]])"""
    lines = [header, ["---"] * len(header)] + rows
    return "\n".join("| " + " | ".join(str(cell) for cell in line) + " |" for line in lines)


# ---------------- first sitting: the rule ----------------
def login_alarms(logins: Table, limit: int) -> list[dict]:
    """One alarm for each address and day with at least `limit` failed logins. Sorted by day, then by address.

    {"day": "2026-11-17", "address": "198.51.100.23", "failed": 66, "accounts": ["pia"], "got_in": ["pia"]}

    day       the first 10 characters of the time
    failed    all failed logins from this address on this day
    accounts  the accounts that failed, each one once, sorted
    got_in    the accounts with an "ok" from this address on this day, AFTER at least `limit` failures. Each one once, sorted
    """
    raise NotImplementedError("FILLMEIN")


def judge(alarm: dict, checked: Table) -> tuple[str, str]:
    """A pair (level, reason) for one alarm.

    Look for the row of `checked` with the same day and address.
      ("false alarm", its reason)   if a person has found it harmless
      ("high", reason)              if somebody got in
      ("medium", reason)            otherwise
    The reason is "not checked yet" if there's no such row.
    """
    raise NotImplementedError("FILLMEIN")


# ---------------- second sitting: the numbers ----------------
def compare_limits(logins: Table, checked: Table, limits: list[int]) -> list[tuple[int, int, int]]:
    """What does each limit cost? [(limit, number of alarms, how many of them are false alarms), ...]"""
    raise NotImplementedError("FILLMEIN")


def old_computers(computers: Table, today: datetime, days: int) -> list[tuple[int, str, str]]:
    """[(days since the last update, computer, owner), ...] for all with MORE than `days` days. The longest time first, ties from A to Z."""
    raise NotImplementedError("FILLMEIN")


def mail_numbers(mails: Table) -> dict[str, int]:
    """{"reported": all rows, "phishing": how many were phishing, "clicked": how many of the PHISHING mails were clicked}"""
    raise NotImplementedError("FILLMEIN")


# ---------------- third sitting: the two files ----------------
def safe_cell(text: str) -> str:
    """Excel takes a text that starts with = + - or @ for a formula. Put a ' in front of such a text. All others stay as they are."""
    raise NotImplementedError("FILLMEIN")


def write_alarms(alarms: list[dict], checked: Table, path: Path) -> None:
    """Write the alarms into a CSV with the columns day, address, failed, accounts, got_in, level, reason.

    accounts and got_in: the names with a space between them, as one text. All texts go through safe_cell.
    """
    raise NotImplementedError("FILLMEIN")


def build_report(logins: Table, checked: Table, computers: Table, mails: Table, words: dict[str, str]) -> str:
    """The text of report.md. Exactly these headings, in this order; what stands under them is written the way you like it:

    # Security report: November 2026
    ## Summary                words["summary"], and the number of alarms and of false alarms at LIMIT
    ## Alarms                 every alarm that isn't a false alarm, with day, address, failed, got_in, level. "high" comes first
    ## False alarms           the others, with day, address and reason
    ## Choosing the limit     one row for each of LIMITS: limit, alarms, false alarms
    ## Updates                the old computers, with owner and days
    ## Reported mails         the three numbers
    ## What to do             words["to_do"]
    ## What we don't know     words["unknown"]
    """
    raise NotImplementedError("FILLMEIN")


def main() -> None:
    logins, checked = read_table(HERE / "logins.csv"), read_table(HERE / "checked.csv")
    computers, mails = read_table(HERE / "computers.csv"), read_table(HERE / "mails.csv")
    alarms = login_alarms(logins, LIMIT)
    print(f"{len(logins)} logins, {len(alarms)} alarms at a limit of {LIMIT}")
    for alarm in alarms:
        level, reason = judge(alarm, checked)
        print(f"  {alarm['day']}  {alarm['address']:15} {alarm['failed']:3} failed  {level:11}  {reason}")
    for limit, count, false in compare_limits(logins, checked, LIMITS):
        print(f"limit {limit:2}: {count:2} alarms, {false} of them false")
    print("old computers:", ", ".join(f"{name} ({age} days)" for age, name, owner in old_computers(computers, TODAY, OLD)))
    print("mails:", mail_numbers(mails))
    write_alarms(alarms, checked, HERE / "alarms.csv")
    (HERE / "report.md").write_text(build_report(logins, checked, computers, mails, read_words(HERE / "words.txt")), encoding="utf-8")
    print("wrote alarms.csv and report.md")


if __name__ == "__main__":
    main()
