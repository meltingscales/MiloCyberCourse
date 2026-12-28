"""course6's practice repositories: always the same, solvable with the commands from the lessons, and usual mistakes don't get the code."""
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

import pytest

COURSE = Path(__file__).resolve().parent.parent / "courses/course6-git"
spec = importlib.util.spec_from_file_location("git_lab", COURSE / "git_lab.py")
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)


class Desk:
    """A learner at the keyboard: git with their own settings (as Git for Windows sets them up), and files that they edit."""
    def __init__(self, base: Path):
        self.base = base
        config = base / "learner.gitconfig"
        config.write_text("[user]\nname = Milo\nemail = milo@example.com\n[core]\nautocrlf = true\n", encoding="utf-8")
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")} | {"GIT_CONFIG_GLOBAL": str(config), "GIT_CONFIG_NOSYSTEM": "1", "GIT_EDITOR": "false"}
        self.here = base

    def start(self, name: str, inside: str):
        lab.start(name)
        self.here = lab.PRACTICE / name / inside

    def git(self, line: str, fails: bool = False):
        args = [a.replace("~", " ") for a in line.split()]
        run = subprocess.run(["git", *args], cwd=self.here, env=self.env, capture_output=True, text=True, encoding="utf-8")
        assert bool(run.returncode) == fails, f"git {line}: {run.stdout}{run.stderr}"
        return run.stdout + run.stderr

    def edit(self, name: str, old: str, new: str):
        path = self.here / name
        text = path.read_text(encoding="utf-8")
        assert old in text
        path.write_text(text.replace(old, new), encoding="utf-8")

    def save(self, name: str, text: str):
        (self.here / name).write_text(text, encoding="utf-8")


@pytest.fixture
def desk(tmp_path, monkeypatch):
    monkeypatch.setattr(lab, "PRACTICE", tmp_path / "git-practice")
    learner = Desk(tmp_path)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", learner.env["GIT_CONFIG_GLOBAL"])
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    return learner


def passes(name: str, capsys) -> bool:
    capsys.readouterr()
    good = lab.check(name)
    assert (lab.code(name) in capsys.readouterr().out) == good
    return good


def test_commit_ids_are_the_same_on_every_computer(desk):
    desk.start("6a", "handbook")
    assert lab.git(desk.here, "rev-parse", "--short=7", "main") == "742d639"
    assert "nothing to commit" in desk.git("status")


@pytest.mark.parametrize("name", [n for n, (_, check) in lab.LABS.items() if check])
def test_an_untouched_folder_gets_no_code(name, desk, capsys):
    lab.start(name)
    assert not passes(name, capsys)


def test_6b(desk, capsys):
    desk.start("6b", "shop")
    desk.edit("prices.txt", "helmet 39", "helmet 42")
    desk.save("returns.txt", "Bring it back within 14 days.\n")
    desk.git("add prices.txt")
    desk.git("commit -m Raise~the~helmet~price")
    desk.git("add returns.txt")
    desk.git("commit -m Explain~how~returns~work")
    assert passes("6b", capsys)
    desk.git("add private.txt")
    desk.git("commit -m Add~the~private~file")
    assert not passes("6b", capsys)


def test_6c(desk, capsys):
    desk.start("6c", "journal")
    desk.git("init -b main")
    for name in ("monday.txt", "tuesday.txt"):
        desk.save(name, "one\n")
        desk.git(f"add {name}")
        desk.git("commit -m Write~the~day")
    assert not passes("6c", capsys)
    desk.save("monday.txt", "one\ntwo\n")
    desk.git("add monday.txt")
    desk.git("commit -m Add~a~line")
    assert passes("6c", capsys)


def test_6d(desk, capsys):
    desk.start("6d", "settings")
    assert "discount = 15" in desk.git("diff --staged") and "NL-0471" in desk.git("diff")
    desk.git("commit -m Start~the~discount")
    assert passes("6d", capsys)
    desk.git("restore settings.txt")
    assert passes("6d", capsys)


def test_6d_staging_the_mistake(desk, capsys):
    desk.start("6d", "settings")
    desk.git("add settings.txt")
    desk.git("commit -m Start~the~discount")
    assert not passes("6d", capsys)


def test_6e(desk, capsys):
    desk.start("6e", "planning")
    desk.git("restore rota.txt")
    desk.git("restore --staged offer-to-supplier.txt")
    assert not passes("6e", capsys)
    desk.git("revert --no-edit " + desk.git("log --format=%h -1 --skip=1").strip())
    assert passes("6e", capsys)


def test_6f(desk, capsys):
    desk.start("6f", "website")
    desk.git("switch -c summer-sale")
    desk.save("banner.txt", "Summer sale: 20% off\n")
    desk.git("add banner.txt")
    desk.git("commit -m Announce~the~sale")
    desk.git("switch main")
    assert "Fast-forward" in desk.git("merge summer-sale")
    desk.git("branch -d summer-sale")
    desk.git("merge --no-edit new-footer")
    assert passes("6f", capsys)


@pytest.mark.parametrize("wrong", [False, True])
def test_6g(wrong, desk, capsys):
    desk.start("6g", "door-sign")
    assert "CONFLICT" in desk.git("merge winter", fails=True)
    sign = (desk.here / "sign.txt").read_text(encoding="utf-8")
    assert sign.count("<<<<<<<") == 1
    top, rest = sign.split("<<<<<<<", 1)
    desk.save("sign.txt", top + ("Saturday 11-15\nPhone 555-0100\n" if wrong else "Saturday 11-15\nPhone 555-0142\n") + rest.split(">>>>>>> winter\n")[1])
    desk.git("add sign.txt")
    desk.git("commit -m Merge~the~winter~hours")
    assert passes("6g", capsys) != wrong


def test_6h(desk, capsys):
    desk.start("6h", "")
    desk.git("clone server.git desk")
    desk.here /= "desk"
    repairs = "101 flat tire - done\n102 new chain\n103 bent wheel\n"
    desk.save("repairs.txt", repairs)
    desk.git("add repairs.txt")
    desk.git("commit -m Add~repair~103")
    desk.git("push")
    lab.colleague_6h(lab.PRACTICE / "6h")
    assert "already" in lab.colleague_6h(lab.PRACTICE / "6h")
    desk.save("repairs.txt", repairs.replace("new chain", "new chain - done"))
    desk.git("commit -am Repair~102~is~done")
    assert "rejected" in desk.git("push", fails=True)
    desk.git("pull --no-rebase --no-edit")
    desk.git("push")
    assert passes("6h", capsys)


def test_6i(desk, capsys):
    desk.start("6i", "work")
    desk.git("remote add upstream ../original.git")
    desk.git("fetch upstream")
    assert len(desk.git("log --oneline main..upstream/main").splitlines()) == 2
    desk.git("merge --no-edit upstream/main")
    assert not passes("6i", capsys)
    desk.git("push")
    assert passes("6i", capsys)


def test_6j(desk, capsys):
    desk.start("6j", "backup")
    assert "Tandem-Bell-58" in desk.git("log -p -- login.txt")
    desk.save(".gitignore", "login.txt\n*.log\n")
    desk.git("add .")
    desk.git("commit -m Ignore~logs~and~the~login")
    assert passes("6j", capsys)


def test_6j_everything_committed(desk, capsys):
    desk.start("6j", "backup")
    desk.git("add .")
    desk.git("commit -m Add~all~files")
    assert not passes("6j", capsys)


def test_6l(desk, capsys):
    desk.start("6l", "webshop")
    bad = desk.git("log --format=%h -1 --grep=typo").strip()
    desk.git("switch -c repair-payment")
    desk.git(f"revert --no-edit {bad}", fails=True)
    desk.save("pay.txt", "Pay by bank transfer\nto: NL-0417\nname: Harbor Bikes Ltd\n")
    desk.git("add pay.txt")
    desk.git("commit -m Undo~the~false~payment~page")
    desk.git("switch main")
    desk.git("merge --no-ff --no-edit repair-payment")
    assert passes("6l", capsys)


@pytest.mark.parametrize("name", ["6m-a", "6m-b"])
def test_the_assessment(name, desk, capsys):
    c = lab.CASES[name]
    desk.start(name, c["name"])
    desk.git(f"merge {c['branch']}", fails=True)
    desk.save(c["file"], c["base"].replace(*c["theirs"]).replace(*c["ours"]))
    desk.git(f"add {c['file']}")
    desk.git("commit -m Merge~both~changes")
    desk.git("revert --no-edit " + desk.git(f"log --format=%h -1 --author={c['bad'][0]} -- rules.txt").strip())
    assert not passes(name, capsys)
    desk.save(".gitignore", c["secret"][0] + "\n")
    desk.git("add .gitignore")
    desk.git("commit -m Ignore~the~private~file")
    assert passes(name, capsys)


def test_starting_over_keeps_the_old_folder(desk, capsys):
    desk.start("6b", "shop")
    desk.save("mine.txt", "work\n")
    with pytest.raises(lab.LabError, match="already have"):
        lab.start("6b")
    lab.start("6b", again=True)
    assert (lab.PRACTICE / "6b-old1/shop/mine.txt").is_file() and not (desk.here / "mine.txt").exists()


def test_the_command_line(tmp_path):
    env = os.environ | {"MILO_GIT_PRACTICE": str(tmp_path / "practice")}

    def run(*args, cwd=COURSE):
        done = subprocess.run([sys.executable, *args], cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
        assert not done.stderr
        return done

    assert run("git_lab.py").returncode == 0
    assert "These exist" in run("git_lab.py", "start", "6z").stdout
    assert "no practice folder" in run("git_lab.py", "check", "6b").stdout
    assert "colleague only lives" in run("git_lab.py", "colleague", "6b").stdout
    assert run("git_lab.py", "start", "6b").returncode == 0
    inside = run("../check.py", cwd=tmp_path / "practice/6b/shop")   # the short way that the lessons use
    assert inside.returncode == 1 and "Not there yet" in inside.stdout
