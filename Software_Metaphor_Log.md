# System Metaphor Log — HangGame

## Purpose of This Document
This log records the system metaphors used throughout the **HangGame** (`hangman.py`) project. Using clear, shared metaphors helps developers, teammates, and future maintainers quickly understand how each part of the codebase behaves without having to read every line of implementation first.

---

## Component Metaphor Log

| Date | Code Component | Metaphor | Explanation & Mapping to Code | Notes / Future Evolution |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-08 | `secret_word` & `display_word()` | **Masked Answer Card** | `secret_word` holds the hidden target word in memory like a face-down answer card, while `display_word()` flips over only the guessed letters and keeps remaining positions concealed with underscores (`_`). | Can be extended to support word categories or difficulty decks without changing the masking logic. |
| 2026-12-08 | `right_letters` & `wrong_letters` | **Two-Tray Sorter** | Every validated guess is sorted into one of two separate trays: `right_letters` for hits and `wrong_letters` for misses. This keeps game progress transparent and allows instant checks for repeated guesses. | Serves as the single source of truth for both display output and duplicate detection. |
| 2026-12-08 | `max_wrong` (`6`) | **Life Counter / Mistake Allowance** | Acts like a fixed pool of `6` lives per round. Each missed letter consumes one allowance; once `wrong_letters` reaches the limit, the round ends in a loss. | Can later be paired with visual ASCII hangman stages tied to each lost life. |
| 2026-12-08 | `get_valid_guess()` | **Gatekeeper at the Door** | Stands between raw user input and the core game loop, rejecting empty strings, multi-character entries, non-alphabetic symbols, and already-guessed letters before they can affect game state. | Prevents accidental typos from unfairly costing the player a life. |
| 2026-12-08 | `play_round()` & `main()` | **Match Referee & Tournament Host** | `play_round()` acts as the referee enforcing win/loss rules for a single round, while `main()` acts as the tournament host tracking cumulative `wins / rounds` and asking whether to start another round. | Ideal location for adding win streaks, high scores, or difficulty selection. |

---

## Overall System Metaphor

> **A Word-Guessing Game Show with a Gatekeeper and Two Letter Trays:**
> HangGame operates like a structured word-guessing game show. A **Tournament Host** (`main`) runs the session and keeps the overall scoreboard, while a **Referee** (`play_round`) manages each round using a **Masked Answer Card** (`secret_word` & `display_word`). Before any guess reaches the board, a **Gatekeeper** (`get_valid_guess`) checks that the player submits a single, valid, unused letter. Validated letters are placed into a **Two-Tray Sorter** (`right_letters` and `wrong_letters`), and the player races to uncover the full card before exhausting their **Mistake Allowance** (`max_wrong = 6`).

---

## Maintenance Guidelines

- **When adding features:** Record a new entry in the table above whenever a new mechanic is introduced (e.g., hint tokens, timers, or external word files).
- **When refactoring:** Update the *Explanation & Mapping to Code* column if function responsibilities change so the metaphor stays accurate.