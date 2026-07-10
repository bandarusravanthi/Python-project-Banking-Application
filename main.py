class BankSystem:

    def __init__(self):
        self.accounts = {}

    # CREATE
    def create_account(self):
        acc_no = input("Enter Account Number: ")

        if acc_no in self.accounts:
            print("Account already exists!")
            return

        name = input("Enter Name: ")
        pin = input("Create PIN: ")
        balance = float(input("Enter Opening Balance: "))

        self.accounts[acc_no] = {
            "name": name,
            "pin": pin,
            "balance": balance
        }

        print("Account Created Successfully!")

    # LOGIN
    def login(self):
        acc_no = input("Enter Account Number: ")
        pin = input("Enter PIN: ")

        if acc_no in self.accounts and self.accounts[acc_no]["pin"] == pin:
            print("Login Successful!")
            return acc_no

        print("Invalid Account Number or PIN")
        return None

    # READ
    def read_account(self, acc_no):
        print("\n----- ACCOUNT DETAILS -----")
        print("Account Number :", acc_no)
        print("Name :", self.accounts[acc_no]["name"])
        print("Balance :", self.accounts[acc_no]["balance"])

    # UPDATE - Deposit
    def deposit(self, acc_no):
        amount = float(input("Enter Deposit Amount: "))
        self.accounts[acc_no]["balance"] += amount
        print("Amount Deposited Successfully!")

    # UPDATE - Withdraw
    def withdraw(self, acc_no):
        amount = float(input("Enter Withdraw Amount: "))

        if amount <= self.accounts[acc_no]["balance"]:
            self.accounts[acc_no]["balance"] -= amount
            print("Withdrawal Successful!")
        else:
            print("Insufficient Balance!")

    # DELETE
    def delete_account(self, acc_no):
        del self.accounts[acc_no]
        print("Account Deleted Successfully!")


# Object Creation
bank = BankSystem()

while True:

    print("\n====== BANKING APPLICATION ======")
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        bank.create_account()

    elif choice == "2":

        user = bank.login()

        if user:

            while True:

                print("\n------ CUSTOMER MENU ------")
                print("1. Read Account")
                print("2. Deposit")
                print("3. Withdraw")
                print("4. Delete Account")
                print("5. Logout")

                ch = input("Enter Choice: ")

                if ch == "1":
                    bank.read_account(user)

                elif ch == "2":
                    bank.deposit(user)

                elif ch == "3":
                    bank.withdraw(user)

                elif ch == "4":
                    bank.delete_account(user)
                    break

                elif ch == "5":
                    print("Logout Successful!")
                    break

                else:
                    print("Invalid Choice")

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")