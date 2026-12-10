import random


def display_word(secret_word: str, right_letters: list[str]) -> str:
    return " ".join(letter if letter in right_letters else "_" for letter in secret_word)


def play_game() -> None:
    words = ["Java", "Python", "React", "TypeScript", "JavaScript"]
    original_word = random.choice(words).strip()
    secret_word = original_word.lower()

    right_letters: list[str] = []
    wrong_letters: list[str] = []
    max_wrong = 6

    print("=== HangGame (Python CLI) ===")

    while len(wrong_letters) < max_wrong:
        print("\nWord:", display_word(secret_word, right_letters))
        print("Right letters:", " ".join(right_letters) if right_letters else "(none)")
        print(
            f"Wrong letters ({len(wrong_letters)}/{max_wrong}):",
            " ".join(wrong_letters) if wrong_letters else "(none)",
        )

        guess = input("Enter a single letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabetic letter.")
            continue

        if guess in right_letters or guess in wrong_letters:
            print("You've already guessed that letter.")
            continue

        if guess in secret_word:
            right_letters.append(guess)
            print(f"Good guess! '{guess}' is in the word.")
        else:
            wrong_letters.append(guess)
            print(f"Sorry, '{guess}' is not in the word.")

        if all(letter in right_letters for letter in secret_word):
            print("\nWord:", display_word(secret_word, right_letters))
            print(f"Congratulations! You won! The word was '{original_word}'.")
            return

    print("\nGame over!")
    print(f"The correct word was '{original_word}'.")


if __name__ == "__main__":
    play_game()