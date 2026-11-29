# Number guessing game.

import random
number = random.randint (1,10)

while True:
    guess = int(input("Guess a number between 1 to 10:"))
    if guess == number:
        print("You won!")
        break
    else:
        print("Try again!")