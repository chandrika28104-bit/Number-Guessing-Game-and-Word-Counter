
import random
import string
from collections import Counter

# Number Guessing Game
def guessing_game():

    print("\n--- NUMBER GUESSING GAME ---")

    best_score = 0

    while True:

        secret_number = random.randint(1, 100)
        attempts = 0
        max_attempts = 10
        score = 100

        print("\nGuess a number between 1 and 100")
        print("You have 10 attempts.")

        while attempts < max_attempts:

            try:
                guess = int(input("Enter your guess: "))
            except ValueError:
                print("Please enter a valid whole number.")
                continue

            if guess < 1 or guess > 100:
                print("Enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret_number:
                print("Congratulations! Correct guess!")
                break

            elif guess > secret_number:
                print("Too high!")

            else:
                print("Too low!")

            score -= 10

        if attempts == max_attempts and guess != secret_number:
            print("\nGame Over!")
            print("The correct number was:", secret_number)

        if guess == secret_number:
            print("Your score:", score)
            if score > best_score:
                best_score = score

        else:
            print("Your score: 0")

        print("Attempts used:", attempts)
        print("Best score:", best_score)

        again = input("Play again? (yes/no): ").lower()

        if again != "yes":
            break

# Word Counter
def count_words():

    print("\n--- WORD COUNTER ---")

    filename = input("Enter text file name: ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("File not found:", filename)
        return

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = text.split()

    word_count = Counter(words)

    print("\nTotal words:", sum(word_count.values()))
    print("Unique words:", len(word_count))

    print("\nMost common words:")

    for word, count in word_count.most_common(10):
        print(f"{word:<15}{count:>5}")

# Main Menu
while True:

    print("\n===== MAIN MENU =====")
    print("1. Play Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        guessing_game()

    elif choice == "2":
        count_words()

    elif choice == "3":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice. Please try again.")