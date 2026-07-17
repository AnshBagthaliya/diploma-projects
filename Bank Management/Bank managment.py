import os
account = {}
is_logged_in = False

print("\n\t\t\t\t\t\t: Bank Management System :\t\t\t\t\t\t\n\n")
while True:
    if not is_logged_in:
        choice = input("\n\n\n1. Create Account    2. Login    3. Exit\n\n--> ")
        
        if choice == '1':
            username = input("\n\nEnter username: ")
            password = input("Enter password: ")
            if username in account:
                os.system('cls')
                print("\n\nAccount already exists!")
                
            else:
                account[username] = {'password': password, 'balance': 0}
                os.system('cls')
                print("\n\nAccount created successfully!")
                
        elif choice == '2':
            username = input("\n\nEnter username: ")
            password = input("Enter password: ")
            if username in account and account[username]['password'] == password:
                is_logged_in = True
                os.system('cls')
                print(f"\n\nWelcome, {username}!")
            else:
                os.system('cls')
                print("\n\nInvalid credentials!")
        
        elif choice == '3':
            os.system('cls')
            print("\n\nThank You !  Come Soon.")
            break
        
        else:
            os.system('cls')
            print("\n\nInvalid option, please try again.")
    
    else:
        choice = input("\n1. Check Balance    2. Deposit Money    3. Withdraw Money    4. Logout\n\n-->")
        
        if choice == '1':
            print(f"\n\nYour balance is: INR {account[username]['balance']:.2f}")
        
        elif choice == '2':
            os.system('cls')
            amount = float(input("\n\nEnter amount to deposit: "))
            if amount > 0:
                account[username]['balance'] += amount
                print(f"\n\n\nINR{amount:.2f} Deposited successfully!")
            else:
                print("\n\n\nInvalid amount!")
        
        elif choice == '3':
            os.system('cls')
            amount = float(input("\n\nEnter amount to withdraw: "))
            if 0 < amount <= account[username]['balance']:
                account[username]['balance'] -= amount
                print(f"\n\n\nINR{amount:.2f} withdrawn successfully!")
            else:
                print("\n\n\nInsufficient Funds!")
        
        elif choice == '4':
            os.system('cls')
            is_logged_in = False
            print("\n\n\nLogged out successfully!")
        
        else:
            os.system('cls')
            print("\n\n\nInvalid option, please try again.")

