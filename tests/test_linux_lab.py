"""course8's practice folders: always the same, solvable with the commands from the lessons, and usual mistakes don't get the code.

The labs for 8e, 8f, 8i, 8j and 8l change the computer itself (accounts, packages, services), so they only run where that's harmless:
in CI, or in a container, with MILO_LINUX_ROOT_LABS=1.
"""
import hashlib
import importlib.util
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

COURSE = Path(__file__).resolve().parent.parent / "courses/course8-linux"
spec = importlib.util.spec_from_file_location("linux_lab", COURSE / "linux_lab.py")
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)
pytestmark = pytest.mark.xdist_group("linux")  # one after the other: some labs change accounts and services
linux = pytest.mark.skipif(sys.platform != "linux", reason="the labs need Linux")
whole_computer = pytest.mark.skipif(sys.platform != "linux" or not os.environ.get("MILO_LINUX_ROOT_LABS"), reason="changes the computer: only in CI (MILO_LINUX_ROOT_LABS=1)")


@pytest.fixture
def desk(tmp_path, monkeypatch, capsys):
    """desk(lab, inside) starts a lab, and gives a function that types commands in it."""
    monkeypatch.setattr(lab, "PRACTICE", tmp_path / "linux-practice")

    def begin(name, inside=""):
        lab.start(name)
        assert not passes(name, capsys) or lab.LABS[name][1] is None, "an untouched folder must not get the code"

        def sh(commands, fails=False, where=inside):
            run = subprocess.run(["bash", "-c", "set -e\n" + commands], cwd=lab.PRACTICE / name / where, env=os.environ | {"MILO_LINUX_PRACTICE": str(lab.PRACTICE)}, capture_output=True, text=True, stdin=subprocess.DEVNULL)
            assert bool(run.returncode) == fails, f"{commands}\n{run.stdout}{run.stderr}"
            return run.stdout + run.stderr
        return sh
    yield begin
    if sys.platform == "linux":
        lab.stop_8g(tmp_path / "linux-practice/8g")


def passes(name, capsys):
    capsys.readouterr()
    good = lab.check(name)
    out = capsys.readouterr().out
    assert (lab.code(name) in out) == good
    passes.said = out
    return good


def test_logs_are_the_same_on_every_computer():
    logs = [lab.visits_log(), lab.auth_log(**lab.LOG_8K), lab.auth_log(**lab.LOG_8N), *(lab.auth_log(**c["log"]) for c in lab.CASES.values())]
    assert hashlib.sha256("".join(logs).encode()).hexdigest()[:16] == "a59808c87c6833a3"


def test_codes_are_different():
    assert len({lab.code(name) for name in lab.LABS}) == len(lab.LABS)


@linux
def test_8c(desk, capsys):
    sh = desk("8c")
    sh('grep "404" visits.log > not-found.txt; cut -d" " -f2 visits.log | sort | uniq -c | sort -nr | head -3 > top3.txt')
    sh('grep " 404" visits.log > not-found.txt; ./check')
    assert passes("8c", capsys)
    sh("cut -d' ' -f2 visits.log | uniq -c | sort -nr | head -3 > top3.txt")   # sort forgotten
    assert not passes("8c", capsys)


@linux
def test_8d(desk, capsys):
    sh = desk("8d", "shop")
    sh("chmod 600 salaries.txt; chmod 644 price-list.txt; chmod u+x count-bikes.sh; chmod 777 orders", )
    assert not passes("8d", capsys)
    sh("chmod 750 orders; ./count-bikes.sh; ../check")
    assert passes("8d", capsys)
    sh("chmod 777 count-bikes.sh")
    assert not passes("8d", capsys)


@linux
def test_8g(desk, capsys):
    sh = desk("8g")
    pid = lambda name: str(lab.running(lab.PRACTICE / "8g")[name][0])
    deadline = time.time() + 5
    while not all(lab.running(lab.PRACTICE / "8g").values()) and time.time() < deadline:
        time.sleep(0.1)
    time.sleep(0.5)   # until the script has set its trap
    assert "/.cache/kworkerd" in sh("ps auxww")
    bad = pid("kworkerd")
    sh(f"kill {bad}")
    time.sleep(0.3)
    assert not passes("8g", capsys), "this one ignores a normal kill"
    sh(f"kill -9 {bad}")
    time.sleep(0.3)
    assert passes("8g", capsys)
    sh(f"kill {pid('price-sync')}")
    time.sleep(0.3)
    assert not passes("8g", capsys)


SCRIPT = '#!/bin/bash\nmkdir -p "$BACKUP_DIR"\ncp notes.txt "$BACKUP_DIR/notes-$(date +%F).txt"\necho "Saved"\n'


@linux
def test_8h(desk, capsys):
    sh = desk("8h")
    script = lab.PRACTICE / "8h/save-notes.sh"
    script.write_text(SCRIPT)
    assert not passes("8h", capsys), "not executable yet"
    sh("chmod u+x save-notes.sh; export BACKUP_DIR=~/my-backup-test; HOME=$PWD; BACKUP_DIR=$PWD/b ./save-notes.sh")
    assert passes("8h", capsys)
    for wrong in (SCRIPT.replace('"$BACKUP_DIR"', "$BACKUP_DIR").replace('"$BACKUP_DIR/', "$BACKUP_DIR/").replace('.txt"\necho', ".txt\necho"), "# comment\n" + SCRIPT, SCRIPT.replace("$BACKUP_DIR", "./backup"), SCRIPT.replace("%F", "%d")):
        script.write_text(wrong)
        assert not passes("8h", capsys), wrong


@linux
def test_8m(desk, capsys):
    sh = desk("8m", "server")
    assert sorted(sh("find . -type f -perm -o=w").split()) == ["./opt/backup.sh", "./srv/shop/database.conf"]
    sh("sed -i 's/^PermitRootLogin yes/PermitRootLogin no/; s/^PasswordAuthentication yes/PasswordAuthentication no/' etc/ssh/sshd_config")
    sh("sed -i 's/omar,sam/omar/' etc/group; sed -i '/backup-job/s#/bin/bash#/usr/sbin/nologin#' etc/passwd; chmod 755 opt/backup.sh; chmod 640 srv/shop/database.conf")
    assert not passes("8m", capsys)
    sh("mv var/www/html/customers.sql var/backups/")
    assert passes("8m", capsys)
    sh("sed -i 's/omar//' etc/group")
    assert not passes("8m", capsys)


@linux
def test_8n(desk, capsys):
    sh = desk("8n", "server")
    assert sh("grep ':0:0:' etc/passwd").count("\n") == 2
    sh("sed -i '/^support/d' etc/passwd; rm etc/cron.d/logcheck; sed -i '/vps-4471/d' home/omar/.ssh/authorized_keys; sed -i 's/^PasswordAuthentication yes/PasswordAuthentication no/' etc/ssh/sshd_config")
    assert not passes("8n", capsys)
    sh("sed -i 's/omar,mia/omar/' etc/group")
    assert passes("8n", capsys)
    sh("sed -i '/203.0.113.99/d' var/log/auth.log")
    assert not passes("8n", capsys), "the evidence is gone"


@linux
@pytest.mark.parametrize("name", sorted(lab.CASES))
def test_8o(desk, capsys, name):
    sh, case = desk(name, "server"), lab.CASES[name]
    assert sh("find . -type f -perm -o=w").strip() == "./" + case["secret"]
    sh(f"rm etc/cron.d/{case['cron']}; chmod 640 {case['secret']}")
    assert not passes(name, capsys)
    sh("sed -i 's/^PasswordAuthentication yes/PasswordAuthentication no/' etc/ssh/sshd_config")
    assert passes(name, capsys)


@linux
def test_start_over_keeps_the_old_folder(desk, capsys):
    desk("8d", "shop")
    with pytest.raises(lab.LabError, match="again 8d"):
        lab.start("8d")
    (lab.PRACTICE / "8d/shop/mine.txt").write_text("my work")
    lab.start("8d", again=True)
    assert (lab.PRACTICE / "8d-old1/shop/mine.txt").read_text() == "my work"


def test_command_line():
    say = lambda *args: subprocess.run([sys.executable, str(COURSE / "linux_lab.py"), *args], capture_output=True, text=True)
    assert "start 8d" in say().stdout
    wrong = say("check", "9z")
    assert wrong.returncode == 1 and ("These exist" in wrong.stdout if sys.platform == "linux" else "needs Linux" in wrong.stdout)


# ---------------------------------------------------------------- the ones that change the computer
@whole_computer
def test_8e(desk, capsys):
    sh = desk("8e")
    sh("sudo adduser --disabled-password --gecos '' kim; sudo addgroup repairs; sudo usermod -aG repairs kim; sudo mkdir /srv/repairs; sudo chgrp repairs /srv/repairs")
    assert not passes("8e", capsys)
    sh("sudo chmod 770 /srv/repairs; sudo -u kim touch /srv/repairs/test.txt")
    sh("sudo -u nobody ls /srv/repairs", fails=True)
    assert passes("8e", capsys), passes.said
    sh("sudo rm -r /srv/repairs; sudo deluser kim; sudo rm -r /home/kim; sudo delgroup repairs")


@whole_computer
def test_8f(desk, capsys):
    sh = desk("8f")
    sh("sudo apt-get update -q; sudo apt-get install -yq tree sl; tree -L 1 / > folders.txt")
    assert not passes("8f", capsys)
    sh("sudo apt-get remove -yq sl")
    assert passes("8f", capsys), passes.said


@whole_computer
def test_8i(desk, capsys):
    sh = desk("8i")
    sh("sudo mkdir -p /srv/bikeshop; sudo cp index.html /srv/bikeshop/; sudo cp bikeshop.service /etc/systemd/system/; sudo systemctl daemon-reload; sudo systemctl start bikeshop || true")
    time.sleep(1)
    said = sh("systemctl status bikeshop --no-pager || true; sudo journalctl -u bikeshop --no-pager")
    assert "217/USER" in said and "user credentials" in said, said
    assert not passes("8i", capsys)
    sh("sudo sed -i 's/www-dta/www-data/' /etc/systemd/system/bikeshop.service; sudo systemctl daemon-reload; sudo systemctl start bikeshop; sudo systemctl enable bikeshop")
    time.sleep(2)
    assert "127.0.0.1:8090" in sh("ss -tln")
    assert passes("8i", capsys), passes.said
    sh("sudo systemctl disable --now bikeshop; sudo rm /etc/systemd/system/bikeshop.service; sudo systemctl daemon-reload")


@whole_computer
def test_8j(desk, capsys):
    sh = desk("8j")
    line = lambda when, path: sh(f"./disk-note.sh; echo '{when} * * * {path}' | crontab -")
    whole = str(lab.PRACTICE / "8j/disk-note.sh")
    for when, path in (("45 13", whole), ("45 3", "./disk-note.sh")):
        line(when, path)
        assert not passes("8j", capsys)
    sh(f"echo '3 45 * * * {whole}' | crontab -", fails=True)   # cron itself refuses "hour 45"
    line("45 3", whole)
    assert passes("8j", capsys), passes.said
    sh("crontab -r")


@whole_computer
def test_8l(desk, capsys):
    sh = desk("8l")
    sh("sudo apt-get install -yq openssh-server; sudo systemctl start ssh; mkdir -p ~/.ssh; chmod 700 ~/.ssh; test -f ~/.ssh/id_ed25519 || ssh-keygen -q -t ed25519 -N '' -f ~/.ssh/id_ed25519")
    sh("cat ~/.ssh/id_ed25519.pub >> ~/.ssh/authorized_keys; chmod 600 ~/.ssh/authorized_keys")
    sh("printf 'PasswordAuthentication no\\nPermitRootLogin no\\n' | sudo tee /etc/ssh/sshd_config.d/10-harbor.conf; sudo sshd -t; sudo systemctl restart ssh")
    time.sleep(1)
    assert "hi" in sh("ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new localhost echo hi")
    assert "passwordauthentication no" in sh("sudo sshd -T | grep -i passwordauth")
    assert passes("8l", capsys), passes.said
