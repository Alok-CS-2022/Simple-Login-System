money = True
while money:
    print("=== SET UP YOUR ACCOUNT ===")
    correct_username = input("Choose your username: ")
    correct_password = input("Choose your password: ")
    
    print("\nAccount created Now log in.")
    print("=============================")
    
    input_username = input("Enter your username: ")
    input_password = input("Enter your password: ")

    if input_username == correct_username and input_password == correct_password:
        print("Login successful Welcome ")
    else:
        print("Login failed ")
    
    while True:
        status = input("Press 1 to continue or 0 to exit: ")
        if status == "1":
            break
        elif status == "0":
            print("Program ends")
            money = False
            break
        else:
            print("Invalid number entered")