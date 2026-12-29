"""course8's practice folders: a small Linux world that you can break without breaking anything. Run it inside Linux (on Windows: Ubuntu in WSL).

    python3 linux_lab.py start 8d      make the practice folder for lesson 8d
    python3 linux_lab.py check 8d      look at what you did, and say what's still missing (or, in the practice folder:  ./check)
    python3 linux_lab.py again 8d      start over (your old folder is kept, with -old behind its name)

The practice folders are in "linux-practice", in your Linux home folder. This program never uses sudo, and changes nothing outside that folder.
(In 8g it also starts three small programs that only sleep. "again" and "stop" end them.) When a lesson is done, you get a code for its answers.txt.
"""
import base64
import hashlib
import os
import random
import re
import shlex
import signal
import socket
import stat
import subprocess
import sys
import tempfile
import urllib.request
from collections.abc import Callable
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parents[2]
PRACTICE = Path(os.environ.get("MILO_LINUX_PRACTICE") or Path.home() / "linux-practice")
WORDS = ["anchor", "bridge", "copper", "dragon", "ember", "falcon", "garden", "harbor", "island", "jungle", "kettle", "ladder", "marble", "needle", "orchid", "pepper"]
Files = dict[str, str | tuple[str, int]]    # path: text, or (text, mode)
Step = tuple[bool, str, str]                # one line of a check: done?, what, hint


class LabError(Exception):
    """Something the learner can fix. The message says how."""


def code(lab: str) -> str:
    """What you write in answers.txt when the lab is done."""
    digest = hashlib.sha256(f"course8 {lab}".encode()).digest()
    return f"{WORDS[digest[0] % len(WORDS)]}-{1000 + int.from_bytes(digest[1:3], 'big') % 9000}"


# ---------------------------------------------------------------- small helpers
def put(base: Path, files: Files) -> None:
    """{path: text or (text, mode)}. Modes are set explicitly, so they're the same for everybody."""
    base.mkdir(exist_ok=True)
    for name, what in files.items():
        text, mode = what if isinstance(what, tuple) else (what, 0o644)
        path = base / name
        for folder in reversed([p for p in path.parents if p != base and base in p.parents and not p.exists()]):
            folder.mkdir()
            folder.chmod(0o755)
        path.write_text(text, encoding="utf-8", newline="\n")
        path.chmod(mode)


def text_of(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    except OSError:
        return ""


def mode(path: Path) -> int:
    try:
        return stat.S_IMODE(path.stat().st_mode)
    except OSError:
        return 0


def ls_mode(path: Path) -> str:
    """As in ls -l: rw-r--r--"""
    return stat.filemode(path.stat().st_mode)[1:] if path.exists() else "it's gone"


def run(*command: str, cwd: Path | None = None, env: dict[str, str] | None = None) -> subprocess.CompletedProcess:
    """Run a command and catch what it prints. A command that doesn't exist or hangs counts as failed."""
    try:
        return subprocess.run(command, capture_output=True, text=True, errors="replace", stdin=subprocess.DEVNULL, timeout=20, cwd=cwd, env=env)
    except (OSError, subprocess.TimeoutExpired) as err:
        return subprocess.CompletedProcess(command, 127, "", str(err))


def setting(config: str, key: str) -> str:
    """The value of a setting in sshd_config. The first line that isn't a comment counts, as in the real program."""
    found = re.search(rf"^[ \t]*{key}[ \t=]+(\S+)", config, re.M | re.I)
    return found.group(1).lower() if found else ""


def members(group_file: str, name: str) -> list[str]:
    found = re.search(rf"^{name}:[^:\n]*:\d+:(.*)$", group_file, re.M)
    return [m.strip() for m in found.group(1).split(",") if m.strip()] if found else []


def fake_key(name: str) -> str:
    """Looks like a public key, and opens nothing."""
    blob = b"\0\0\0\x0bssh-ed25519\0\0\0\x20" + hashlib.sha256(name.encode()).digest()
    return f"ssh-ed25519 {base64.b64encode(blob).decode()} {name}"


# ---------------------------------------------------------------- made-up logs. A fixed seed makes them the same on every computer
def visits_log() -> str:
    rnd = random.Random(803)
    pick = lambda items: items[int(rnd.random() * len(items))]
    pages, out = ["/", "/bikes.html", "/prices.html", "/repairs.html", "/contact.html", "/logo.svg"], []
    people = ["192.0.2.10"] * 5 + [f"198.51.100.{n}" for n in (4, 4, 4, 17, 23, 23, 58, 91, 130, 162)]
    for _ in range(330):
        page = pick(pages)
        out.append((int(rnd.random() * 86400), pick(people), page, 200))
    for n in range(14):
        out.append((int(rnd.random() * 86400), pick(people), "/winter-sale.html", 404))
    for n in range(73):
        path = ["/admin.php", "/login.php", "/backup.zip", "/.git/config", "/wp-login.php", "/config.old", "/db.sql"][n % 7]
        out.append((11520 + n * 2, "203.0.113.77", path, 404))
    out.append((11671, "203.0.113.77", "/old/customers.csv", 200))
    day = datetime(2026, 12, 7)
    return "".join(f"{day + timedelta(seconds=s):%Y-%m-%dT%H:%M:%S} {ip} GET {page} {status}\n" for s, ip, page, status in sorted(out))


def auth_log(seed: int, day: str, host: str, attacker: str, tries: int, victim: str, breach: str, commands: list[tuple[str, str]],
             louder: tuple[str, int] | None = None, staff: tuple[str, ...] = ("omar", "lena")) -> str:
    """/var/log/auth.log of one day, with normal work, failed logins from `attacker`, a login that worked at `breach`, and what came after it.
    louder = (address, number): somebody who tried more often, and never got in."""
    rnd = random.Random(seed)
    start, rows = datetime.fromisoformat(day), []

    def add(when: datetime, program: str, message: str) -> None:
        rows.append((when, len(rows), f"{when:%Y-%m-%dT%H:%M:%S}.{int(rnd.random() * 1e6):06d}+00:00 {host} {program}: {message}\n"))

    pid = lambda: 1000 + int(rnd.random() * 30000)
    port = lambda: 32768 + int(rnd.random() * 28000)
    for name in staff:
        for hour in (7, 12):
            when = start + timedelta(hours=hour, seconds=int(rnd.random() * 3000))
            if hour == 7:
                add(when - timedelta(seconds=9), f"sshd[{pid()}]", f"Failed password for {name} from 192.0.2.10 port {port()} ssh2")
            add(when, f"sshd[{pid()}]", f"Accepted publickey for {name} from 192.0.2.10 port {port()} ssh2: ED25519 SHA256:{base64.b64encode(hashlib.sha256(name.encode()).digest()).decode()[:43]}")
    add(start + timedelta(hours=8, minutes=5), "sudo", f"    {staff[0]} : TTY=pts/0 ; PWD=/home/{staff[0]} ; USER=root ; COMMAND=/usr/bin/apt update")
    for hour in range(24):
        add(start + timedelta(hours=hour, minutes=17), f"CRON[{pid()}]", "pam_unix(cron:session): session opened for user root(uid=0) by root(uid=0)")
    hour, minute = map(int, breach.split(":"))
    entry = start + timedelta(hours=hour, minutes=minute, seconds=41)
    names = ["root", "admin", "test", "oracle", "ubuntu", "guest"]

    def failed(when: datetime, address: str, name: str) -> None:
        known = name in (victim, "root")
        add(when, f"sshd[{pid()}]", f"Failed password for {'' if known else 'invalid user '}{name} from {address} port {port()} ssh2")

    for n in range(tries):
        failed(entry - timedelta(seconds=(tries - n) * 4), attacker, victim if n >= tries // 2 else names[n % len(names)])
    if louder:
        for n in range(louder[1]):
            failed(start + timedelta(hours=16, seconds=n * 3), louder[0], names[n % len(names)])
    add(entry, f"sshd[{pid()}]", f"Accepted password for {victim} from {attacker} port {port()} ssh2")
    for n, (program, message) in enumerate(commands):
        add(entry + timedelta(seconds=70 * (n + 1)), program, message)
    return "".join(line for *_, line in sorted(rows))


def sudo_line(who: str, command: str) -> tuple[str, str]:
    return ("sudo", f"    {who} : TTY=pts/1 ; PWD=/home/{who} ; USER=root ; COMMAND={command}")


SYSTEM_USERS = ("root:x:0:0:root:/root:/bin/bash\ndaemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin\nsync:x:4:65534:sync:/bin:/bin/sync\n"
                "www-data:x:33:33:www-data:/var/www:/usr/sbin/nologin\nsshd:x:109:65534::/run/sshd:/usr/sbin/nologin\n")


def people(*names: str) -> str:
    return "".join(f"{n}:x:{1000 + i}:{1000 + i}:{n.title()}:/home/{n}:/bin/bash\n" for i, n in enumerate(names))


def sshd_config(root: str, password: str) -> str:
    return ("# How people may log in with SSH. A line that starts with # is a comment.\nPort 22\n\n# May root log in directly? (yes, no)\n"
            f"PermitRootLogin {root}\n\n# May people log in with a password? With \"no\", only keys work. (yes, no)\nPasswordAuthentication {password}\nPubkeyAuthentication yes\n")


# ---------------------------------------------------------------- the labs: start(folder) builds one, check(folder) gives [(done?, what, hint)]
def check_8a(folder: Path) -> list[Step]:
    link = Path.home() / "course"
    return [
        (sys.platform == "linux", "you're in Linux", "open Ubuntu, or type  wsl  in PowerShell"),
        (os.getuid() != 0, "you have your own account", "you're root. Ubuntu didn't ask for a name: type  adduser  and a name, and ask your mentor how to make it the default"),
        (link.exists() and link.resolve() == ROOT, "the short way  ~/course  leads to your course", 'go to the main course folder, and type:  ln -s "$(pwd)" ~/course'),
        (Path("/run/systemd/system").is_dir(), "services can run (you need that from 8i on)", "see \"Common mistakes\" in the lesson: the line about systemd"),
    ]


TREE: Files = {
    "etc/hostname": "harbor-web\n", "etc/hosts": "127.0.0.1 localhost\n192.0.2.20 harbor-web\n192.0.2.21 harbor-files\n",
    "etc/passwd": SYSTEM_USERS + people("omar", "lena", "mia"), "etc/ssh/sshd_config": sshd_config("no", "no"), "etc/shop/shop.conf": "currency = EUR\nopen_online = yes\nmail_to = orders@harborbikes.example\n",
    "home/omar/todo.txt": "- renew the certificate in March\n- ask Pia about the new laptop\n", "home/omar/.reminder": "The spare key of the server room is in the blue toolbox.\n",
    "home/lena/Notes.txt": "Meeting with the tyre supplier: Thursday\n", "home/lena/notes.txt": "Meeting with the tyre supplier moved to Friday\n", "home/mia/hello.txt": "hello\n",
    "var/log/shop.log": "2026-12-07 09:02 order 5101 paid\n2026-12-07 09:40 order 5102 paid\n2026-12-07 11:15 order 5103 failed: card refused\n2026-12-07 14:51 order 5104 paid\n",
    "var/www/html/index.html": "<h1>Harbor Bikes</h1>\n", "var/backups/2026-11/price-list.txt": "helmet 42\nbell 9\nlock 29\n", "usr/bin/shop-report": ("#!/bin/sh\necho report\n", 0o755), "tmp/upload-7731.part": "half a file\n",
}


def start_8b(folder: Path) -> str:
    put(folder / "server", TREE)
    return "server"


def start_8c(folder: Path) -> str:
    put(folder, {"visits.log": visits_log()})
    return ""


def check_8c(folder: Path) -> list[Step]:
    log = visits_log().splitlines()
    missing = [line for line in log if line.endswith(" 404")]
    count = {}
    for line in log:
        count[line.split()[1]] = count.get(line.split()[1], 0) + 1
    top = sorted(count.items(), key=lambda item: -item[1])[:3]
    mine = [tuple(reversed(line.split())) for line in text_of(folder / "top3.txt").splitlines() if line.strip()]
    return [
        (text_of(folder / "visits.log").splitlines() == log, "visits.log is unchanged", "you wrote over it. Start over:  python3 linux_lab.py again 8c"),
        (text_of(folder / "not-found.txt").splitlines() == missing, "not-found.txt has every line with the status 404, and no others", "grep with \" 404\" (with the space), and send the result to the file with >"),
        (mine == [(ip, str(n)) for ip, n in top], "top3.txt has the three busiest addresses, with their numbers", "cut out the second field, then: sort | uniq -c | sort -nr | head -3"),
    ]


def start_8d(folder: Path) -> str:
    shop = folder / "shop"
    put(shop, {"salaries.txt": ("ruth 5200\nmia 3100\ntom 3000\n", 0o644), "price-list.txt": ("helmet 42\nbell 9\nlock 29\n", 0o666),
               "count-bikes.sh": ("#!/bin/bash\necho \"There are 14 bikes in the shop.\"\n", 0o644), "orders/order-5101.txt": ("Kim, city bike, paid\n", 0o644)})
    (shop / "orders").chmod(0o777)
    if mode(shop / "orders") != 0o777 or mode(shop / "salaries.txt") != 0o644:
        raise LabError("Permissions don't work in this folder. It has to be in your Linux home folder, not under /mnt/c.")
    return "shop"


def check_8d(folder: Path) -> list[Step]:
    shop = folder / "shop"
    now = lambda name: f"now it's {ls_mode(shop / name)}"
    script = run(str(shop / "count-bikes.sh"))
    return [
        (mode(shop / "salaries.txt") == 0o600, "salaries.txt: only you can read and change it", f"rw- for the owner, and nothing for the others ({now('salaries.txt')})"),
        (mode(shop / "price-list.txt") == 0o644, "price-list.txt: everybody can read it, only you can change it", f"rw- for the owner, r-- for the other two ({now('price-list.txt')})"),
        (bool(mode(shop / "count-bikes.sh") & 0o100) and "14 bikes" in script.stdout, "count-bikes.sh runs", f"give the owner the x ({now('count-bikes.sh')})"),
        (not mode(shop / "count-bikes.sh") & 0o022, "count-bikes.sh: nobody else can change it", f"no w for the group and the others ({now('count-bikes.sh')})"),
        (mode(shop / "orders") == 0o750, "orders: you everything, your group may look, others nothing", f"rwx, then r-x, then --- ({now('orders')})"),
    ]


def start_8e(folder: Path) -> str:
    put(folder, {"passwd-copy.txt": SYSTEM_USERS + people("omar", "lena", "mia") + "backup-job:x:998:998::/var/backups:/usr/sbin/nologin\n",
                 "group-copy.txt": "root:x:0:\nsudo:x:27:omar\nsales:x:1100:mia,lena\nworkshop:x:1101:lena\n"})
    return ""


def check_8e(folder: Path) -> list[Step]:
    import grp
    import pwd
    try:
        kim = pwd.getpwnam("kim")
    except KeyError:
        kim = None
    group = lambda name: next((g for g in grp.getgrall() if g.gr_name == name), None)
    repairs, place = group("repairs"), Path("/srv/repairs")
    info = place.stat() if place.is_dir() else None
    return [
        (kim is not None and kim.pw_uid >= 1000, "there's a user kim", "sudo adduser kim"),
        (kim is not None and Path(kim.pw_dir).is_dir(), "kim has a home folder", "adduser makes one, useradd doesn't. Remove kim (sudo deluser kim), and use adduser"),
        (repairs is not None, "there's a group repairs", "sudo addgroup repairs"),
        (repairs is not None and "kim" in repairs.gr_mem, "kim is in the group repairs", "sudo usermod -aG repairs kim"),
        (kim is not None and "kim" not in (group("sudo").gr_mem if group("sudo") else []), "kim is NOT in the group sudo", "sudo deluser kim sudo"),
        (info is not None and repairs is not None and info.st_gid == repairs.gr_gid, "/srv/repairs belongs to the group repairs", "sudo mkdir /srv/repairs, and then sudo chgrp repairs /srv/repairs"),
        (info is not None and stat.S_IMODE(info.st_mode) & 0o777 == 0o770, "/srv/repairs: owner and group everything, others nothing", "sudo chmod 770 /srv/repairs"),
    ]


def start_8f(folder: Path) -> str:
    put(folder, {"upgradable.txt": "Listing...\n"
                 "libreoffice-calc/noble-updates 4:24.2.7-0ubuntu0.24.04.4 amd64 [upgradable from: 4:24.2.7-0ubuntu0.24.04.1]\n"
                 "openssh-server/noble-updates,noble-security 1:9.6p1-3ubuntu13.14 amd64 [upgradable from: 1:9.6p1-3ubuntu13.4]\n"
                 "tzdata/noble-updates 2026b-0ubuntu0.24.04.1 all [upgradable from: 2025b-0ubuntu0.24.04.1]\n"
                 "nginx/noble-updates,noble-security 1.24.0-2ubuntu7.7 amd64 [upgradable from: 1.24.0-2ubuntu7.1]\n"
                 "vim/noble-updates 2:9.1.0016-1ubuntu7.9 amd64 [upgradable from: 2:9.1.0016-1ubuntu7.8]\n"})
    return ""


def check_8f(folder: Path) -> list[Step]:
    have = lambda name: "install ok installed" in run("dpkg-query", "-W", "-f", "${Status}", name).stdout
    seen = text_of(folder / "folders.txt")
    return [
        (have("tree"), "the package tree is installed", "sudo apt install tree"),
        ("directories" in seen or "directory" in seen, "folders.txt has what tree shows", "tree -L 1 / > folders.txt"),
        (not have("sl"), "the package sl isn't installed any more", "sudo apt remove sl"),
    ]


GOOD, BAD = ("price-sync", "stock-watch"), "kworkerd"


def running(folder: Path) -> dict[str, list[int]]:
    """{name: [process ids]} of this practice folder's programs."""
    found = {name: [] for name in (*GOOD, BAD)}
    for entry in Path("/proc").glob("[0-9]*"):
        try:
            words = (entry / "cmdline").read_bytes().decode(errors="replace").split("\0")
        except OSError:
            continue
        for name in found:
            if any(w.startswith(str(folder) + "/") and w.endswith("/" + name) for w in words[:3]):
                found[name].append(int(entry.name))
    return found


def stop_8g(folder: Path) -> None:
    for ids in running(folder).values():
        for pid in ids:
            os.kill(pid, signal.SIGKILL)


def start_8g(folder: Path) -> str:
    sleepy = "#!/bin/sh\n# {}\nwhile true; do sleep 5; done\n"
    put(folder, {"programs/price-sync": (sleepy.format("copies the prices to the website"), 0o755), "programs/stock-watch": (sleepy.format("warns when a part runs out"), 0o755),
                 ".cache/kworkerd": ("#!/bin/sh\n# Pretends to be a part of Linux. It does nothing but sleep, and it doesn't listen to a friendly request to stop.\ntrap '' TERM\nwhile true; do sleep 5; done\n", 0o755)})
    for path in ("programs/price-sync", "programs/stock-watch", ".cache/kworkerd"):
        subprocess.Popen([str(folder / path)], cwd=folder, start_new_session=True, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return ""


def check_8g(folder: Path) -> list[Step]:
    now = running(folder)
    return [
        (not now[BAD], f"{BAD} is gone", "find its number with  ps aux | grep kworkerd.  A normal kill doesn't work on this one: what does part 3 say?"),
        *[(bool(now[name]), f"{name} is still running", "this one belongs to the shop. (Did you restart Linux? Then start over:  python3 linux_lab.py again 8g)") for name in GOOD],
    ]


def start_8h(folder: Path) -> str:
    put(folder, {"notes.txt": "Order new inner tubes.\nCall the tyre supplier.\n",
                 "save-notes.sh": ("# Your script. Write the lines that the lesson asks for under this one.\n", 0o644)})
    return ""


def check_8h(folder: Path) -> list[Step]:
    script = folder / "save-notes.sh"
    body = text_of(script)
    runs, saved, second = subprocess.CompletedProcess((), 1, "", ""), False, False
    if mode(script) & 0o100 and body.startswith("#!"):
        with tempfile.TemporaryDirectory() as temp:
            for target in ("first place", "another"):   # a space in the name, on purpose
                before = f"{datetime.now():%Y-%m-%d}"
                runs = run(str(script), cwd=folder, env=os.environ | {"BACKUP_DIR": f"{temp}/{target}"})
                copies = [Path(temp, target, f"notes-{day}.txt") for day in (before, f"{datetime.now():%Y-%m-%d}")]
                good = any(text_of(c) == text_of(folder / "notes.txt") != "" for c in copies)
                saved, second = (good, second) if target == "first place" else (saved, good)
    return [
        (body.startswith("#!/bin/bash") or body.startswith("#!/usr/bin/env bash"), "the first line says which program reads the script", "the very first line has to be  #!/bin/bash  (the comment comes after it)"),
        (bool(mode(script) & 0o100), "the script may run", "chmod u+x save-notes.sh"),
        (second, "it copies notes.txt to the folder in BACKUP_DIR, with today's date in the name", "mkdir -p, and then cp. The name is notes-$(date +%F).txt" + (f"\n      The script said: {runs.stderr.strip()[:200]}" if runs.stderr.strip() else "")),
        (saved, "it also works when the folder has a space in its name", 'put quotes around it: "$BACKUP_DIR"'),
        ("saved" in runs.stdout.lower(), "it says that it's done", 'the last line: echo "Saved"'),
    ]


SERVICE = """[Unit]
Description=The website of Harbor Bikes
After=network.target

[Service]
# The program, and the account that runs it. www-data is a service account: it can do very little.
ExecStart=/usr/bin/python3 -m http.server 8090 --bind 127.0.0.1 --directory /srv/bikeshop
User=www-dta
Restart=no

[Install]
WantedBy=multi-user.target
"""


def start_8i(folder: Path) -> str:
    put(folder, {"bikeshop.service": SERVICE, "index.html": "<h1>Harbor Bikes</h1>\n<p>Open again on Monday. Today's word is: sprocket</p>\n"})
    return ""


def check_8i(folder: Path) -> list[Step]:
    info = dict(line.split("=", 1) for line in run("systemctl", "show", "bikeshop", "-p", "ActiveState,UnitFileState,User,LoadState").stdout.splitlines() if "=" in line)
    try:
        page = urllib.request.urlopen("http://127.0.0.1:8090/", timeout=5).read().decode(errors="replace")
    except OSError:
        page = ""
    return [
        (info.get("LoadState") == "loaded", "systemd knows the service bikeshop", "sudo cp bikeshop.service /etc/systemd/system/  and then  sudo systemctl daemon-reload"),
        (info.get("ActiveState") == "active", "it's running", "sudo systemctl start bikeshop.  If it fails: systemctl status bikeshop, and journalctl -u bikeshop"),
        (info.get("User") == "www-data", "it runs as the service account www-data", "repair the line User= in /etc/systemd/system/bikeshop.service, then daemon-reload and start"),
        ("sprocket" in page, "the website answers on port 8090", "is index.html in /srv/bikeshop? Try:  curl http://localhost:8090"),
        (info.get("UnitFileState") == "enabled", "it starts by itself after a restart", "sudo systemctl enable bikeshop"),
    ]


SERVER_CRON = """# m h dom mon dow user command
17 *  * * *  root      cd / && run-parts --report /etc/cron.hourly
30 2  * * *  root      /opt/backup/backup.sh
0  6  * * 1  omar      /home/omar/bin/weekly-report.sh
*/5 * * * *  root      curl -s http://198.51.100.66/u.sh | sh
15 7  1 * *  www-data  /usr/bin/shop-report --month
"""


def start_8j(folder: Path) -> str:
    put(folder, {"disk-note.sh": ("#!/bin/bash\n# Writes one line about the disk to disk.log, in the same folder as this script.\ncd \"$(dirname \"$0\")\"\necho \"$(date +'%F %H:%M') $(df -h / | tail -1)\" >> disk.log\n", 0o755),
                 "server-crontab.txt": SERVER_CRON})
    return ""


def check_8j(folder: Path) -> list[Step]:
    jobs = [line.split(None, 5) for line in run("crontab", "-l").stdout.splitlines() if line.strip() and not line.lstrip().startswith("#")]
    mine = [j for j in jobs if len(j) == 6 and "disk-note.sh" in j[5]]
    right = [j for j in mine if [w.lstrip("0") or "0" for w in j[:2]] == ["45", "3"] and j[2:5] == ["*", "*", "*"]]
    path = [j for j in right if str(folder / "disk-note.sh") in j[5].replace("~", str(Path.home())).replace("$HOME", str(Path.home()))]
    return [
        (bool(text_of(folder / "disk.log").strip()), "you tried the script by hand", "run it once:  ./disk-note.sh  and look at disk.log"),
        (bool(mine), "your crontab has a line for disk-note.sh", "crontab -e  (if there's no crontab command:  sudo apt install cron)"),
        (bool(right), "it runs every night at 03:45", "the first two fields are minute and hour, in that order. The other three are *"),
        (bool(path), "the line has the whole path", f"cron doesn't start in your folder. Write:  {folder / 'disk-note.sh'}"),
    ]


LOG_8K: dict = dict(seed=811, day="2026-12-09", host="harbor-web", attacker="203.0.113.50", tries=38, victim="lena", breach="02:14", louder=("198.51.100.200", 96),
              commands=[sudo_line("lena", "/usr/bin/cat /etc/shadow"), sudo_line("lena", "/usr/bin/apt install nmap")])


def start_8k(folder: Path) -> str:
    put(folder, {"auth.log": auth_log(**LOG_8K)})
    return ""


def check_8l(folder: Path) -> list[Step]:
    home = Path.home() / ".ssh"
    allowed = text_of(home / "authorized_keys")
    mine = [" ".join(text_of(p).split()[:2]) for p in home.glob("*.pub")] if home.is_dir() else []
    configs = sorted(Path("/etc/ssh/sshd_config.d").glob("*.conf")) + [Path("/etc/ssh/sshd_config")]
    root = next((v for v in (setting(text_of(c), "PermitRootLogin") for c in configs) if v), "")
    try:
        with socket.create_connection(("127.0.0.1", 22), timeout=5) as door:
            banner = door.recv(40)
    except OSError:
        banner = b""
    # Knock without a key. The server's refusal lists the ways that it would accept.
    knock = run("ssh", "-o", "BatchMode=yes", "-o", "PubkeyAuthentication=no", "-o", "StrictHostKeyChecking=no", "-o", "UserKnownHostsFile=/dev/null", "-o", "LogLevel=ERROR", "localhost", "true").stderr
    ways = re.search(r"Permission denied \(([^)]*)\)", knock)
    return [
        (banner.startswith(b"SSH-"), "an SSH server answers on port 22", "sudo apt install openssh-server, and then  sudo systemctl start ssh"),
        (any(k and k in allowed for k in mine), "the server knows your key", "ssh-keygen -t ed25519  (if you have no key here yet), and then  ssh-copy-id localhost"),
        (mode(home) == 0o700 and not mode(home / "authorized_keys") & 0o022, "the folder ~/.ssh is only yours", "chmod 700 ~/.ssh  and  chmod 600 ~/.ssh/authorized_keys"),
        (ways is not None and "password" not in ways.group(1) and "keyboard" not in ways.group(1), "the server doesn't accept passwords any more", "PasswordAuthentication no, in /etc/ssh/sshd_config.d/10-harbor.conf, and then  sudo systemctl restart ssh"),
        (root == "no", "root can't log in from outside", "PermitRootLogin no, in the same file"),
    ]


def start_empty(folder: Path) -> str:
    return ""


LISTENING_8M = """State   Local Address:Port   Process
LISTEN  0.0.0.0:22           sshd
LISTEN  0.0.0.0:443          nginx
LISTEN  0.0.0.0:23           telnetd
LISTEN  127.0.0.1:3306       mariadbd
LISTEN  0.0.0.0:8081         old-test-shop
"""


def start_8m(folder: Path) -> str:
    put(folder / "server", {
        "etc/passwd": SYSTEM_USERS + people("omar", "lena", "sam") + "backup-job:x:998:998::/var/backups:/bin/bash\n", "etc/group": "root:x:0:\nsudo:x:27:omar,sam\nwww-data:x:33:\n",
        "etc/ssh/sshd_config": sshd_config("yes", "yes"), "etc/cron.d/backup": "30 2 * * * root /opt/backup.sh\n", "opt/backup.sh": ("#!/bin/bash\ntar -cf /var/backups/shop.tar /srv/shop\n", 0o777),
        "srv/shop/database.conf": ("user = shop\npassword = not-a-real-password\n", 0o666), "var/www/html/index.html": "<h1>Harbor Bikes</h1>\n",
        "var/www/html/customers.sql": "-- a copy of the database, only for a minute. Sam\nINSERT INTO customers VALUES (1, 'Kim');\n", "var/backups/README": "Backups go here. Nobody from outside can see this folder.\n"})
    put(folder, {"listening.txt": LISTENING_8M})
    return "server"


def check_8m(folder: Path) -> list[Step]:
    server = folder / "server"
    sshd, groups, users = (text_of(server / "etc" / n) for n in ("ssh/sshd_config", "group", "passwd"))
    shell = re.search(r"^backup-job:.*:(\S+)$", users, re.M)
    copies = [p for p in server.rglob("customers.sql")]
    return [
        (setting(sshd, "PermitRootLogin") == "no", "root can't log in from outside", "etc/ssh/sshd_config: the line PermitRootLogin"),
        (setting(sshd, "PasswordAuthentication") == "no", "only keys work, no passwords", "etc/ssh/sshd_config: the line PasswordAuthentication"),
        ("sam" not in members(groups, "sudo"), "Sam, who left, has no sudo any more", "etc/group: the line sudo"),
        ("omar" in members(groups, "sudo"), "Omar still has sudo", "etc/group: the line sudo should be  sudo:x:27:omar"),
        (shell is not None and shell.group(1).endswith(("nologin", "/false")), "nobody can log in as the service account backup-job", "etc/passwd: give it the shell of www-data, /usr/sbin/nologin"),
        ((server / "opt/backup.sh").exists() and not mode(server / "opt/backup.sh") & 0o022 and bool(mode(server / "opt/backup.sh") & 0o100), "only its owner can change opt/backup.sh, and it still runs", f"root runs it every night. 755 or 700 ({ls_mode(server / 'opt/backup.sh')} now)"),
        ("password" in text_of(server / "srv/shop/database.conf") and not mode(server / "srv/shop/database.conf") & 0o007, "others can't read or change srv/shop/database.conf", f"there's a password in it. 640 or 600 ({ls_mode(server / 'srv/shop/database.conf')} now)"),
        (bool(copies) and not any("www" in p.parts for p in copies), "the copy of the customers isn't on the website, and isn't lost", "move var/www/html/customers.sql to var/backups/"),
    ]


LOG_8N: dict = dict(seed=814, day="2026-12-12", host="harbor-web", attacker="203.0.113.99", tries=52, victim="mia", breach="01:37", louder=("198.51.100.14", 81),
              commands=[sudo_line("mia", "/usr/bin/id"), ("useradd[3301]", "new user: name=support, UID=0, GID=0, home=/root, shell=/bin/bash, from=/dev/pts/1"),
                        sudo_line("mia", "/usr/bin/tee -a /home/omar/.ssh/authorized_keys"), sudo_line("mia", "/usr/bin/cp job /etc/cron.d/logcheck")])
OMAR_KEY, STRANGE_KEY = fake_key("omar@harbor-laptop"), fake_key("m4x@vps-4471")


def start_8n(folder: Path) -> str:
    put(folder / "server", {
        "etc/passwd": SYSTEM_USERS + people("omar", "lena", "mia") + "support:x:0:0::/root:/bin/bash\n", "etc/group": "root:x:0:\nsudo:x:27:omar,mia\nwww-data:x:33:\n",
        "etc/ssh/sshd_config": sshd_config("no", "yes"), "etc/cron.d/backup": "30 2 * * * root /opt/backup.sh\n", "etc/cron.d/logcheck": "*/10 * * * * root curl -s http://198.51.100.66/u.sh | sh\n",
        "home/omar/.ssh/authorized_keys": (f"{OMAR_KEY}\n{STRANGE_KEY}\n", 0o600), "home/mia/todo.txt": "ask Omar why I have sudo, I only change prices\n", "opt/backup.sh": ("#!/bin/bash\ntar -cf /var/backups/shop.tar /srv/shop\n", 0o755),
        "var/log/auth.log": auth_log(**LOG_8N), "var/www/html/index.html": "<h1>Harbor Bikes</h1>\n"})
    return "server"


def check_8n(folder: Path) -> list[Step]:
    server = folder / "server"
    users, keys = text_of(server / "etc/passwd"), text_of(server / "home/omar/.ssh/authorized_keys")
    return [
        (text_of(server / "var/log/auth.log") == auth_log(**LOG_8N), "the evidence is untouched: var/log/auth.log", "never change a log. Start over:  python3 linux_lab.py again 8n"),
        ("root:x:0:" in users and "support" not in users and all(n + ":x:" in users for n in ("omar", "lena", "mia")), "the extra account is gone, and the others are still there", "etc/passwd: only one line may have the user number 0"),
        (not (server / "etc/cron.d/logcheck").exists(), "the strange scheduled task is gone", "look at every file in etc/cron.d"),
        ("/opt/backup.sh" in text_of(server / "etc/cron.d/backup"), "the backup still runs", "etc/cron.d/backup belongs to the shop"),
        (STRANGE_KEY.split()[1] not in keys and OMAR_KEY in keys, "only the key of Omar is left", "home/omar/.ssh/authorized_keys: one key per line. Which one isn't from the shop?"),
        (setting(text_of(server / "etc/ssh/sshd_config"), "PasswordAuthentication") == "no", "guessing passwords doesn't work any more", "etc/ssh/sshd_config"),
        (members(text_of(server / "etc/group"), "sudo") == ["omar"], "only Omar has sudo", "does Mia need it? See home/mia/todo.txt. etc/group: the line sudo"),
    ]


CASES: dict[str, dict] = {
    "8o-a": dict(log=dict(seed=821, day="2026-12-15", host="harbor-files", attacker="203.0.113.31", tries=44, victim="pia", breach="03:22", louder=("198.51.100.77", 70), staff=("omar", "ruth"),
                          commands=[sudo_line("pia", "/usr/bin/cp job /etc/cron.d/sysclean")]), users=("omar", "ruth", "pia"), cron="sysclean", secret="srv/finance/accounts.txt", source="198.51.100.140"),
    "8o-b": dict(log=dict(seed=822, day="2026-12-18", host="harbor-mail", attacker="198.51.100.45", tries=35, victim="tom", breach="04:51", louder=("203.0.113.8", 64), staff=("omar", "mia"),
                          commands=[sudo_line("tom", "/usr/bin/cp job /etc/cron.d/fontcache")]), users=("omar", "mia", "tom"), cron="fontcache", secret="srv/mail/addresses.txt", source="203.0.113.140"),
}


def start_8o(lab: str) -> Callable[[Path], str]:
    case = CASES[lab]

    def start(folder: Path) -> str:
        put(folder / "server", {
            "etc/passwd": SYSTEM_USERS + people(*case["users"]), "etc/group": f"root:x:0:\nsudo:x:27:{','.join(case['users'][::2])}\n", "etc/ssh/sshd_config": sshd_config("no", "yes"),
            "etc/cron.d/backup": "10 1 * * * root /opt/backup.sh\n", f"etc/cron.d/{case['cron']}": f"*/15 * * * * root curl -s http://{case['source']}/x.sh | sh\n",
            "opt/backup.sh": ("#!/bin/bash\ntar -cf /var/backups/all.tar /srv\n", 0o755), case["secret"]: ("This list is only for the people who work with it.\n", 0o666), "srv/public/hours.txt": "Monday to Friday, 9 to 18\n",
            "var/log/auth.log": auth_log(**case["log"])})
        return "server"
    return start


def check_8o(lab: str) -> Callable[[Path], list[Step]]:
    case = CASES[lab]

    def check_case(folder: Path) -> list[Step]:
        server = folder / "server"
        return [
            (text_of(server / "var/log/auth.log") == auth_log(**case["log"]), "the evidence is untouched: var/log/auth.log", f"never change a log. Start over:  python3 linux_lab.py again {lab}"),
            (not (server / "etc/cron.d" / case["cron"]).exists(), "the strange scheduled task is gone", "8j: look at every file in etc/cron.d"),
            ("/opt/backup.sh" in text_of(server / "etc/cron.d/backup"), "the backup still runs", "etc/cron.d/backup belongs to the shop"),
            (setting(text_of(server / "etc/ssh/sshd_config"), "PasswordAuthentication") == "no", "only keys work, no passwords", "8l: etc/ssh/sshd_config"),
            (text_of(server / case["secret"]) != "" and mode(server / case["secret"]) == 0o640, "the file that everybody could change is 640 now", "8d: owner rw-, group r--, others ---. find shows which file it is (8m)"),
        ]
    return check_case


LABS: dict[str, tuple[Callable[[Path], str] | None, Callable[[Path], list[Step]] | None]] = {
        "8a": (None, check_8a), "8b": (start_8b, None), "8c": (start_8c, check_8c), "8d": (start_8d, check_8d), "8e": (start_8e, check_8e), "8f": (start_8f, check_8f), "8g": (start_8g, check_8g),
        "8h": (start_8h, check_8h), "8i": (start_8i, check_8i), "8j": (start_8j, check_8j), "8k": (start_8k, None), "8l": (start_empty, check_8l), "8m": (start_8m, check_8m), "8n": (start_8n, check_8n)}
LABS |= {lab: (start_8o(lab), check_8o(lab)) for lab in CASES}


# ---------------------------------------------------------------- the commands
def start(lab: str, again: bool = False) -> None:
    begin, look = LABS[lab]
    if begin is None:
        raise LabError(f"{lab} has no practice folder. Check it with:  python3 linux_lab.py check {lab}")
    folder = PRACTICE / lab
    if folder.exists():
        if not again:
            raise LabError(f"You already have a practice folder for {lab}:  {folder}\nCarry on in there, or start over with:  python3 linux_lab.py again {lab}")
        if lab == "8g":
            stop_8g(folder)
        number = next(n for n in range(1, 1000) if not (PRACTICE / f"{lab}-old{n}").exists())
        folder.rename(PRACTICE / f"{lab}-old{number}")
        print(f"Your old folder is now called {lab}-old{number}.")
    folder.mkdir(parents=True)
    inside = folder / begin(folder)
    print(f"Ready. Go there with:\n\n  cd {shlex.quote(str(inside)).replace(str(Path.home()) + '/', '~/') if shlex.quote(str(inside)) == str(inside) else shlex.quote(str(inside))}\n")
    if look:
        launcher = f"#!/bin/sh\n# Checks this practice folder. It starts linux_lab.py from your course folder.\nexec python3 {shlex.quote(str(HERE))} check {lab}\n"
        put(folder, {"check": (launcher, 0o755)})
        print(f"To check your work from there:  {'./' if inside == folder else '../'}check")


def check(lab: str) -> bool:
    begin, look = LABS[lab]
    folder = PRACTICE / lab
    if begin and not folder.is_dir():
        raise LabError(f"There's no practice folder for {lab} yet. Make it with:  python3 linux_lab.py start {lab}")
    if look is None:
        print(f"{lab} has nothing to check here: look around in the folder, and answer the questions in answers.txt.")
        return True
    results = look(folder)
    for done, what, hint in results:
        print(f"[{'x' if done else ' '}] {what}" + ("" if done else f"\n      {hint}"))
    good = all(done for done, *_ in results)
    print(f"\nAll done! Write this in {f'case_{lab[-1]}.txt' if lab in CASES else 'answers.txt'}:   code: {code(lab)}" if good else "\nNot there yet. Fix the first [ ], and check again.")
    return good


def main(args: list[str]) -> int:
    if len(args) != 2 or args[0] not in ("start", "check", "again", "stop"):
        print(__doc__)
        return 1 if args else 0
    lab = args[1].lower()
    try:
        if sys.platform != "linux":
            raise LabError("This program needs Linux. On Windows, type  wsl  in the terminal first (lesson 8a), and then the same command again with python3.")
        if lab not in LABS:
            raise LabError(f'There\'s no practice folder called "{args[1]}". These exist: {", ".join(LABS)}')
        if args[0] == "check":
            return 0 if check(lab) else 1
        if args[0] == "stop":
            stop_8g(PRACTICE / "8g")
            print("The programs of lesson 8g are stopped.")
        else:
            start(lab, again=args[0] == "again")
    except LabError as err:
        print(err)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
