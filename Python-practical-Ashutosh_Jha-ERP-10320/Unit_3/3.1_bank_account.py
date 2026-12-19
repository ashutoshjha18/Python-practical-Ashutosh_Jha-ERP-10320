# Name: Ashutosh Jha
# Roll Number: ERP-10320
# Unit: 3
# Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, opening_balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits.")
        self._account_number = account_number
        self.__balance = float(opening_balance)
        self.history = [f"Account opened with Rs. {self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return
        self.__balance += amount
        self.history.append(f"Deposited Rs. {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft is not allowed.")
        else:
            self.__balance -= amount
            self.history.append(f"Withdrew Rs. {amount:.2f}")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Invalid transfer amount or insufficient balance.")
            return
        self.__balance -= amount
        other.__balance += amount
        self.history.append(f"Transferred Rs. {amount:.2f} to {other._account_number}")
        other.history.append(f"Received Rs. {amount:.2f} from {self._account_number}")

    @classmethod
    def update_interest_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate

    def show_balance(self):
        print(f"Account {self._account_number}: Rs. {self.__balance:.2f}")

    def show_history(self):
        print("\n".join(self.history))


accounts = {}
while True:
    print("\n1 Create account  2 Deposit  3 Withdraw  4 Transfer")
    print("5 Balance  6 History  7 Update interest  0 Exit")
    choice = input("Choose: ")

    if choice == "1":
        number = input("New 6-12 digit account number: ")
        try:
            if number in accounts:
                print("Account already exists.")
            else:
                balance = float(input("Opening balance: "))
                accounts[number] = BankAccount(number, balance)
                print("Account created.")
        except ValueError as error:
            print(error)
    elif choice in ("2", "3", "5", "6"):
        number = input("Account number: ")
        account = accounts.get(number)
        if account is None:
            print("Account not found.")
        elif choice == "2":
            account.deposit(float(input("Amount: ")))
        elif choice == "3":
            account.withdraw(float(input("Amount: ")))
        elif choice == "5":
            account.show_balance()
        else:
            account.show_history()
    elif choice == "4":
        source = accounts.get(input("From account: "))
        destination = accounts.get(input("To account: "))
        if source and destination:
            source.transfer(destination, float(input("Amount: ")))
        else:
            print("One or both accounts were not found.")
    elif choice == "7":
        BankAccount.update_interest_rate(float(input("New annual rate (e.g. 0.05): ")))
        print("Interest rate:", BankAccount.interest_rate)
    elif choice == "0":
        break
    else:
        print("Invalid choice.")
