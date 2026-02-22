import random

number = random.randint(1,100)
print("bot is selected a number ")

guess = 0
attemps = 0

while (guess != number):
    guess = int(input("Guess the number : "))
    attemps += 1

    if (guess > number):
        print("your number is too high")
    elif (guess < number):
        print("your number is too low")
    else :
        print("you guess the right number")
        print("attemps",attemps)
    