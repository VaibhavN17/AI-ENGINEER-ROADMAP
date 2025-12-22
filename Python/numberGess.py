print("Number Guessing Game")
import random
number_to_guess = random.randint(1, 100)
attempts = 0
while True:
    guess = input("Enter your guess (between 1 and 100): ")
    attempts += 1
    if int(guess) < number_to_guess:
        print("Too low! Try again.")
    elif int(guess) > number_to_guess:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the number {number_to_guess} in {attempts} attempts.")
        break