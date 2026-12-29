"""6g: SNAKE, the game logic. (play_snake.py, the window, is GIVEN: run it once your logic works.)

Why these data structures?
  * body: a deque of (x, y) tuples, head FIRST. Each step adds a new head (appendleft) and drops the
    tail (pop). Both are O(1) on a deque. On a Python list, inserting at the front is O(n).
  * occupied: a set of the same cells, so "did I hit myself?" is O(1) instead of scanning the body.
Keep the two in sync!

Rules (the grader compares your game with the reference, step by step, so follow them exactly):
  * The board is width x height; x grows to the right, y grows DOWN. (0, 0) is the top-left.
  * Start: length 3, head at (width//2, height//2), body extending to the LEFT, moving "right".
  * turn(d): change direction for the next step. Ignore unknown directions and direct reversals
    (can't go "left" while moving "right").
  * step():
      1. If game_over, do nothing.
      2. new_head = head moved one cell in the current direction.
      3. eating = (new_head == food).
      4. It's a crash if new_head is off the board, or is in `occupied`. EXCEPTION: when NOT eating,
         moving into the cell the tail is leaving this step is fine.
         On a crash: set game_over = True and do NOT move the snake.
      5. Otherwise move: add new_head at the front; if not eating, remove the tail.
         If eating: score += 1 and place new food.
  * Food: place_food() picks  self.rng.choice(free)  where free = SORTED list of all cells not in the snake.
    If there are no free cells you've won: set food = None and game_over = True.
"""
import random
from collections import deque

DIRECTIONS = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
OPPOSITE = {"up": "down", "down": "up", "left": "right", "right": "left"}


class SnakeGame:
    def __init__(self, width: int = 20, height: int = 15, seed: int | None = None) -> None:
        self.width, self.height = width, height
        self.rng = random.Random(seed)
        cx, cy = width // 2, height // 2
        self.body = deque([(cx, cy), (cx - 1, cy), (cx - 2, cy)])
        self.occupied = set(self.body)
        self.direction = "right"
        self.score = 0
        self.game_over = False
        self.food: tuple[int, int] | None = None
        self.place_food()

    @property
    def head(self) -> tuple[int, int]:
        return self.body[0]

    def place_food(self) -> None:
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def turn(self, direction: str) -> None:
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def step(self) -> None:
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")
