password = input("Enter your password: ")

if password == "":
    print("Password cannot be empty.")

elif len(password) < 8:
    print("Password must be at least 8 characters long.")

elif password.isalpha():
    print("Password must contain at least one number or symbol.")

elif password.isdigit():
    print("Password must contain letters and symbols.")

else:
    print("Strong Password")