number = int(input(" Guess the secret number: "))
number2 = 7
while number != number2:
    if number > number2:
        print("Too high! Try again.")
    if number < number2:
        print("Too low! Try again.")
    number = int(input("Guess the secret number: "))
print("Congratulations! You've guessed it.")