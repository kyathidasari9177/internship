import random
secret_number=random.randint(1,100)
attempts=0
guess=0
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
while True:
    guess=int(input("enter your guess:"))
    attempts=attempts+1
    if guess<secret_number:
        print("Too low! Try again.")
    elif guess>secret_number:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the number {secret_number} in {attempts} attempts.")
        break

