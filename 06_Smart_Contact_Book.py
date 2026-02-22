while True:

    print("1. Add contact")
    print("2. All contacts")
    print("3. Delete contact")
    print("4. search contact")
    print("5. Exit")

    choice = int(input("Enter your choice : "))

    if choice == 1:
        print("Add contact")
        name = input("Enter name: ")
        number = int(input("Enter number: "))
        with open("contacts.txt", "a") as file:
            file.write(name + " " + number + "\n")

    elif choice == 2:
        print("All contacts")
        with open("contacts.txt", "r") as file:
            data = file.read()
        print(data)

    elif choice == 3:
        print("Delete contact")
    elif choice == 4:
        print("search contact")
    elif choice == 5:
        print("Exit menu")
        break
    else:
        print("Invalid choice")