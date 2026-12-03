import random

print("================================")
print("     NUMBER GUESSING GAME")
print("================================")

print("Welcome to my number guessing game!")
print("I have selected a secret number between 1 and 10.")
print("Try to guess the correct number.")

secret_number = random.randint(1, 10)

guess = 0
attempts = 0

while guess != secret_number:

    guess = int(input("\nEnter your guess: "))

    attempts += 1

    if guess < secret_number:
        print("Too low! Try a higher number.")

    elif guess > secret_number:
        print("Too high! Try a lower number.")

    else:
        print("Congratulations! You guessed correctly!")
        print(f"You got the correct number in {attempts} attempts.")

print("Thank you for playing!")