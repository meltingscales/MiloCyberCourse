"""Practice data for trackF-powershell, made the same way every time from a seed.

seed 0 = the files shipped in the lesson folders (written into both repos by the solutions repo's tools/gen_trackF.py);
other seeds = fresh variants the grader makes, so a script has to really work rather than print memorised answers.
Stdlib only. Everything is ASCII, so Windows PowerShell 5.1 and PowerShell 7 read and print it the same way.
"""
from __future__ import annotations

import csv
import io
import random
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

# ---------- F2: files of different sizes ----------
F2_NAMES = ["notes.txt", "photo.jpg", "budget.xlsx", "song.mp3", "report.pdf", "setup.exe", "logo.png", "todo.txt",
            "movie.mp4", "letter.docx", "backup.zip", "readme.md"]


def f2_files(folder: Path, seed: int = 0) -> None:
    """A folder of files whose sizes are all different (so "the 3 biggest" has one right answer)."""
    rng = random.Random(seed)
    names = F2_NAMES[:8] if seed == 0 else rng.sample(F2_NAMES, rng.randint(5, 10))
    sizes = rng.sample(range(200, 60000), len(names))
    folder.mkdir(parents=True, exist_ok=True)
    for name, size in zip(names, sizes):
        (folder / name).write_bytes(b"x" * size)


# ---------- F3: a messy downloads folder ----------
F3_FILES = ["holiday.JPG", "scan.png", "cv.docx", "invoice.pdf.exe", "notes.txt", "budget.csv", "report.pdf",
            "installer.msi", "game.exe", "song.mp3", "README", "photo.jpeg"]
F3_EXTRA = ["cat.gif", "taxes.xlsx", "driver.exe", "minutes.docx", "screenshot.PNG", "podcast.mp3", "archive.zip",
            "tickets.csv", "update.msi", "Resume.PDF", "wallpaper.jpg", "LICENSE"]


def f3_downloads(folder: Path, seed: int = 0) -> None:
    rng = random.Random(seed)
    names = F3_FILES if seed == 0 else rng.sample(F3_FILES + F3_EXTRA, rng.randint(8, 16))
    folder.mkdir(parents=True, exist_ok=True)
    for name in names:
        (folder / name).write_text(f"practice file: {name}\n", encoding="ascii")


# ---------- F4: a computer inventory ----------
OWNERS = ["ana", "ben", "cy", "dee", "eli", "fay", "gus", "hal", "ivy", "jo", "kim", "lee", "max", "ned", "ola", "pat"]
OSES = ["Windows 11", "Windows 10", "Windows 11", "Windows Server 2022", "Ubuntu 24.04"]


def f4_assets_rows(seed: int = 0) -> list[dict]:
    rng = random.Random(seed + 400)
    n = 15 if seed == 0 else rng.randint(8, 16)
    days = rng.sample(range(1, 46), n)           # all different, so sorting by it has one right answer
    rows = []
    for i, owner in enumerate(rng.sample(OWNERS, n)):
        rows.append({"computer": f"PC-{rng.randint(100, 999)}{chr(65 + i)}", "owner": owner, "os": rng.choice(OSES),
                     "days_since_patch": str(days[i]), "disk_free_gb": str(rng.choice([5, 19, 20, 35, 80, 150, 240, 300]))})
    return rows


# ---------- F5: helpdesk tickets ----------
TEAMS = ["Network", "Accounts", "Printers", "Laptops", "Email", "Security"]


def f5_tickets_rows(seed: int = 0) -> list[dict]:
    rng = random.Random(seed + 500)
    teams = TEAMS[:4] if seed == 0 else rng.sample(TEAMS, rng.randint(2, 6))
    rows = []
    for i in range(30 if seed == 0 else rng.randint(10, 40)):
        rows.append({"id": str(1000 + i), "team": rng.choice(teams), "priority": rng.choice(["low", "medium", "medium", "high"]),
                     "hours": str(rng.randint(1, 9))})
    return rows


def csv_text(rows: list[dict]) -> str:
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


# ---------- F6: a security log ----------
ACCOUNTS = ["jsmith", "admin", "mlopez", "backup", "guest", "tchen", "svc_web", "kpatel", "root", "akim"]


def f6_log(seed: int = 0) -> str:
    """Failed (4625) and successful (4624) logons. Failure counts per account are all different."""
    rng = random.Random(seed + 600)
    accounts = ACCOUNTS[:6] if seed == 0 else rng.sample(ACCOUNTS, rng.randint(3, 8))
    fails = dict(zip(accounts, rng.sample(range(1, 16), len(accounts))))
    events = []
    for account, n in fails.items():
        events += [(account, "4625")] * n + [(account, "4624")] * rng.randint(0, 4)
    rng.shuffle(events)
    lines = []
    for i, (account, event) in enumerate(events):
        stamp = f"2026-12-01 {8 + i // 60:02d}:{i % 60:02d}:{rng.randint(10, 59)}"
        lines.append(f"{stamp} EventID={event} Account={account} Source=10.0.{rng.randint(0, 3)}.{rng.randint(2, 250)}")
    return "\n".join(lines) + "\n"


# ---------- F9: the assessment (a = version A, b = version B) ----------
CAMERA = ["beach.jpg", "bridge.png", "castle.jpg", "dog.gif", "harbor.jpg", "lake.png", "market.jpg", "sunset.jpg", "tower.png", "train.jpg", "winter.gif", "zoo.jpg"]
SHARED = ["agenda.docx", "backup.zip", "client.LOG", "draft.tmp", "install.log", "invoice.pdf", "logo.png", "old-site.zip", "plan.xlsx", "print.tmp", "server.log", "README"]


def f9_folder(folder: Path, names: list[str], seed: int) -> None:
    """Files with different sizes, and none of exactly 20000 bytes (the border in version A)."""
    rng = random.Random(seed + 900)
    chosen = names[:9] if seed == 0 else rng.sample(names, rng.randint(6, 11))
    folder.mkdir(parents=True, exist_ok=True)
    for name, size in zip(chosen, rng.sample([n for n in range(300, 40000) if n != 20000], len(chosen))):
        (folder / name).write_bytes(b"x" * size)


def f9_loans_rows(seed: int = 0) -> list[dict]:
    """Borrowed devices. days_out are all different. One is exactly 30 (not overdue), and one is 100 or more, so text sorting goes wrong."""
    rng = random.Random(seed + 920)
    n = 14 if seed == 0 else rng.randint(8, 16)
    days = [rng.randint(100, 140), 30, 31, *rng.sample([d for d in range(5, 99) if d not in (30, 31)], n - 3)]
    rng.shuffle(days)
    return [{"device": f"{rng.choice(['Laptop', 'Tablet', 'Camera', 'Projector'])}-{100 + i}", "borrower": who, "department": rng.choice(["Sales", "Finance", "Design", "Support"]),
             "days_out": str(days[i]), "value": str(rng.randint(8, 150) * 10)} for i, who in enumerate(rng.sample(OWNERS, n))]


def f9_accounts_rows(seed: int = 0) -> list[dict]:
    """Accounts with the days since their last login, all different. One is exactly 90 (unused)."""
    rng = random.Random(seed + 930)
    n = 14 if seed == 0 else rng.randint(8, 16)
    days = [rng.randint(200, 400), 90, 89, *rng.sample([d for d in range(5, 190) if d not in (89, 90)], n - 3)]
    rng.shuffle(days)
    return [{"account": who, "department": rng.choice(["Sales", "Finance", "Design", "Support"]), "days_since_login": str(days[i]), "is_admin": rng.choice(["yes", "no", "no"]),
             "mailbox_mb": str(rng.randint(5, 900))} for i, who in enumerate(rng.sample(OWNERS, n))]


def f9_log(version: str, seed: int = 0) -> str:
    """A: a VPN log, B: a log of doors. The counts of what was refused are all different. One reaches the limit of 8 (seed 0: exactly)."""
    rng = random.Random(seed + (940 if version == "a" else 950))
    who = [f"203.0.113.{n}" for n in rng.sample(range(2, 250), 6)] if version == "a" else [str(n) for n in rng.sample(range(1000, 1999), 6)]
    counts = [8 if seed == 0 else rng.randint(9, 14), *rng.sample(range(1, 8), 4 if seed == 0 else rng.randint(1, 4))]
    events = [(w, True) for w, n in zip(who, counts) for _ in range(n)] + [(rng.choice(who), False) for _ in range(rng.randint(12, 25))]
    rng.shuffle(events)
    lines = []
    for i, (w, refused) in enumerate(events):
        stamp = f"2026-12-03 {8 + i // 60:02d}:{i % 60:02d}:{rng.randint(10, 59)}"
        lines.append(f"{stamp} Result={'denied' if refused else 'allowed'} User={rng.choice(ACCOUNTS)} From={w}" if version == "a" else
                     f"{stamp} Door={rng.choice(['Workshop', 'Storage', 'Server-room'])} Badge={w} Status={'refused' if refused else 'opened'}")
    return "\n".join(lines) + "\n"


F9_FILES = {"a1_sort_camera": ("camera", lambda path, seed: f9_folder(path, CAMERA, seed)), "b1_clean_shared": ("shared", lambda path, seed: f9_folder(path, SHARED, seed)),
            "a2_overdue": ("loans.csv", lambda path, seed: path.write_text(csv_text(f9_loans_rows(seed)), encoding="ascii", newline="\n")),
            "b2_unused": ("accounts.csv", lambda path, seed: path.write_text(csv_text(f9_accounts_rows(seed)), encoding="ascii", newline="\n")),
            "a3_vpn": ("vpn.log", lambda path, seed: path.write_text(f9_log("a", seed), encoding="ascii", newline="\n")),
            "b3_doors": ("doors.log", lambda path, seed: path.write_text(f9_log("b", seed), encoding="ascii", newline="\n"))}


# ---------- F7, F8: Word documents (.docx = a zip of XML files) ----------
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
_CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>"""
_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""
_DOC_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>"""
_STYLES = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="{W}">
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:pPr><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:sz w:val="32"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:pPr><w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:b/><w:sz w:val="26"/></w:rPr></w:style>
</w:styles>"""


def docx_bytes(paragraphs: list[tuple[str, str]]) -> bytes:
    """paragraphs = [(style, text)], style "" (normal), "Heading1" or "Heading2"; text "" = an empty paragraph.
    Normal paragraphs are split into a few "runs" (pieces with their own formatting), like Word does."""
    body = []
    for style, text in paragraphs:
        ppr = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ""
        words = text.split(" ") if text else []
        cut = max(1, len(words) // 2)
        pieces = [" ".join(words[:cut]), " ".join(words[cut:])] if len(words) > 3 and not style else [text] if text else []
        runs = []
        for i, piece in enumerate(pieces):
            piece = piece + (" " if i < len(pieces) - 1 else "")
            bold = "<w:rPr><w:b/></w:rPr>" if i == 1 else ""
            runs.append(f'<w:r>{bold}<w:t xml:space="preserve">{escape(piece)}</w:t></w:r>')
        body.append(f"<w:p>{ppr}{''.join(runs)}</w:p>")
    document = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:document xmlns:w="{W}"><w:body>'
                + "".join(body) + "<w:sectPr/></w:body></w:document>")
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in [("[Content_Types].xml", _CONTENT_TYPES), ("_rels/.rels", _RELS),
                           ("word/_rels/document.xml.rels", _DOC_RELS), ("word/styles.xml", _STYLES),
                           ("word/document.xml", document)]:
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, data)
    return out.getvalue()


SENTENCES = [
    "Please find the quarterly report attached to this letter.",
    "The new password policy starts on the first of the month.",
    "Every laptop must have disk encryption turned on.",
    "Report any strange email to the security team straight away.",
    "We moved the shared drive to a new server last weekend.",
    "Backups now run every night at two in the morning.",
    "Visitors must sign in at the front desk and wear a badge.",
    "The printer on the second floor is fixed.",
    "Thank you for finishing the security training on time.",
    "Old accounts will be removed after ninety days without a login.",
    "Remember to lock your screen when you leave your desk.",
    "The help desk is open from eight until six.",
]


def f7_letter(seed: int = 0) -> list[tuple[str, str]]:
    rng = random.Random(seed + 700)
    if seed == 0:
        return [("", "Dear Milo,"), ("", ""), ("", SENTENCES[0]), ("", SENTENCES[2] + " " + SENTENCES[10]),
                ("", ""), ("", "Kind regards,"), ("", "The IT team")]
    body = [("", rng.choice(SENTENCES)) for _ in range(rng.randint(2, 6))]
    return [("", f"Dear {rng.choice(OWNERS).title()},"), ("", "")] + body + [("", ""), ("", "Thanks,"), ("", "IT")]


F8_DOCS = ["meeting-notes", "password-policy", "weekly-report"]


def f8_document(seed: int, n: int = 0, name: str = "Security update") -> list[tuple[str, str]]:
    """A document with headings: a Heading1 title, then sections with Heading2 and normal paragraphs."""
    rng = random.Random(seed * 10 + n + 800)
    paras = [("Heading1", name.replace("-", " ").capitalize())]
    for section in rng.sample(["Summary", "Actions", "Details", "Next steps", "Background"], rng.randint(1, 3)):
        paras.append(("Heading2", section))
        paras += [("", rng.choice(SENTENCES)) for _ in range(rng.randint(1, 3))]
        if rng.random() < 0.5:
            paras.append(("", ""))
    return paras


def f8_inbox(folder: Path, seed: int = 0) -> None:
    rng = random.Random(seed + 880)
    names = F8_DOCS if seed == 0 else rng.sample(F8_DOCS + ["minutes", "incident-1234", "handbook"], rng.randint(2, 4))
    folder.mkdir(parents=True, exist_ok=True)
    for n, name in enumerate(names):
        (folder / f"{name}.docx").write_bytes(docx_bytes(f8_document(seed, n, name)))
