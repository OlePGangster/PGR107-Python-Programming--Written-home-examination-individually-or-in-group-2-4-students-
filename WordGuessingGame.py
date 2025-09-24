# Wordle 2000: A simple word‐guessing game.
# You have a secret word to guess, and a number of lives (hearts)
# equal to the word’s length. Guess letters one at a time before you run out

import os
import random
import string
import sys

class Wordle2000:
    # A heart for each life you still have, empty heart for each miss
    FULL_HEART  = '♥ '
    EMPTY_HEART = '♡ '

    def __init__(self, word_list_path):
        """
        Remember the path you gave, in this case "words.txt".
        Load the list of words into memory.
        Pick your first secret word and reset lives/guesses.
        """
        self.word_list_path = word_list_path
        self._load_word_bank()
        self._reset_game()

    def _load_word_bank(self):
        """
        Open the file at word_list_path.
        Read every non-blank line into self.word_bank.
        If the file is missing or empty, print an error and exit.
        """
        try:
            with open(self.word_list_path, 'r') as f:
                # strip() gets rid of whitespace; skip blank lines
                self.word_bank = [w.strip() for w in f if w.strip()]
            if not self.word_bank:
                print(f"Error: your word list '{self.word_list_path}' is empty.")
                sys.exit(1)
        except FileNotFoundError:
            print(f"Error: file not found – {self.word_list_path}")
            sys.exit(1)

    def _reset_game(self):
        """
        Pick a new random word from the list.
        Start with zero wrong guesses.
        Set max_misses to the length of the chosen word (that’s how many lives/hearts you get).
        """
        self.secret_word     = random.choice(self.word_bank).upper()
        self.guessed_letters = set()
        self.misses          = 0
        self.max_misses      = len(self.secret_word)

    def _clear_screen(self):
        """Erase the terminal window so each turn looks freshh."""
        os.system('cls' if os.name == 'nt' else 'clear')

    def _show_board(self):
        """
        Draw the current game state:
          - Title with a line for separation
          - Hearts showing Health Points (HP) left and HP lost (Guesses remaining and used)
          - The word with underscores for hidden letters (like in Hangman)
          - Letters you’ve already guessed
        """
        self._clear_screen()

        # Title of the Word Guessing Game
        print("WORDLE 2000 | HANGMAN meets WORDLE".center(60))
        print("=" * 60)

        # HP-bar: full hearts then empty hearts
        full  = self.FULL_HEART * (self.max_misses - self.misses)
        empty = self.EMPTY_HEART * self.misses
        print(f"HP: {full}{empty}".center(60))

        # Show the word progress, letter by letter
        blanks = ' '.join(
            ch if ch in self.guessed_letters else '_'
            for ch in self.secret_word
        )
        print(f"\n[ {blanks} ]".center(60))

        # Show guessed letters so far (or “none yet”)
        tried = ' '.join(sorted(self.guessed_letters)) or '(none yet)'
        print(f"\nGuessed letters: {tried}".center(60))
        print("=" * 60)

    def play(self):
        """
        Repeat until the user wins or loses:
          1) Show the board
          2) Ask for one letter
          3) Validate input (must be A–Z, one character)
          4) Check for repeats
          5) Record the guess, update misses if wrong
          6) Check for win/loss and break out
        """
        while True:
            self._show_board()

            # Get user input
            guess = input("\nEnter a letter: ").strip().upper()

            # Needs to be exactly one A–Z letter
            if len(guess) != 1 or guess not in string.ascii_uppercase:
                print("\n  Please enter exactly one A–Z letter.")
                input("Press Enter to continue…")
                continue

            # No repeats allowed
            if guess in self.guessed_letters:
                print(f"\n You already tried '{guess}'.")
                input("Press Enter to continue…")
                continue

            # Record it
            self.guessed_letters.add(guess)
            if guess in self.secret_word:
                print(f"\n  '{guess}' is in the word!")
            else:
                self.misses += 1
                print(f"\n  '{guess}' is not there.")

            input("Press Enter to continue…")

            # Win: every letter is uncovered, the game is won
            if all(ch in self.guessed_letters for ch in self.secret_word):
                self._show_board()
                print(f"\n  You figured out the word “{self.secret_word.lower()}”! Congratulations!\n")
                break

            # Loss: ran out of hearts
            if self.misses >= self.max_misses:
                self._show_board()
                print(f"\n  Game over! The word was “{self.secret_word.lower()}”.\n")
                break

if __name__ == "__main__":
    # Ask for the word list file path.
    # Create the game object.
    # Loop: play once, then ask the user to “Play again?”
    path = input("Path to your word list file: ").strip()
    game = Wordle2000(path)
    while True:
        game.play()
        again = input("Play again? (Y/N): ").strip().lower()
        if again == 'y':
            game._reset_game()
        else:
            print("\nThanks for playing Wordle 2000!\n")
            break
