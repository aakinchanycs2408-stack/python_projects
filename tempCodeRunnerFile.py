    if user == computer:
        print("tie match")
    elif (user == "rock" and computer == "paper") or \
        (user == "scissor" and computer == "rock") or \
        (user == "paper" and computer == "scissor"):
        print("computer wins !")
        computer_score += 1
    elif (user == "paper" and computer == "rock") or \
        (user == "rock" and computer == "scissor") or \
        (user == "scissor" and computer == "paper"):
        print("user wins !")
        user_score +=1
    else:
        print("invalid input")