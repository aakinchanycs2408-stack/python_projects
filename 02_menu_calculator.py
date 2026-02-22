def get_number():
    while True:
        try:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            return a,b
        except:
            print("Invalid input. Please enter numbers only.")
     
while True:
    print("1. Addition")
    print("2. Substraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = int(input("Enter your choice : "))

    if choice == 1:
        print("Addition selected")
        a,b = get_number()
        print("Result",a + b)
    elif choice == 2:
        print("Subtraction selected")
        a,b = get_number()
        print("Result",a - b)
    elif choice == 3:
        print("Multiplication selected")
        a,b = get_number()
        print("Result",a * b)
    elif choice == 4:
        print("Division selected")
        a,b = get_number()
        if b == 0 :
            print("Cannot divide by zero")
        else:
            print("Result",a / b)
    elif choice == 5:
            break
    else:
        print("Invalid choice")
         


