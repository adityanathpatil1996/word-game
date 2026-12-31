# Word Guessing Game

A lightweight, command-line word guessing game built with Python's standard library. Players deduce hidden words letter by letter using randomly revealed starting hints before running out of chances.

## Features

- **Randomized Word Order**: Shuffles the built-in word list each session so every playthrough is unique.
- **Dynamic Hint Generation**: Automatically reveals a subset of characters (`length // 3 + 1`) at the start of each word.
- **Input Validation**: Ensures guesses are valid single alphabetical characters (A–Z) and prevents duplicate guesses or re-entering already revealed letters.
- **Session Tracking**: Tracks remaining chances per word (3 incorrect guesses allowed) and displays a final score at the end of the game.
- **Zero External Dependencies**: Uses only Python's built-in `random` and `string` modules.

## Prerequisites

- Python 3.9+ (uses built-in generic type hints like `set[int]` and `set[str]`)

## Installation

1. Clone this repository:
   ```bash
   git clone [<YOUR_REPOSITORY_URL>](https://github.com/adityanathpatil1996/word-game.git)
