#Task: Guessing Game
import random

def number_guesser():
    print("Welcome to the Number Guesser Game!")

    try:
        # Get the range from the user
        lower = int(input("Enter the lower bound of the range: "))
        upper = int(input("Enter the upper bound of the range: "))

        if lower >= upper:
            print("Invalid range. Lower bound must be less than upper bound.")
            return

        # Generate a random number within the specified range
        secret_number = random.randint(lower, upper)
        attempts = 0

        print(f"I'm thinking of a number between {lower} and {upper}.")

        while True:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < lower or guess > upper:
                print(f"Please enter a number within the range {lower}-{upper}.")
            elif guess < secret_number:
                print("Too low. Try again.")
            elif guess > secret_number:
                print("Too high. Try again.")
            else:
                print(f"Congratulations! You guessed the number in {attempts} attempts.")
                break

    except ValueError:
        print("Invalid input. Please enter integer values only.")

# Run the game
number_guesser()
