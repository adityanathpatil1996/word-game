# Guess the Word

A simple command-line word guessing game built with Python. The player is given a partially revealed word and must guess the missing letters within a limited number of incorrect guesses.

## Features

- Randomly selects words from a predefined word list.
- Shuffles the word list to provide a different playing order each time.
- Automatically reveals some letters at the beginning of each round.
- Displays hidden letters as underscores (`_`).
- Allows players to guess one letter at a time.
- Prevents duplicate guesses and guessing already revealed letters.
- Allows up to 3 incorrect guesses per word.
- Tracks the total number of successfully solved words.
- Gives players the option to continue or exit between rounds.
- Displays the final score when the game ends.

## Technologies Used

- Python 3
- `random` module
- `string` module

## Project Structure

```text
guess-the-word/
│
└── main.py
```

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/adityanathpatil1996/word-game.git
```

### 2. Navigate to the Project Directory

```bash
cd guess-the-word
```

### 3. Run the Application

```bash
python main.py
```

## How to Play

1. The game randomly selects a word from the predefined word list.
2. Some letters are automatically revealed at the beginning of each round.
3. The remaining letters are displayed as underscores (`_`).
4. Enter one alphabet letter (A-Z) to guess a missing letter.
5. Correct guesses reveal the corresponding letters throughout the word.
6. Incorrect guesses reduce your available chances.
7. You have a maximum of 3 incorrect guesses per word.
8. Successfully reveal all the letters to solve the word.
9. After each round, choose whether to continue to the next word or exit.
10. Your final score displays the total number of words solved.

## Input Validation

- Only alphabet letters (A-Z) are accepted.
- Empty inputs and invalid characters are rejected.
- Previously guessed letters cannot be entered again.
- Letters already revealed at the beginning of a round cannot be guessed again.
- Invalid responses when deciding whether to continue will exit the game.

## Scoring

- Each successfully solved word adds 1 point to the score.
- Unsolved words do not contribute to the score.
- The final score is displayed when the game ends.

## Future Improvements

- Allow players to choose difficulty levels.
- Add more words and word categories.
- Introduce a hint system.
- Allow players to customize the number of incorrect guesses.

## License

This project is open-source and available under the [MIT License](LICENSE).
