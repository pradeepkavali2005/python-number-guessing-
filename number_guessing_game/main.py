"""
main.py
Command-line interface for the Number Guessing Game.

Usage:
    python main.py
"""

from game import GuessingGame, Difficulty
from game.core import GuessResult, ScoreBoard

DIFFICULTIES = {
    "1": Difficulty.EASY,
    "2": Difficulty.MEDIUM,
    "3": Difficulty.HARD,
}


def choose_difficulty() -> Difficulty:
    print("\nChoose a difficulty:")
    for key, diff in DIFFICULTIES.items():
        print(f"  {key}. {diff.label}  (range {diff.low}-{diff.high}, "
              f"{diff.max_attempts} attempts)")
    while True:
        choice = input("Enter 1, 2, or 3: ").strip()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("Please enter 1, 2, or 3.")


def get_guess(game: GuessingGame) -> int:
    while True:
        raw = input(
            f"Guess a number between {game.difficulty.low} and "
            f"{game.difficulty.high} (or 'hint'): "
        ).strip().lower()

        if raw == "hint":
            print(f"  Hint: {game.hint()}")
            continue

        try:
            return int(raw)
        except ValueError:
            print("  That's not a valid number. Try again.")


def play_round(difficulty: Difficulty) -> GuessingGame:
    game = GuessingGame(difficulty)
    print(f"\nI'm thinking of a number between {difficulty.low} and "
          f"{difficulty.high}. You have {difficulty.max_attempts} attempts.")

    while not game.state.finished:
        value = get_guess(game)
        result = game.guess(value)

        if result == GuessResult.OUT_OF_RANGE:
            print(f"  Please guess within {difficulty.low}-{difficulty.high}.")
        elif result == GuessResult.TOO_LOW:
            print(f"  Too low! Attempts left: {game.attempts_remaining}")
        elif result == GuessResult.TOO_HIGH:
            print(f"  Too high! Attempts left: {game.attempts_remaining}")
        elif result == GuessResult.CORRECT:
            print(f"  Correct! The number was {game.secret}. "
                  f"You got it in {game.state.attempts_used} attempts.")

    if not game.state.won:
        print(f"  Out of attempts! The number was {game.secret}.")

    return game


def print_scoreboard(score: ScoreBoard):
    print("\n--- Scoreboard ---")
    print(f"Games played: {score.games_played}")
    print(f"Games won:    {score.games_won}")
    if score.average_attempts is not None:
        print(f"Avg attempts (wins): {score.average_attempts}")
        print(f"Best round: {score.best_attempts} attempts")
    print("------------------")


def main():
    print("=" * 50)
    print(" Number Guessing Game")
    print("=" * 50)

    score = ScoreBoard()

    while True:
        difficulty = choose_difficulty()
        game = play_round(difficulty)
        score.record(game.state)
        print_scoreboard(score)

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing! Goodbye.")
            break


if __name__ == "__main__":
    main()
