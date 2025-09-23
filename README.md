🔢 Guess the Number in Python
A simple, classic command-line guessing game.

Core Logic Explained
This script uses a straightforward approach to create the game:

Generate a Secret Number: At the start, random.randint(1, 20) picks a secret number.

Game Loop: A while True loop keeps the game running until the correct number is guessed.

Handle User Input: Inside the loop, input() captures the player's guess. A try-except block ensures the input is a valid integer, preventing crashes from non-numeric entries.

Compare and Guide: Simple if/elif/else statements compare the guess to the secret number and print "Too high!" or "Too low!" to guide the player.

Winning Condition: When the guess matches the secret number, a success message is printed, and the break statement exits the loop, ending the game.

That's it! A fun little exercise in handling loops and user input in Python.
