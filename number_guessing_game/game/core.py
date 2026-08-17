"""
core.py
Core logic for the Number Guessing Game - independent of any I/O,
so it's easy to test and easy to reuse in a CLI, GUI, or web frontend.
"""

import random
from dataclasses import dataclass, field
from enum import Enum


class Difficulty(Enum):
    EASY = ("Easy", 1, 50, 10)
    MEDIUM = ("Medium", 1, 100, 7)
    HARD = ("Hard", 1, 500, 6)

    def __init__(self, label, low, high, max_attempts):
        self.label = label
        self.low = low
        self.high = high
        self.max_attempts = max_attempts


class GuessResult(Enum):
    TOO_LOW = "too_low"
    TOO_HIGH = "too_high"
    CORRECT = "correct"
    OUT_OF_RANGE = "out_of_range"
    GAME_OVER = "game_over"


@dataclass
class RoundState:
    attempts_used: int = 0
    history: list = field(default_factory=list)  # list of (guess, result)
    finished: bool = False
    won: bool = False


class GuessingGame:
    """
    A single round of the number-guessing game.
    The computer picks a secret number; the player guesses it.
    """

    def __init__(self, difficulty: Difficulty = Difficulty.MEDIUM, rng=None):
        self.difficulty = difficulty
        self._rng = rng or random
        self.secret = self._rng.randint(difficulty.low, difficulty.high)
        self.state = RoundState()

    @property
    def attempts_remaining(self) -> int:
        return self.difficulty.max_attempts - self.state.attempts_used

    def guess(self, value: int) -> GuessResult:
        """Submit a guess. Returns a GuessResult and updates internal state."""
        if self.state.finished:
            return GuessResult.GAME_OVER

        if value < self.difficulty.low or value > self.difficulty.high:
            return GuessResult.OUT_OF_RANGE

        self.state.attempts_used += 1

        if value == self.secret:
            result = GuessResult.CORRECT
            self.state.finished = True
            self.state.won = True
        elif value < self.secret:
            result = GuessResult.TOO_LOW
        else:
            result = GuessResult.TOO_HIGH

        self.state.history.append((value, result))

        if not self.state.finished and self.attempts_remaining <= 0:
            self.state.finished = True
            self.state.won = False

        return result

    def hint(self) -> str:
        """A simple parity/magnitude hint about the secret number."""
        parity = "even" if self.secret % 2 == 0 else "odd"
        midpoint = (self.difficulty.low + self.difficulty.high) // 2
        half = "lower half" if self.secret <= midpoint else "upper half"
        return f"The number is {parity} and in the {half} of the range."


@dataclass
class ScoreBoard:
    """Tracks stats across multiple rounds in a session."""
    games_played: int = 0
    games_won: int = 0
    total_attempts: int = 0
    best_attempts: int = None

    def record(self, state: RoundState):
        self.games_played += 1
        if state.won:
            self.games_won += 1
            self.total_attempts += state.attempts_used
            if self.best_attempts is None or state.attempts_used < self.best_attempts:
                self.best_attempts = state.attempts_used

    @property
    def average_attempts(self):
        if self.games_won == 0:
            return None
        return round(self.total_attempts / self.games_won, 2)
