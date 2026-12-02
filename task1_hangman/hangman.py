"""Task 1: Hangman Game — 5 predefined words, 6 incorrect guesses, console only."""
import random

WORDS = ["python", "code", "alpha", "intern", "student"]


def play_game(word=None, max_wrong=6):
    word = (word or random.choice(WORDS)).lower()
    guessed = set()
    wrong = 0
    print("Welcome to Hangman!")
    print(f"Word has {len(word)} letters.")
    try:
        while wrong < max_wrong:
            display = " ".join(c if c in guessed else "_" for c in word)
            print(f"\n{display}  (wrong: {wrong}/{max_wrong})")
            if "_" not in display:
                print(f"You won! The word was '{word}'.")
                return True
            try:
                guess = input("Guess a letter: ").strip().lower()
            except EOFError:
                print("\nNo input received. Exiting.")
                return False
            if len(guess) != 1 or not guess.isalpha():
                print("Please enter a single letter.")
                continue
            guessed.add(guess)
            if guess not in word:
                wrong += 1
                print(f"'{guess}' is not in the word.")
    except KeyboardInterrupt:
        print("\nGame interrupted.")
        return False
    print(f"Game over! The word was '{word}'.")
    return False


def main():
    play_game()


if __name__ == "__main__":
    main()
