"""
test_core.py
Unit tests for the number guessing game core logic. Uses a fake RNG
object so results are deterministic. Run with:
    python -m unittest discover tests
"""

import sys
import os
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from game.core import GuessingGame, Difficulty, GuessResult, ScoreBoard


class FixedRNG:
    """A stand-in for `random` that always returns a fixed integer."""
    def __init__(self, fixed_value):
        self.fixed_value = fixed_value

    def randint(self, low, high):
        return self.fixed_value


class TestGuessingGame(unittest.TestCase):
    def test_correct_guess_wins(self):
        game = GuessingGame(Difficulty.EASY, rng=FixedRNG(25))
        result = game.guess(25)
        self.assertEqual(result, GuessResult.CORRECT)
        self.assertTrue(game.state.finished)
        self.assertTrue(game.state.won)

    def test_too_low_and_too_high(self):
        game = GuessingGame(Difficulty.EASY, rng=FixedRNG(25))
        self.assertEqual(game.guess(10), GuessResult.TOO_LOW)
        self.assertEqual(game.guess(40), GuessResult.TOO_HIGH)
        self.assertFalse(game.state.finished)

    def test_out_of_range(self):
        game = GuessingGame(Difficulty.EASY, rng=FixedRNG(25))
        result = game.guess(999)
        self.assertEqual(result, GuessResult.OUT_OF_RANGE)
        # out-of-range guesses shouldn't consume an attempt
        self.assertEqual(game.state.attempts_used, 0)

    def test_runs_out_of_attempts(self):
        game = GuessingGame(Difficulty.EASY, rng=FixedRNG(25))
        for wrong_guess in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]:
            game.guess(wrong_guess)
        self.assertTrue(game.state.finished)
        self.assertFalse(game.state.won)
        self.assertEqual(game.attempts_remaining, 0)

    def test_guessing_after_game_over_returns_game_over(self):
        game = GuessingGame(Difficulty.EASY, rng=FixedRNG(25))
        game.guess(25)  # wins immediately
        result = game.guess(25)
        self.assertEqual(result, GuessResult.GAME_OVER)

    def test_hint_mentions_parity_and_half(self):
        game = GuessingGame(Difficulty.EASY, rng=FixedRNG(10))
        hint = game.hint()
        self.assertIn("even", hint)
        self.assertIn("lower half", hint)

    def test_scoreboard_tracks_wins_and_average(self):
        score = ScoreBoard()

        game1 = GuessingGame(Difficulty.EASY, rng=FixedRNG(5))
        game1.guess(5)  # win in 1 attempt
        score.record(game1.state)

        game2 = GuessingGame(Difficulty.EASY, rng=FixedRNG(5))
        game2.guess(1)
        game2.guess(5)  # win in 2 attempts
        score.record(game2.state)

        self.assertEqual(score.games_played, 2)
        self.assertEqual(score.games_won, 2)
        self.assertEqual(score.average_attempts, 1.5)
        self.assertEqual(score.best_attempts, 1)

    def test_scoreboard_handles_no_wins(self):
        score = ScoreBoard()
        game = GuessingGame(Difficulty.EASY, rng=FixedRNG(25))
        for wrong_guess in range(1, 11):
            if wrong_guess == 25:
                continue
            game.guess(wrong_guess)
        score.record(game.state)
        self.assertIsNone(score.average_attempts)


if __name__ == "__main__":
    unittest.main()
