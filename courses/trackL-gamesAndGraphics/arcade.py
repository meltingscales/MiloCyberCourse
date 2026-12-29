"""The workbench of L1 to L7: the window, the keys, the mouse and the clock of every game. GIVEN and finished. You don't have to read it.

Each lesson has a file with your functions (the rules), and a play.py that puts them on the screen:

    cd courses\\trackL-gamesAndGraphics\\L1_tic_tac_toe
    py play.py

Three parts, for the curious:
  * Scene    a drawing: a list of rectangles, circles and texts. It knows nothing about windows, so a test can look at it.
  * Machine  runs one game. If one of your functions isn't written yet, or stops with an error, or never ends, it says so in one line, and the game goes on.
  * run()    opens the window, and passes keys, clicks and time on to the machine. Only this part needs tkinter.

After you change your file, close the window and start play.py again: Python reads your file only once.
"""
import importlib.util
import signal
import sys
import threading
import time
import traceback
from collections.abc import Callable
from html import escape
from pathlib import Path
from types import ModuleType
from typing import TYPE_CHECKING

if TYPE_CHECKING:       # only for the type hints: tkinter itself is imported in run()
    import tkinter

DARK, LIGHT, GREY = "#14202b", "#f4f6f8", "#8a99a6"
FONT = "Segoe UI, Arial, sans-serif"
TOO_LONG = 10       # seconds. A function that needs longer has probably got a loop that never ends
KEYS = {"Left": "left", "Right": "right", "Up": "up", "Down": "down", "space": "space", "Return": "enter", "Escape": "escape", "BackSpace": "backspace"}


# ---------------------------------------------------------------- the drawing
class Scene:
    """A list of shapes. x grows to the right, y grows DOWN, (0, 0) is the corner at the top left. All numbers are pixels."""

    def __init__(self, width: int, height: int, background: str = DARK) -> None:
        self.width, self.height, self.background = width, height, background
        self.shapes: list[tuple] = []       # ("rect", x, y, ...), one for each shape

    def rect(self, x: float, y: float, width: float, height: float, color: str, outline: str = "") -> None:
        self.shapes.append(("rect", x, y, width, height, color, outline))

    def circle(self, x: float, y: float, radius: float, color: str, outline: str = "") -> None:
        """x and y are the middle."""
        self.shapes.append(("circle", x, y, radius, color, outline))

    def line(self, x1: float, y1: float, x2: float, y2: float, color: str, thick: float = 2) -> None:
        self.shapes.append(("line", x1, y1, x2, y2, color, thick))

    def text(self, x: float, y: float, text: str | int, size: int = 16, color: str = LIGHT) -> None:
        """x and y are the middle of the text."""
        self.shapes.append(("text", x, y, str(text), size, color))

    def banner(self, text: str) -> None:
        """A big message across the middle, for example at the end of a game."""
        size = min(26, int(self.width * 1.6 / max(len(text), 1)))
        self.rect(0, self.height / 2 - 30, self.width, 60, "#f2c14e")
        self.text(self.width / 2, self.height / 2, text, size, DARK)

    def svg(self, title: str = "a game") -> str:
        """The same drawing as an SVG picture (the pictures in the lessons are made with it)."""
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" width="{self.width}" height="{self.height}" font-family="{FONT}">',
               f"  <title>{escape(title)}</title>", f'  <rect width="{self.width}" height="{self.height}" fill="{self.background}"/>']
        for kind, *v in self.shapes:
            v = [f"{n:g}" if isinstance(n, (int, float)) else n for n in v]
            if kind == "rect":
                out.append(f'  <rect x="{v[0]}" y="{v[1]}" width="{v[2]}" height="{v[3]}" fill="{v[4]}" stroke="{v[5] or "none"}"/>')
            elif kind == "circle":
                out.append(f'  <circle cx="{v[0]}" cy="{v[1]}" r="{v[2]}" fill="{v[3]}" stroke="{v[4] or "none"}"/>')
            elif kind == "line":
                out.append(f'  <line x1="{v[0]}" y1="{v[1]}" x2="{v[2]}" y2="{v[3]}" stroke="{v[4]}" stroke-width="{v[5]}" stroke-linecap="round"/>')
            else:
                out.append(f'  <text x="{v[0]}" y="{v[1]}" font-size="{v[3]}" fill="{v[4]}" text-anchor="middle" dominant-baseline="central">{escape(v[2])}</text>')
        return "\n".join([*out, "</svg>", ""])


class Game:
    """What a game can have. Each play.py makes one of these, and replaces the parts that it needs."""
    title = "A game"
    width, height = 480, 360    # pixels
    tick_ms = 0                 # pause between two ticks of the clock, in thousandths of a second. 0: no clock
    help = ""                   # one line under the picture

    def draw(self, scene: Scene) -> None: ...
    def key(self, name: str) -> None: ...
    def key_up(self, name: str) -> None: ...
    def click(self, x: int, y: int, button: str) -> None: ...
    def tick(self, seconds: float) -> None: ...
    def status(self) -> str: return ""


# ---------------------------------------------------------------- running a game, with or without a window
class TooLong(Exception):
    pass


def explain(error: BaseException) -> str:
    """One friendly line about what went wrong in the learner's function."""
    frames = [f for f in traceback.extract_tb(error.__traceback__) if Path(f.filename).name not in ("arcade.py", "play.py")]
    mine = [f for f in frames if "trackL" in f.filename] or frames
    if isinstance(error, NotImplementedError) and mine:
        return f"Not written yet: {mine[-1].name}() in {Path(mine[-1].filename).name}, line {mine[-1].lineno}"
    where = f"{Path(mine[-1].filename).name}, line {mine[-1].lineno}, in {mine[-1].name}(): " if mine else ""
    if isinstance(error, TooLong):
        return f"{where}stopped after {TOO_LONG} seconds. Is there a loop that never ends?"
    if not mine:    # play.py got something that it can't use, so a function gave back the wrong thing
        return f"One of your functions gave back something that the game can't use ({type(error).__name__}: {error}). Is there a return missing?"
    return f"{where}{type(error).__name__}: {error}"


class Machine:
    """Runs one game. problem is the line to show, or "" if everything is fine."""

    def __init__(self, game: Game) -> None:
        self.game = game
        self.problems = {}      # what we were doing -> the line about it
        self.last_scene = Scene(game.width, game.height)
        if signal.getsignal(signal.SIGINT) == signal.SIG_IGN:      # a program in the background ignores Ctrl+C, but _try needs it
            signal.signal(signal.SIGINT, signal.default_int_handler)

    @property
    def problem(self) -> str:
        return next(iter(self.problems.values()), "")

    def _try(self, doing: str, action: Callable, *values: object) -> str | None:
        """Call a part of the game. An endless loop is interrupted, as if somebody pressed Ctrl+C."""
        import _thread
        fired, lock, done = [], threading.Lock(), []

        def stop() -> None:
            with lock:
                if not done:
                    fired.append(True)
                    _thread.interrupt_main()

        clock = threading.Timer(TOO_LONG, stop)
        clock.daemon = True
        clock.start()
        try:
            try:
                result = action(*values)
            finally:
                with lock:
                    done.append(True)
                clock.cancel()
            self.problems.pop(doing, None)
            return result
        except KeyboardInterrupt as err:
            if not fired:
                raise               # a real Ctrl+C: stop the program
            self._note(doing, TooLong().with_traceback(err.__traceback__))
        except Exception as err:    # whatever the learner's function did
            self._note(doing, err)
        return None

    def _note(self, doing: str, error: BaseException) -> None:
        line = explain(error)
        if self.problems.get(doing) != line:
            print(line)
        self.problems[doing] = line

    def key(self, name: str) -> None: self._try("key", self.game.key, name)
    def key_up(self, name: str) -> None: self._try("key_up", self.game.key_up, name)
    def click(self, x: int, y: int, button: str = "left") -> None: self._try("click", self.game.click, x, y, button)
    def tick(self, seconds: float) -> None: self._try("tick", self.game.tick, seconds)

    def picture(self) -> Scene:
        scene = Scene(self.game.width, self.game.height)
        self._try("draw", self.game.draw, scene)
        self.last_scene = scene     # if something went wrong halfway, it's the half that was drawn
        return scene

    def status(self) -> str:
        return self._try("status", self.game.status) or ""


# ---------------------------------------------------------------- the window
def run(game: Game) -> None:
    """Open a window, and play until it's closed."""
    try:
        import tkinter as tk
    except ImportError:
        sys.exit("This game needs tkinter, and it isn't here. On Linux: sudo apt install python3-tk. On Windows it's a part of Python: "
                 "run the Python installer again, choose Modify, and tick 'tcl/tk and IDLE'.")
    try:
        root = tk.Tk()
    except tk.TclError as err:
        sys.exit(f"The window can't open here ({err}). A game needs a computer with a screen.")
    machine = Machine(game)
    root.title(game.title)
    root.resizable(False, False)
    canvas = tk.Canvas(root, width=game.width, height=game.height, highlightthickness=0, background=DARK)
    canvas.pack()
    status = tk.Label(root, font=("Segoe UI", 12, "bold"))
    status.pack(fill="x")
    tk.Label(root, text=game.help, font=("Segoe UI", 10), wraplength=game.width).pack(fill="x")
    problem = tk.Label(root, font=("Segoe UI", 11), fg="#b3400e", wraplength=game.width)
    problem.pack(fill="x")

    def show() -> None:
        scene = machine.picture()
        canvas.delete("all")
        for kind, *v in scene.shapes:
            if kind == "rect":
                canvas.create_rectangle(v[0], v[1], v[0] + v[2], v[1] + v[3], fill=v[4], outline=v[5])
            elif kind == "circle":
                canvas.create_oval(v[0] - v[2], v[1] - v[2], v[0] + v[2], v[1] + v[2], fill=v[3], outline=v[4])
            elif kind == "line":
                canvas.create_line(v[0], v[1], v[2], v[3], fill=v[4], width=v[5], capstyle="round")
            else:       # a minus: the size is in pixels, and not in points, so it looks the same on every screen
                canvas.create_text(v[0], v[1], text=v[2], fill=v[4], font=("Segoe UI", -int(v[3])))
        status.config(text=machine.status())
        problem.config(text=machine.problem)

    def then_show(action: Callable[["tkinter.Event"], None]) -> Callable[["tkinter.Event"], None]:
        def handler(event: "tkinter.Event") -> None:
            action(event)
            show()
        return handler

    def key_name(event: "tkinter.Event") -> str:
        return KEYS.get(event.keysym, event.keysym.lower())

    held = {}       # Linux sends "up, down, up, down" while a key is held. So a key only counts as up if no down follows at once

    def down(event: "tkinter.Event") -> None:
        name = key_name(event)
        if name in held:
            root.after_cancel(held.pop(name))
        machine.key(name)

    def up(event: "tkinter.Event") -> None:
        name = key_name(event)
        if name not in held:
            held[name] = root.after(30, lambda: (held.pop(name, None), machine.key_up(name)))

    root.bind("<KeyPress>", then_show(down))
    root.bind("<KeyRelease>", up)
    for number, button in ((1, "left"), (2, "right"), (3, "right")):    # on a Mac, the right button is number 2
        canvas.bind(f"<Button-{number}>", then_show(lambda event, button=button: machine.click(event.x, event.y, button)))

    last = time.perf_counter()

    def tick() -> None:
        nonlocal last
        now = time.perf_counter()
        machine.tick(min(now - last, 0.1))      # never more than a tenth of a second, also if the computer was busy
        last = now
        show()
        root.after(game.tick_ms, tick)

    show()
    if game.tick_ms:
        root.after(game.tick_ms, tick)
    root.mainloop()


# ---------------------------------------------------------------- for the tests: a game without a window
def load_game(folder: Path, rules: Path | None = None) -> ModuleType:
    """The game of one lesson. rules: the folder with the learner's functions, if it isn't the same one."""
    folder, rules = Path(folder).resolve(), Path(rules or folder).resolve()
    here = Path(__file__).resolve().parent
    before, path = set(sys.modules), list(sys.path)
    sys.path[:0] = [str(rules), str(here)]
    try:
        spec = importlib.util.spec_from_file_location("play_" + folder.name, folder / "play.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path[:] = path
        for name in set(sys.modules) - before - {"arcade"}:     # so that the next one gets its own files, and not these
            file = str(getattr(sys.modules[name], "__file__", ""))
            if "trackL" in file or Path(file).parent == rules:
                del sys.modules[name]


if __name__ == "__main__":
    print("This is the workbench. To play, go into the folder of a lesson, for example L1_tic_tac_toe, and run:  py play.py")
