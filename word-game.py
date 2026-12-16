import random
import string

WORDSLIST = [
    "galaxy",
    "lantern",
    "compass",
    "whisper",
    "horizon",
    "velvet",
    "monsoon",
    "cactus",
]


def get_visible_indices(secret_word: str) -> set[int]:
    word_length = len(secret_word)
    visible_letter_count = word_length // 3 + 1
    return set(random.sample(range(word_length), visible_letter_count))


def print_secret_word(
    secret_word: str,
    visible_indices: set[int],
    guessed_letters: set[str],
) -> None:
    word_parts = []
    for index, character in enumerate(secret_word):
        if index in visible_indices or character in guessed_letters:
            word_parts.append(character.upper())
        else:
            word_parts.append("_")
    print(" ".join(word_parts))


def guess_the_letter(guessed_letters: set[str], revealed_letters: set[str]) -> str:
    while True:
        entered_letter = input("Guess the missing letter: ").strip().lower()
        if entered_letter not in string.ascii_lowercase:
            print("Enter an alphabet letter (A-Z).")
        elif entered_letter in guessed_letters or entered_letter in revealed_letters:
            print("Letter already revealed or guessed. Pick another one.")
        else:
            return entered_letter


def is_word_correct(secret_word: str) -> bool:
    visible_indices = get_visible_indices(secret_word)
    revealed_letters = {secret_word[i] for i in visible_indices}
    guessed_letters: set[str] = set()

    incorrect_guesses = 0
    max_incorrect_guesses = 3

    while incorrect_guesses < max_incorrect_guesses:
        chances_left = max_incorrect_guesses - incorrect_guesses
        print_secret_word(secret_word, visible_indices, guessed_letters)
        print(f"{chances_left}/{max_incorrect_guesses} chances left")

        for index, character in enumerate(secret_word):
            if index not in visible_indices and character not in guessed_letters:
                break
        else:
            print(f"Solved! The word is '{secret_word.upper()}'.")
            return True

        new_guess = guess_the_letter(guessed_letters, revealed_letters)
        guessed_letters.add(new_guess)

        if new_guess in secret_word:
            print(f"Great! '{new_guess.upper()}' appears in the word.")
        else:
            incorrect_guesses += 1
            print(f"No, '{new_guess.upper()}' doesn't appear in the word.")

    print(f"Out of chances! The word was '{secret_word.upper()}'.")
    return False


def play_game() -> None:
    words = WORDSLIST.copy()
    random.shuffle(words)
    score = 0

    for idx, word in enumerate(words):
        if is_word_correct(word):
            score += 1

        if idx < len(words) - 1:
            entered_input = input("Continue to next word? (y/n): ").strip().lower()
            if entered_input in ("y", "yes"):
                continue
            elif entered_input in ("n", "no"):
                break
            else:
                print("Invalid response, exiting.")
                break

    print(f"\nFinal score: {score} word(s) solved.")


def main() -> None:
    play_game()


if __name__ == "__main__":
    main()