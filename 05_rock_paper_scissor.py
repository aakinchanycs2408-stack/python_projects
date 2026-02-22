import random
    
user_score = 0
computer_score = 0
tie_matches = 0

print("rock , paper , scissors , exit")
while True:
    user = input("Enter your choice :").lower()
    
    if user == "exit":
        print("Game Over !")
        break

    choices = ["rock","paper","scissors"]
    computer = random.choice(choices)

    if user == computer:
        print("tie match")
        tie_matches += 1
    elif (user == "rock" and computer == "paper") or \
        (user == "scissors" and computer == "rock") or \
        (user == "paper" and computer == "scissors"):
        print("computer wins !")
        computer_score += 1
    elif (user == "paper" and computer == "rock") or \
        (user == "rock" and computer == "scissors") or \
        (user == "scissors" and computer == "paper"):
        print("user wins !")
        user_score +=1
    else:
        print("invalid input")

print("Score → You:", user_score, "| Computer:", computer_score ,"| tie matches :",tie_matches)

