
import random

# Number Guessing Game
def number_guessing_game():

    print("\n--- Number Guessing Game ---")

    number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Guess a number between 1 and 100: "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("Enter a number between 1 and 100.")

            elif guess < number:
                print("Too low! Try again.")

            elif guess > number:
                print("Too high! Try again.")

            else:
                print("Congratulations! You guessed correctly.")
                print("Attempts:", attempts)
                break

        except ValueError:
            print("Invalid input! Enter a number.")


# Word Counter
def word_counter():

    print("\n--- Word Counter ---")

    filename = input("Enter file name: ")

    try:
        with open(filename, "r") as file:
            content = file.read()

            words = content.split()
            characters = len(content)
            lines = len(content.splitlines())

            print("\nTotal words:", len(words))
            print("Total characters:", characters)
            print("Total lines:", lines)

    except FileNotFoundError:
        print("File not found!")


# Main Menu
while True:

    print("\n===== PROJECT 02 =====")
    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        number_guessing_game()

    elif choice == "2":
        word_counter()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")
