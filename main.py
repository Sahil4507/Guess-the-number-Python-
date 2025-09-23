# 1. Import the 'random' module, which lets us generate random numbers
import random

lower_bound = 1
upper_bound = 20
secret_number = random.randint(lower_bound, upper_bound)

print(f"Hello! I am thinking of a number between {lower_bound} and {upper_bound}.")
print("Can you guess it?")

while True:
    
    try:
        player_guess = int(input("Enter your guess: "))
    except ValueError:
       
        print("That's not a valid number! Please try again.")
        continue 

    if player_guess < secret_number:
        print("Too low! Try guessing a higher number.")
    elif player_guess > secret_number:
        print("Too high! Try guessing a lower number.")
    else:
        
        print(f"🎉 You got it! The secret number was {secret_number}. Congratulations!")
        break 