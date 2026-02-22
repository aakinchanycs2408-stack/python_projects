password = input("Enter your password :")

has_number = False
has_uppercase = False
has_specialcase = False

if len(password) >= 8:
    print("length ✅")
else:
    print("length ❌")


for char in password:
    if char.isdigit():
        has_number = True

    if char.isupper():
        has_uppercase = True

    if char in "!@#$%^&*":
        has_specialcase = True

if has_number:
    print("number ✅")
else:
    print("number ❌")

if has_uppercase:
    print("uppercase ✅")
else:
    print("uppercase ❌")

if has_specialcase:
    print("special character ✅")
else:
    print("special character ❌")


if len(password) >= 8 and has_number and has_uppercase and has_specialcase:
    print("Strong password")
else:
    print("Weak password")

        



    