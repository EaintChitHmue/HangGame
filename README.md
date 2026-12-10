##HangGame
A command-line word-guessing game built in Python where players guess programming words one letter at a time.

##Overview
Converted from a browser-based HTML/JavaScript prototype into a standalone Python CLI game, HangGame picks a random programming term and challenges the player to reveal every letter before running out of allowed mistakes.

##Features
-Random Word Selection: Chooses a word from Java, Python, React, TypeScript, and JavaScript.
-Live Board Display: Shows revealed letters and underscores (_) for remaining hidden letters, alongside tracked right and wrong guesses.
-Input Validation: Rejects empty inputs, multiple characters, non-letter characters, and duplicate guesses without penalizing the player.
-Score & Replay Support: Tracks wins across rounds and lets you play again right in the terminal.

##Requirements
-Python 3.9+ (uses only the standard library random module; no external dependencies required)

##Project Structure
hanggame/
├── hangman.py
└── README.md

How to Run
1. Open a terminal or command prompt inside the hanggame folder.
2. Run the game:
python HangGame.py
3. Type a single letter (a–z) and press Enter for each turn.

How to Play
• Each round gives you up to 6 wrong guesses.
• Letters are case-insensitive (p and P count as the same guess).
• Reveal every letter before hitting 6 wrong guesses to win the round.
• Enter y when asked to play another round, or anything else to quit.