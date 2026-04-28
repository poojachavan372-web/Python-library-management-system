from admin import Admin

ch = 0

while ch != '2':

    print("""
1. Login
2. Exit
""")

    ch = input("Enter choice:")

    if ch == '1':

        uname = input("Enter username:")
        passw = input("Enter password:")

        if uname == "admin" and passw == "1234":

            print("Login successful")
            a = Admin()

        else:
            print("Invalid credentials")

    elif ch == '2':
        print("Thank you!")

    else:
        print("Invalid choice")