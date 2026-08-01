class BankAccount:

    def __init__(self, name, acc_no, pin, balance=0):
        self.name = name
        self.acc_no = acc_no
        self.pin = pin
        self.balance = balance

    def deposit(self):
        amount = float(input("Enter amount to deposit: "))
        self.balance += amount
        print("Amount Deposited Successfully.")

    def withdraw(self):
        amount = float(input("Enter amount to withdraw: "))
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal Successful.")
        else:
            print("Insufficient Balance.")

    def check_balance(self):
        print("Current Balance:", self.balance)

    def account_details(self):
        print("\n----- Account Details -----")
        print("Name :", self.name)
        print("Account Number :", self.acc_no)
        print("Balance :", self.balance)


name = input("Enter Account Holder Name: ")
acc_no = input("Enter Account Number: ")
pin = input("Set 4-digit PIN: ")

account = BankAccount(name, acc_no, pin)

entered_pin = input("\nEnter PIN to Login: ")

if entered_pin == account.pin:

    while True:
        print("\n===== BANK MENU =====")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Account Details")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            account.deposit()

        elif choice == 2:
            account.withdraw()

        elif choice == 3:
            account.check_balance()

        elif choice == 4:
            account.account_details()

        elif choice == 5:
            print("Thank You for Banking with Us!")
            break

        else:
            print("Invalid Choice.")

else:
    print("Incorrect PIN. Access Denied.")