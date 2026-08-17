# Number Guessing Game

A complete Python number-guessing game with difficulty levels, hints,
attempt tracking, and a running scoreboard across multiple rounds.

## Features

- Three difficulty levels (Easy / Medium / Hard), each with its own
  range and attempt limit
- Optional hints (parity + which half of the range the number is in)
- Tracks attempts remaining and validates guesses are in range
- Session scoreboard: games played, games won, average & best attempts
- Game logic is fully separated from I/O (`game/core.py`), so it's
  easy to test and easy to reuse behind a GUI or web frontend later
- Fully unit tested with a deterministic fake RNG (no flaky tests)
- Zero external dependencies

## Project Structure

```
number_guessing_game/
├── main.py                  # CLI entry point
├── requirements.txt
├── game/
│   ├── __init__.py
│   └── core.py               # GuessingGame, Difficulty, ScoreBoard
└── tests/
    └── test_core.py
```

## Getting Started

```bash
cd number_guessing_game
python main.py
```

Example session:

```
Choose a difficulty:
  1. Easy  (range 1-50, 10 attempts)
  2. Medium  (range 1-100, 7 attempts)
  3. Hard  (range 1-500, 6 attempts)
Enter 1, 2, or 3: 1

I'm thinking of a number between 1 and 50. You have 10 attempts.
Guess a number between 1 and 50 (or 'hint'): 25
  Too high! Attempts left: 9
Guess a number between 1 and 50 (or 'hint'): hint
  Hint: The number is odd and in the lower half of the range.
Guess a number between 1 and 50 (or 'hint'): 12
  Correct! The number was 12. You got it in 3 attempts.

--- Scoreboard ---
Games played: 1
Games won:    1
Avg attempts (wins): 3.0
Best round: 3 attempts
------------------

Play again? (y/n):
```

Type `hint` at any guess prompt for a clue about the number.

## Running Tests

```bash
python -m unittest discover tests
```

## How It Works

- `Difficulty` (an `Enum`) defines the number range and max attempts
  for Easy / Medium / Hard.
- `GuessingGame` picks a secret number and exposes a `guess(value)`
  method returning a `GuessResult` (`TOO_LOW`, `TOO_HIGH`, `CORRECT`,
  `OUT_OF_RANGE`, or `GAME_OVER`).
- `ScoreBoard` aggregates stats (`record()`) across however many
  rounds you play in a session.
- `main.py` is a thin CLI wrapper that loops: choose difficulty →
  play a round → update scoreboard → ask to play again.

## Extending It

Some natural next steps if you want to build on this:
- Add a GUI with `tkinter` (the core logic already supports this —
  just call `GuessingGame`/`ScoreBoard` from a different frontend)
- Add a "computer guesses your number" reversed mode using binary search
- Persist the scoreboard to a JSON file between runs (see the chatbot
  project's `memory.py` for a pattern you could reuse)
- Add a timer / speed-run mode
