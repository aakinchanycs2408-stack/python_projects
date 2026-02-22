import random

while True:
    choice = input("roll a dice ? (y/n) : ").lower()
    if choice == "y":
        die_1 = random.randint(1,6)
        die_2 = random.randint(1,6)
        print(f'({die_1} , {die_2})')
    elif choice == "n":
        print("thank you")
        break
    else:
        print("invalid choice")



