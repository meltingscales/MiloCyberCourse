"""course6's practice folders: small Git repositories that you can break without breaking anything.

    py git_lab.py start 6c      make the practice folder for lesson 6c
    py git_lab.py check 6c      look at what you did, and say what's still missing
    py git_lab.py again 6c      start over (your old folder is kept, with -old behind its name)

(On macOS / Linux, type python3 instead of py.) The practice folders are in "git-practice", next to your course folder. Inside a practice
repository, there's a shorter way to check:  py ..\\check.py
Everything works offline, and nothing outside "git-practice" is changed. When a lesson is done, you get a code for its answers.txt.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRACTICE = Path(os.environ.get("MILO_GIT_PRACTICE") or ROOT.parent / "git-practice")
PY = "py" if os.name == "nt" else "python3"
WORDS = ["anchor", "bridge", "copper", "dragon", "ember", "falcon", "garden", "harbor", "island", "jungle", "kettle", "ladder", "marble", "needle", "orchid", "pepper"]
MARKERS = re.compile(r"^(<{7}|={7}|>{7})", re.M)
Files = dict[str, str | None]       # name: text, or None to delete the file
Step = tuple[bool, str, str]        # one line of a check: done?, what, hint
Three = tuple[str, str, str]


class LabError(Exception):
    """Something the learner can fix. The message says how."""


def code(lab: str) -> str:
    """What you write in answers.txt when the lab is done."""
    digest = hashlib.sha256(f"course6 {lab}".encode()).digest()
    return f"{WORDS[digest[0] % len(WORDS)]}-{1000 + int.from_bytes(digest[1:3], 'big') % 9000}"


# ---------------------------------------------------------------- Git, without your own settings, so it's the same on every PC
def git(where: Path, *args: str, who: str = "", when: str = "", ok: bool = False, own: bool = False) -> str:
    """Run git and return what it prints. ok=True: a failure isn't a problem, and gives an empty text. own=True: with the learner's settings."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") or own and k.startswith("GIT_CONFIG_")}
    env |= {"LC_ALL": "C", "GIT_TERMINAL_PROMPT": "0"} | ({} if own else {"GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null"})
    if who:
        name, _, mail = who.partition(" ")
        for role in ("AUTHOR", "COMMITTER"):
            env |= {f"GIT_{role}_NAME": name, f"GIT_{role}_EMAIL": mail or f"{name.lower()}@harborbikes.example", f"GIT_{role}_DATE": when}
    try:
        run = subprocess.run(["git", *args], cwd=where, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    except FileNotFoundError:
        raise LabError("Git isn't installed, or the terminal can't find it. Close the terminal, open a new one, and run the setup check:"
                       f"  {PY} scripts/check_setup.py  (from the main course folder)") from None
    if run.returncode and not ok:
        raise LabError(f"git {args[0]} didn't work in {where}:\n{run.stderr.strip()}")
    return run.stdout.replace("\r\n", "\n").strip("\n") if not run.returncode else ""


def write(repo: Path, files: Files) -> None:
    for name, text in files.items():
        if text is None:
            (repo / name).unlink()
        else:
            (repo / name).parent.mkdir(parents=True, exist_ok=True)
            (repo / name).write_bytes(text.encode("utf-8"))


def new_repo(folder: Path, name: str, *commits: tuple[str, str, str, Files]) -> Path:
    repo = folder / name
    repo.mkdir(parents=True)
    git(repo, "init", "-q", "-b", "main", "--object-format=sha1")
    git(repo, "config", "core.autocrlf", "false")
    for one in commits:
        commit(repo, *one)
    return repo


def commit(repo: Path, when: str, who: str, message: str, files: Files) -> str:
    write(repo, files)
    git(repo, "add", "-A", "--", *files)
    git(repo, "commit", "-q", "-m", message, who=who, when=when + " +0200")
    return git(repo, "rev-parse", "HEAD")


def show(repo: Path, name: str, at: str = "main") -> str | None:
    """A file as it is in a commit, or None when it isn't there."""
    return git(repo, "show", f"{at}:{name}") if git(repo, "ls-tree", "-r", "--name-only", at, "--", name, ok=True) else None


def on_disk(repo: Path, name: str) -> str:
    path = repo / name
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n").strip("\n") if path.is_file() else ""


def lines(text: str) -> list[str]:
    return text.splitlines() if text else []


def subjects(repo: Path, span: str = "main") -> list[str]:
    return lines(git(repo, "log", "--format=%s", span, ok=True))


def files_in(repo: Path, rev: str) -> list[str]:
    return lines(git(repo, "show", "--format=", "--name-only", rev, ok=True))


def is_repo(repo: Path) -> bool:
    return (repo / ".git").exists() and bool(git(repo, "rev-parse", "--verify", "HEAD", ok=True))


def clean(repo: Path) -> Step:
    left = lines(git(repo, "status", "--porcelain", ok=True, own=True))  # their setting for line endings decides what counts as changed
    return (not left, "nothing is left uncommitted", "`git status` still shows something: " + ", ".join(x[3:] for x in left[:3]))


def on_main(repo: Path) -> Step:
    return (git(repo, "branch", "--show-current", ok=True) == "main", "you're on the branch main", "go back with:  git switch main")


# ---------------------------------------------------------------- the labs: start(folder) builds one, check(folder) gives [(done?, what, hint)]
def start_6a(folder: Path) -> str:
    hours, prices = "Monday-Friday 9-18\nSaturday 10-17\n", "helmet 39\nbell 9\nlock 25\n"
    new_repo(folder, "handbook",
             ("2026-03-02 09:05", "Ruth", "Start the shop handbook", {"hours.txt": hours}),
             ("2026-03-02 09:40", "Mia", "Add the price list", {"prices.txt": prices}),
             ("2026-03-16 11:22", "Tom", "Explain how we check a used bike", {"used-bikes.txt": "1. brakes\n2. chain\n3. frame number\n"}),
             ("2026-04-07 08:31", "Mia", "Raise the price of the lock, the supplier did too", {"prices.txt": prices.replace("lock 25", "lock 29")}),
             ("2026-05-11 17:48", "Lena", "Close earlier on Saturday", {"hours.txt": hours.replace("10-17", "10-16")}),
             ("2026-06-01 10:02", "Tom", "Check for stolen bikes first", {"used-bikes.txt": "1. frame number: is it reported as stolen?\n2. brakes\n3. chain\n"}),
             ("2026-08-24 09:15", "Mia", "Sell lights in the autumn", {"prices.txt": prices.replace("lock 25", "lock 29") + "light set 19\n"}))
    return "handbook"


def start_6b(folder: Path) -> str:
    repo = new_repo(folder, "shop", ("2026-09-07 09:00", "Mia", "Start with the price list", {"prices.txt": "helmet 39\nbell 9\nlock 29\n"}))
    write(repo, {"private.txt": "Present for Tom's birthday: a new saddle. Don't tell him!\n"})
    return "shop"


def check_6b(folder: Path) -> list[Step]:
    repo = folder / "shop"
    new = lines(git(repo, "log", "--format=%H", "main", ok=True))[:-1]
    price = [c for c in new if "helmet 42" in (show(repo, "prices.txt", c) or "") and "helmet 42" not in (show(repo, "prices.txt", c + "~1") or "")]
    returns = [c for c in new if "returns.txt" in files_in(repo, c)]
    return [
        (bool(price), "a commit changes the helmet to 42", "change the line to  helmet 42  in prices.txt, save, and commit it"),
        (bool(returns) and bool(show(repo, "returns.txt")), "a commit adds returns.txt", "make the file returns.txt in the folder shop, with one sentence in it, and commit it"),
        (len(new) >= 2 and not set(price) & set(returns), "they are two separate commits", "one commit for one change: the price in one, the new file in the other"),
        (bool(new) and all(len(s.split()) >= 3 for s in subjects(repo)), "every message says what changed", "use at least three words, like: Raise the price of the helmet"),
        (not any("private.txt" in files_in(repo, c) for c in new), "private.txt isn't in any commit", "untick private.txt before you commit. It's in a commit now, so start over:  again 6b"),
        ("birthday" in on_disk(repo, "private.txt"), "private.txt is still in the folder", "only leave it out of the commit, don't delete it"),
    ]


def start_6c(folder: Path) -> str:
    (folder / "journal").mkdir(parents=True)
    return "journal"


def check_6c(folder: Path) -> list[Step]:
    repo = folder / "journal"
    if not is_repo(repo):
        made = (repo / ".git").exists()
        return [(made, "journal is a repository", "in the folder journal, run:  git init -b main"), (False, "there's a first commit", "make monday.txt, then git add and git commit")]
    all_commits = lines(git(repo, "log", "--reverse", "--format=%H", "HEAD"))
    each = [files_in(repo, c) for c in all_commits]
    return [
        (git(repo, "branch", "--show-current") == "main", "the branch is called main", "rename it with:  git branch -m main"),
        (["monday.txt"] in each, "a commit adds only monday.txt", "git add monday.txt, then git commit -m \"...\""),
        (["tuesday.txt"] in each, "another commit adds only tuesday.txt", "git add tuesday.txt, then git commit -m \"...\""),
        (sum("monday.txt" in e for e in each) >= 2, "a later commit changes monday.txt", "add a line to monday.txt, save, then git add and git commit once more"),
        clean(repo),
    ]


SETTINGS = "shop_name = Harbor Bikes\ndiscount = 0\nopen_online = yes\n\n# payments\npay_to = NL-0417\ncurrency = EUR\n\n# contact\nmail = info@harborbikes.example\nphone = 555-0100\n"


def start_6d(folder: Path) -> str:
    repo = new_repo(folder, "settings",
                    ("2026-09-08 09:10", "Omar", "Put the webshop settings in one file", {"settings.txt": SETTINGS.replace("555-0100", "555-0199").replace("open_online = yes", "open_online = no")}),
                    ("2026-09-08 13:25", "Omar", "Open the webshop", {"settings.txt": SETTINGS.replace("555-0100", "555-0199")}),
                    ("2026-09-09 10:45", "Lena", "Correct our phone number", {"settings.txt": SETTINGS}))
    write(repo, {"settings.txt": SETTINGS.replace("discount = 0", "discount = 15")})
    git(repo, "add", "settings.txt")
    write(repo, {"settings.txt": SETTINGS.replace("discount = 0", "discount = 15").replace("NL-0417", "NL-0471")})
    return "settings"


def check_6d(folder: Path) -> list[Step]:
    repo = folder / "settings"
    now = show(repo, "settings.txt") or ""
    ahead = len(subjects(repo)) - 3
    return [
        (ahead == 1, "there's one new commit", "commit what's already staged:  git commit -m \"...\"" if ahead < 1 else "one commit is enough. Start over:  again 6d"),
        ("discount = 15" in now, "the discount is in it", "git diff --staged shows what will be in the commit"),
        ("NL-0417" in now, "the bank account in the commit is still right", "you staged the mistake too. Start over (again 6d), and commit without git add"),
        ("NL-0471" in on_disk(repo, "settings.txt") or on_disk(repo, "settings.txt") == now, "the rest of the file is as it was", "the file has other changes. Compare with:  git diff"),
    ]


def start_6e(folder: Path) -> str:
    rota = "Monday: Mia\nTuesday: Tom\nWednesday: Lena\nThursday: Sam\nFriday: Mia\n"
    repo = new_repo(folder, "planning",
                    ("2026-09-14 08:50", "Lena", "Plan the week", {"rota.txt": rota, "rules.txt": "Two people on Saturday.\nLock the back door at 18:00.\nThe alarm code is with Ruth.\n"}),
                    ("2026-09-14 16:20", "Tom", "Remove rules that nobody needs", {"rules.txt": "Two people on Saturday.\n"}),
                    ("2026-09-15 09:05", "Lena", "Add the holidays", {"holidays.txt": "Tom: 5-9 October\nMia: 19-23 October\n"}))
    write(repo, {"rota.txt": "Monday: Mia\nTuesday: \nasdfghjkl\n", "offer-to-supplier.txt": "We can pay at most 21,000 for the 40 bikes.\n"})
    git(repo, "add", "offer-to-supplier.txt")
    return "planning"


def check_6e(folder: Path) -> list[Step]:
    repo = folder / "planning"
    log = subjects(repo)
    tracked = lines(git(repo, "ls-files"))
    return [
        ("Friday: Mia" in on_disk(repo, "rota.txt") and "asdf" not in on_disk(repo, "rota.txt"), "rota.txt is back to normal", "git restore rota.txt"),
        ("offer-to-supplier.txt" not in tracked and "offer-to-supplier.txt" not in " ".join(files_in(repo, "HEAD")), "the offer isn't staged or committed", "git restore --staged offer-to-supplier.txt"),
        ("21,000" in on_disk(repo, "offer-to-supplier.txt"), "the offer is still on the disk", "you deleted it. Start over:  again 6e"),
        ("alarm code" in (show(repo, "rules.txt") or ""), "the three rules are back", "find Tom's commit with git log --oneline, then:  git revert --no-edit <its id>"),
        ("Remove rules that nobody needs" in log and len(log) >= 4, "the history still shows what happened", "undo with a new commit (git revert). Start over:  again 6e"),
        (show(repo, "holidays.txt") is not None, "the holidays are still there", "revert Tom's commit, not the last one. Start over:  again 6e"),
    ]


def start_6f(folder: Path) -> str:
    page = "Harbor Bikes\n============\nWelcome!\n\nBikes, repairs and good coffee.\n\nHarbor Street 12\n"
    repo = new_repo(folder, "website", ("2026-09-21 09:00", "Omar", "Start the website", {"home.txt": page, "banner.txt": "New: city bikes\n"}))
    git(repo, "switch", "-q", "-c", "new-footer")
    commit(repo, "2026-09-21 14:10", "Lena", "Put the opening hours at the bottom", {"home.txt": page + "Open Monday to Saturday\n"})
    git(repo, "switch", "-q", "main")
    commit(repo, "2026-09-22 08:45", "Omar", "Add a page about repairs", {"repairs.txt": "A repair takes two days.\n"})
    return "website"


def check_6f(folder: Path) -> list[Step]:
    repo = folder / "website"
    branches = lines(git(repo, "branch", "--format=%(refname:short)"))
    sale = lines(git(repo, "log", "--format=%H", "main", "--", "banner.txt"))
    sale_text = (show(repo, "banner.txt") or "").lower()
    return [
        ("sale" in sale_text, "the sale is on main", "on the branch summer-sale, change banner.txt and commit. Then:  git switch main  and  git merge summer-sale"),
        (len(sale) >= 2, "banner.txt was changed by a commit", "git add banner.txt, then git commit"),
        ("Open Monday to Saturday" in (show(repo, "home.txt") or ""), "Lena's footer is on main", "git merge --no-edit new-footer"),
        (show(repo, "repairs.txt") is not None, "Omar's page is still there", "start over:  again 6f"),
        (bool(git(repo, "log", "--merges", "--format=%H", "main")), "there's a merge commit", "merge new-footer while you're on main"),
        ("summer-sale" not in branches, "the branch summer-sale is cleaned up", "git branch -d summer-sale"),
        on_main(repo), clean(repo),
    ]


def conflict_repo(folder: Path, name: str, file: str, base: str, branch: str, theirs: str, ours: str, dates: Three, people: Three, notes: Three) -> Path:
    repo = new_repo(folder, name, (dates[0], people[0], notes[0], {file: base}))
    git(repo, "switch", "-q", "-c", branch)
    commit(repo, dates[1], people[1], notes[1], {file: theirs})
    git(repo, "switch", "-q", "main")
    commit(repo, dates[2], people[2], notes[2], {file: ours})
    return repo


def start_6g(folder: Path) -> str:
    base = "Harbor Bikes\n\nMonday-Friday 9-18\nSaturday 10-16\nPhone 555-0100\n\nHarbor Street 12\n"
    conflict_repo(folder, "door-sign", "sign.txt", base, "winter", base.replace("10-16", "11-15"), base.replace("555-0100", "555-0142"),
                  ("2026-10-05 09:00", "2026-10-06 10:30", "2026-10-06 15:15"), ("Mia", "Lena", "Omar"),
                  ("Write the sign for the door", "Shorter Saturdays in winter", "We have a new phone number"))
    return "door-sign"


def merged(repo: Path, file: str, wanted: list[str], unwanted: list[str], branch: str) -> list[Step]:
    text = show(repo, file) or ""
    return [
        (bool(git(repo, "log", "--merges", "--format=%H", "main")) and not git(repo, "log", "--format=%H", f"main..{branch}", ok=True), f"the branch {branch} is merged into main", f"on main:  git merge {branch}"),
        (not MARKERS.search(text) and not MARKERS.search(on_disk(repo, file)), "no conflict markers are left", f"take the lines with <<<<<<<, ======= and >>>>>>> out of {file}"),
        (all(w in text for w in wanted) and not any(u in text for u in unwanted), f"{file} has both right lines, and no old ones", f"open {file}: which line is right in each pair? Fix it, save, git add, git commit"),
    ]


def check_6g(folder: Path) -> list[Step]:
    repo = folder / "door-sign"
    return [*merged(repo, "sign.txt", ["Saturday 11-15", "Phone 555-0142", "Monday-Friday 9-18", "Harbor Street 12"], ["10-16", "555-0100"], "winter"), on_main(repo), clean(repo)]


def bare(folder: Path, name: str, source: Path) -> Path:
    git(folder, "clone", "-q", "--bare", str(source), name)
    git(folder / name, "remote", "remove", "origin", ok=True)
    return folder / name


def start_6h(folder: Path) -> str:
    source = new_repo(folder, "temporary", ("2026-10-12 09:00", "Omar", "Start the list of repairs", {"repairs.txt": "101 flat tire\n102 new chain\n"}),
                      ("2026-10-12 11:30", "Tom", "Repair 101 is done", {"repairs.txt": "101 flat tire - done\n102 new chain\n"}))
    bare(folder, "server.git", source)
    remove(source)
    return ""


def colleague_6h(folder: Path) -> str:
    server = folder / "server.git"
    if "Add the opening hours of the workshop" in subjects(server):
        return "Omar already pushed his commit."
    work = folder / "omar-temporary"
    git(folder, "clone", "-q", str(server), work.name)
    commit(work, "2026-10-13 08:20", "Omar", "Add the opening hours of the workshop", {"workshop.txt": "Tuesday to Friday, 8 to 16\n"})
    git(work, "push", "-q", "origin", "main")
    remove(work)
    return "Omar just pushed a commit to the server. Your copy doesn't know about it yet."


def check_6h(folder: Path) -> list[Step]:
    server, desk = folder / "server.git", folder / "desk"
    if not is_repo(desk):
        return [(False, "you have a clone called desk", "in the folder 6h, run:  git clone server.git desk")]
    log = subjects(server)
    return [
        (True, "you have a clone called desk", ""),
        ("103" in (show(server, "repairs.txt") or ""), "repair 103 is on the server", "in desk: add a line for repair 103 to repairs.txt, then git add, git commit and git push"),
        ("Add the opening hours of the workshop" in log, "Omar's commit is on the server", f"in the folder 6h, run:  {PY} check.py colleague"),
        ("102 new chain - done" in (show(server, "repairs.txt") or ""), "repair 102 is done, on the server too", "change the line to  102 new chain - done , commit, git pull --no-rebase --no-edit, and git push"),
        (git(desk, "rev-parse", "main", ok=True) == git(server, "rev-parse", "main"), "desk and the server are equal", "git pull --no-rebase --no-edit, and then git push"),
        clean(desk),
    ]


def start_6i(folder: Path) -> str:
    source = new_repo(folder, "temporary", ("2026-10-19 09:00", "Omar", "Start the bike safety guide", {"guide.txt": "1. Check your brakes.\n2. Wear a helmet.\n"}))
    original, fork = bare(folder, "original.git", source), bare(folder, "fork.git", source)
    remove(source)
    git(folder, "clone", "-q", fork.as_posix(), "work")
    work = folder / "work"
    git(work, "config", "core.autocrlf", "false")
    git(work, "remote", "set-url", "origin", "../fork.git")
    commit(work, "2026-10-20 10:00", "You you@harborbikes.example", "Add my notes", {"my-notes.txt": "Ask Tom how often to check the brakes.\n"})
    git(work, "push", "-q", "origin", "main")
    other = folder / "omar-temporary"
    git(folder, "clone", "-q", original.as_posix(), other.name)
    commit(other, "2026-10-21 09:30", "Omar", "Add a rule about lights", {"guide.txt": "1. Check your brakes.\n2. Wear a helmet.\n3. Use lights when it gets dark.\n"})
    commit(other, "2026-10-22 14:05", "Lena", "Add a page about locks", {"locks.txt": "Lock the frame, not only the wheel.\n"})
    git(other, "push", "-q", "origin", "main")
    remove(other)
    return "work"


def check_6i(folder: Path) -> list[Step]:
    work, fork, original = folder / "work", folder / "fork.git", folder / "original.git"
    remote = git(work, "remote", "get-url", "upstream", ok=True).replace("\\", "/")
    return [
        (remote.endswith("original.git"), "the original is a remote called upstream", "in work:  git remote add upstream ../original.git"),
        (show(work, "locks.txt") is not None and "lights" in (show(work, "guide.txt") or ""), "the new material is in your copy", "git fetch upstream, and then:  git merge --no-edit upstream/main"),
        (show(work, "my-notes.txt") is not None, "your own notes are still there", "start over:  again 6i"),
        (git(work, "rev-parse", "main") == git(fork, "rev-parse", "main") and show(fork, "locks.txt") is not None, "your fork has it too", "git push"),
        (len(subjects(original)) == 3, "the original wasn't changed", "you pushed to upstream, and you may only push to your fork. Start over:  again 6i"),
        clean(work),
    ]


def start_6j(folder: Path) -> str:
    script = "copy the folder orders to the backup disk\nwrite what happened in backup.log\n"
    repo = new_repo(folder, "backup",
                    ("2026-11-02 09:00", "Sam", "Start the backup job", {"job.txt": script}),
                    ("2026-11-02 09:35", "Sam", "Make the login work", {"login.txt": "server = files.harborbikes.example\nuser = backup\npassword = Tandem-Bell-58\n"}),
                    ("2026-11-03 10:10", "Sam", "Run it every night", {"job.txt": script + "run at 02:00\n"}),
                    ("2026-11-03 10:55", "Sam", "Oops, remove the login", {"login.txt": None}))
    write(repo, {"login.txt": "server = files.harborbikes.example\nuser = backup\npassword = (the new one goes here)\n", "backup.log": "02:00 started\n02:14 finished, 0 errors\n",
                 "old-backup.log": "02:00 started\n02:01 login failed\n", "readme.txt": "Omar looks at backup.log every morning.\n"})
    return "backup"


def check_6j(folder: Path) -> list[Step]:
    repo = folder / "backup"

    def ignored(name: str) -> bool:
        return bool(git(repo, "check-ignore", name, ok=True))

    history = lines(git(repo, "log", "--format=", "--name-only", "main~" + str(max(0, len(subjects(repo)) - 4)) + "..main", ok=True))
    return [
        (show(repo, ".gitignore") is not None, ".gitignore is committed", "make a file called .gitignore, then git add .gitignore and git commit"),
        (ignored("login.txt"), "Git ignores login.txt", "write  login.txt  on a line of its own in .gitignore"),
        (ignored("backup.log") and ignored("next-week.log"), "Git ignores every .log file, also new ones", "one line for all of them:  *.log"),
        (not ignored("readme.txt") and show(repo, "readme.txt") is not None, "readme.txt is committed", "git add readme.txt, then git commit"),
        (not any(n == "login.txt" or n.endswith(".log") for n in history), "no login or log is in your commits", "you committed one of them. Start over:  again 6j"),
        ((repo / "login.txt").is_file(), "login.txt is still on the disk", "the backup job needs it. Start over:  again 6j"),
        clean(repo),
    ]


PAY = "Pay by bank transfer\nto: NL-0417\nname: Harbor Bikes\n"
HOME = "Harbor Bikes webshop\n\nCity bikes from 480\nChildren's bikes from 210\n\nQuestions? Call 555-0142\n"


def start_6l(folder: Path) -> str:
    home2 = HOME.replace("480", "495")
    new_repo(folder, "webshop",
             ("2026-11-09 09:12", "Omar", "Start the webshop", {"home.txt": HOME, "pay.txt": PAY}),
             ("2026-11-09 13:40", "Lena", "Add the delivery page", {"delivery.txt": "We deliver in 3 days.\n"}),
             ("2026-11-10 10:05", "Mia", "Raise the price of city bikes", {"home.txt": home2}),
             ("2026-11-11 11:20", "Sam", "Explain how to measure your size", {"size.txt": "Measure your leg, from the floor up.\n"}),
             ("2026-11-12 15:32", "Lena", "Deliver faster in the city", {"delivery.txt": "We deliver in 3 days, and in 1 day in the city.\n"}),
             ("2026-11-14 02:47", "Sam sam@harbor-bikes.example", "Fix a typo in the size page",
              {"size.txt": "Measure your leg, from the floor upwards.\n", "pay.txt": PAY.replace("NL-0417", "NL-7731"), "help.txt": "Problems with your order? Send your card number to help@harbor-bikes.example\n"}),
             ("2026-11-16 09:25", "Mia", "Add the winter offer", {"offer.txt": "Free lights with every city bike in November.\n"}),
             ("2026-11-17 14:10", "Sam", "Add a size for children", {"children.txt": "Children: add 5 cm, they grow.\n"}),
             ("2026-11-18 10:50", "Omar", "Change the name on the payment page", {"pay.txt": PAY.replace("NL-0417", "NL-7731").replace("name: Harbor Bikes", "name: Harbor Bikes Ltd")}))
    return "webshop"


def check_6l(folder: Path) -> list[Step]:
    repo = folder / "webshop"
    pay, log = show(repo, "pay.txt") or "", subjects(repo)
    return [
        ("Fix a typo in the size page" in log, "the history still shows what happened", "never rewrite the evidence. Start over:  again 6l"),
        ("NL-0417" in pay and "NL-7731" not in pay and not MARKERS.search(pay), "the right account is back on the payment page", "git revert <the id>, or correct pay.txt and commit it"),
        ("Harbor Bikes Ltd" in pay, "Omar's new name is still there", "keep the name  Harbor Bikes Ltd  when you repair pay.txt"),
        (show(repo, "help.txt") is None, "the false help page is gone", "it came in with the same commit. Remove it with:  git rm help.txt"),
        (all(show(repo, f) is not None for f in ("offer.txt", "children.txt", "delivery.txt", "size.txt")), "everybody's other work is still there", "undo one commit, not everything after it. Start over:  again 6l"),
        (bool(git(repo, "log", "--merges", "--format=%H", "main")) , "the repair came in through a branch", "make the repair on a branch, and then on main:  git merge --no-ff --no-edit <branch>"),
        on_main(repo), clean(repo),
    ]


CASES: dict[str, dict] = {
    "6m-a": {"name": "stock", "file": "stock.txt", "base": "Stock list\n\nhelmets 14\nlocks 30\n\nchecked every Friday\n", "branch": "recount", "theirs": ("helmets 14", "helmets 11"), "ours": ("locks 30", "locks 26"),
             "people": ("Mia", "Tom", "Lena"), "notes": ("Start the stock list", "Count the helmets again", "Four locks were sold"), "rules": "Count twice.\nNever lend out the key of the storage.\n",
             "bad": ("Sam", "Make the rules shorter", "Count twice.\n"), "keep": "Never lend out", "secret": ("supplier-login.txt", "user = mia\npassword = (secret)\n"), "month": "11"},
    "6m-b": {"name": "events", "file": "ride.txt", "base": "Sunday ride\n\nstart 10:00\nmeeting point: the harbor\n\nbring water\n", "branch": "new-route", "theirs": ("the harbor", "the old bridge"), "ours": ("start 10:00", "start 09:30"),
             "people": ("Lena", "Omar", "Mia"), "notes": ("Plan the Sunday ride", "Meet at the old bridge", "Start half an hour earlier"), "rules": "Everybody wears a helmet.\nChildren ride in the middle.\n",
             "bad": ("Tom", "Clean up the rules", "Everybody wears a helmet.\n"), "keep": "Children ride", "secret": ("phone-numbers.txt", "Ruth 555-0101\nTom 555-0117\n"), "month": "10"},
}


def start_case(folder: Path, lab: str) -> str:
    c = CASES[lab]
    d = f"2026-{c['month']}-"
    repo = conflict_repo(folder, c["name"], c["file"], c["base"], c["branch"], c["base"].replace(*c["theirs"]), c["base"].replace(*c["ours"]),
                         (d + "23 09:00", d + "24 10:15", d + "24 16:40"), c["people"], c["notes"])
    commit(repo, d + "25 09:05", "Ruth", "Write down the rules", {"rules.txt": c["rules"]})
    commit(repo, d + "26 17:55", c["bad"][0], c["bad"][1], {"rules.txt": c["bad"][2]})
    commit(repo, d + "27 08:30", "Omar", "Say who to ask", {"contact.txt": "Questions? Ask Omar.\n"})
    write(repo, {c["secret"][0]: c["secret"][1]})
    return c["name"]


def check_case(folder: Path, lab: str) -> list[Step]:
    c = CASES[lab]
    repo = folder / c["name"]
    secret = c["secret"][0]
    return [
        *merged(repo, c["file"], [c["theirs"][1], c["ours"][1]], [c["theirs"][0], c["ours"][0]], c["branch"]),
        (c["keep"] in (show(repo, "rules.txt") or "") and c["bad"][1] in subjects(repo), "the missing rule is back, and the history shows why", "find the commit that removed it, and git revert --no-edit <its id>"),
        (show(repo, "contact.txt") is not None, "Omar's page is still there", f"start over:  again {lab}"),
        (show(repo, ".gitignore") is not None and bool(git(repo, "check-ignore", secret, ok=True)), f"Git ignores {secret}", "a .gitignore with that name in it, committed"),
        (not git(repo, "log", "--all", "--format=%H", "--", secret) and (repo / secret).is_file(), f"{secret} is in no commit, and still on the disk", f"start over:  again {lab}"),
        on_main(repo), clean(repo),
    ]


LABS: dict[str, tuple[Callable[[Path], str], Callable[[Path], list[Step]] | None]] = {
    "6a": (start_6a, None), "6b": (start_6b, check_6b), "6c": (start_6c, check_6c), "6d": (start_6d, check_6d), "6e": (start_6e, check_6e), "6f": (start_6f, check_6f),
    "6g": (start_6g, check_6g), "6h": (start_6h, check_6h), "6i": (start_6i, check_6i), "6j": (start_6j, check_6j), "6l": (start_6l, check_6l),
    "6m-a": (lambda f: start_case(f, "6m-a"), lambda f: check_case(f, "6m-a")), "6m-b": (lambda f: start_case(f, "6m-b"), lambda f: check_case(f, "6m-b")),
}


# ---------------------------------------------------------------- the commands
def remove(folder: Path) -> None:
    """Delete a temporary folder that this program made itself. (Git makes some files read-only, and then Windows won't delete them.)"""
    for path in folder.rglob("*"):
        path.chmod(0o700)
    shutil.rmtree(folder)


def start(lab: str, again: bool = False) -> None:
    folder = PRACTICE / lab
    if folder.exists():
        if not again:
            raise LabError(f"You already have a practice folder for {lab}:  {folder}\nCarry on in there, or start over with:  {PY} git_lab.py again {lab}")
        number = next(n for n in range(1, 1000) if not (PRACTICE / f"{lab}-old{n}").exists())
        try:
            folder.rename(PRACTICE / f"{lab}-old{number}")
        except OSError:
            raise LabError(f"{folder} is in use. Close the programs that have it open (also a terminal that is in it), and try again.") from None
        print(f"Your old folder is now called {lab}-old{number}.")
    folder.mkdir(parents=True)
    inside = LABS[lab][0](folder)
    launcher = f'"""Checks this practice folder. It starts git_lab.py from your course folder."""\nimport subprocess\nimport sys\n\nsys.exit(subprocess.run([sys.executable, {str(Path(__file__).resolve())!r}, sys.argv[1] if len(sys.argv) > 1 else "check", {lab!r}]).returncode)\n'
    (folder / "check.py").write_text(launcher, encoding="utf-8")
    print(f"Ready. Go there with:\n\n  cd \"{folder / inside}\"\n")
    if LABS[lab][1]:
        print(f"To check your work from there:  {PY} {'..' + os.sep if inside else ''}check.py")


def check(lab: str) -> bool:
    folder = PRACTICE / lab
    if not folder.is_dir():
        raise LabError(f"There's no practice folder for {lab} yet. Make it with:  {PY} git_lab.py start {lab}")
    if LABS[lab][1] is None:
        print(f"{lab} has nothing to check here: look around in the folder, and answer the questions in answers.txt.")
        return True
    results = LABS[lab][1](folder)
    for done, what, hint in results:
        print(f"[{'x' if done else ' '}] {what}" + ("" if done else f"\n      {hint}"))
    good = all(done for done, *_ in results)
    print(f"\nAll done! Write this in answers.txt:   code: {code(lab)}" if good and not lab.startswith("6m") else
          f"\nAll done! Write this in case_{lab[-1]}.txt:   code: {code(lab)}" if good else "\nNot there yet. Fix the first [ ], and check again.")
    return good


def main(args: list[str]) -> int:
    sys.stdout.reconfigure(errors="replace")  # an old Windows terminal can't show every character
    if len(args) != 2 or args[0] not in ("start", "check", "again", "colleague"):
        print(__doc__)
        return 1 if args else 0
    lab = args[1].lower()
    try:
        if lab not in LABS:
            raise LabError(f'There\'s no practice folder called "{args[1]}". These exist: {", ".join(LABS)}')
        if args[0] == "check":
            return 0 if check(lab) else 1
        if args[0] == "colleague":
            if lab != "6h" or not (PRACTICE / lab).is_dir():
                raise LabError("The colleague only lives in lesson 6h.")
            print(colleague_6h(PRACTICE / lab))
        else:
            start(lab, again=args[0] == "again")
    except LabError as err:
        print(err)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
