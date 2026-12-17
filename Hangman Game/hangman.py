
import random

# Step 1: Create a list of words
words = ["apple", "mango", "banana", "grapes", "orange"]

# Step 2: Select a random word
secret_word = random.choice(words)

# Step 3: Initialize variables
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("===== WELCOME TO HANGMAN GAME =====")
print("Guess the word one letter at a time!")
print("You have 6 incorrect attempts.")

# Step 4: Main game loop
while incorrect_guesses < max_attempts:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"

    print("\nWord:", display_word)
    print("Incorrect guesses:", incorrect_guesses)

    # Step 5: Check winning condition
    if "_" not in display_word:
        print("\nCongratulations! You won!")
        break

    # Step 6: Take user input
    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet.")
        continue

    # Step 7: Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    # Step 8: Check correct or incorrect guess
    if guess in secret_word:
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")

# Step 9: Display final result
if incorrect_guesses == max_attempts:
    print("\nGAME OVER!")
    print("The correct word was:", secret_word)
