# asks us to guess the number b/w a certain range
# if our guess is above or below that value, it says too high or too low
# once the number is guessed correctly, it says we guessed the number

import random

num = random.randint(1,100)

i = 0
while True:
    try:
        guess = int(input("Please guess a number from 1 to 100!"))
        if guess > num:
            print("Too high!")
            i += 1
        elif guess < num:
            print("Too low!")
            i += 1
        elif guess == num:
            print("Congratulations! You have guessed the number!")
            print(f"You guessed the number after {i} attempts!")
            break
    except ValueError:
        print("Please enter a valid number!")
