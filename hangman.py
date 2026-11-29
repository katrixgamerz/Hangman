import random

def hangman():
    words = ["python", "computer", "programming", "developer", "keyboard"]
    word = random.choice(words)
    guessed_letters = []
    attempts = 6

    print("🎮 Welcome to Hangman!")
    print("_ " * len(word))

    while attempts > 0:
        guess = input("\nEnter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("🔁 You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("✅ Correct guess!")
        else:
            attempts -= 1
            print(f"❌ Wrong guess! Attempts left: {attempts}")

        # Display current progress
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\n" + display_word)

        if all(letter in guessed_letters for letter in word):
            print("\n🎉 You won! The word was:", word)
            return

    print("\n💀 You lost! The word was:", word)

# Run the game
hangman()
