# The Number Guessing Game
# Goal: Practice while loops and the random library.
# The Task: Have the computer "pick" a random number between 1 and 10. Ask the user to guess it. Keep asking until they get it right.
# Key Concept: Importing modules (import random) and loop control.

import random

number_to_guess = random.randint(1, 10)

user = int(input("Guess a number between 1 and 10: "))

while user != number_to_guess:
    print("Wrong guess! Try again.")
    
    user = int(input("Guess a number between 1 and 10: "))

    if user < number_to_guess:
        print("Too Low! Please Try Again.")
    elif user > number_to_guess:
        print("Too High! Please Try Again.")

print(f"Congratulations! You guessed the number {number_to_guess} correctly!")
