"""
Banking Information System
A console-based Python application that allows users to create accounts,
deposit/withdraw money, and check balances.
"""

class Account:
    def __init__(self, account_number, account_holder_name, initial_balance=0.0):
        self.account_number = account_number
        self.account_holder_name = account_holder_name
        self.balance = float(initial_balance)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Successfully deposited: ${amount:.2f}")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Successfully withdrew: ${amount:.2f}")
        elif amount > self.balance:
            print("Insufficient funds.")
        else:
            print("Invalid withdrawal amount.")

    def display_account_info(self):
        print("\n" + "="*25)
        print("    ACCOUNT DETAILS")
        print("="*25)
        print(f"Account Number: {self.account_number}")
        print(f"Account Holder: {self.account_holder_name}")
        print(f"Current Balance: ${self.balance:.2f}")
        print("="*25 + "\n")

def main():
    my_account = None
    
    print("Welcome to the Banking Information System!")
    
    while True:
        print("\n--- Main Menu ---")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Display Account Info")
        print("6. Exit")
        
        choice = input("Choose an option (1-6): ")
        
        if choice == '1':
            if my_account:
                print("Account already exists.")
                continue
            acc_num = input("Enter Account Number: ")
            name = input("Enter Account Holder Name: ")
            try:
                initial_dep = float(input("Enter Initial Deposit: "))
                my_account = Account(acc_num, name, initial_dep)
                print("Account created successfully!")
            except ValueError:
                print("Invalid input for initial deposit. Account creation failed.")
                
        elif choice == '2':
            if not my_account:
                print("Please create an account first.")
            else:
                try:
                    amount = float(input("Enter amount to deposit: "))
                    my_account.deposit(amount)
                except ValueError:
                    print("Invalid amount.")
                    
        elif choice == '3':
            if not my_account:
                print("Please create an account first.")
            else:
                try:
                    amount = float(input("Enter amount to withdraw: "))
                    my_account.withdraw(amount)
                except ValueError:
                    print("Invalid amount.")
                    
        elif choice == '4':
            if not my_account:
                print("Please create an account first.")
            else:
                print(f"Your current balance is: ${my_account.balance:.2f}")
                
        elif choice == '5':
            if not my_account:
                print("Please create an account first.")
            else:
                my_account.display_account_info()
                
        elif choice == '6':
            print("Thank you for using our banking system. Goodbye!")
            break
            
        else:
            print("Invalid choice. Please pick a number from 1 to 6.")

if __name__ == "__main__":
    main()
