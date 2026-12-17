from abc import ABC, abstractmethod

class Account(ABC):

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def display_info(self):
        pass

class BankAccount(Account):

    bank_name = "National Bank"
    total_accounts = 0

    def __init__(self, account_number, owner_name, balance):

        if not self.validate_account_number(account_number):
            raise ValueError("Invalid account number.")

        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance

        BankAccount.total_accounts += 1

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):

        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError("Balance must be a numeric value.")

        if value < 0:
            raise ValueError("Balance cannot be negative.")

        self.__balance = value

    def deposit(self, amount):

        print(f"Depositing {amount} EGP")

        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            print("Deposit failed: Invalid amount.")
            return

        self.balance += amount
        print("Deposit successful.")
        print(f"Current Balance: {self.balance} EGP")

    def withdraw(self, amount):

        print(f"Withdrawing {amount} EGP")

        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            print("Withdrawal failed: Invalid amount.")
            return

        if amount > self.balance:
            print("Withdrawal failed: Insufficient balance.")
            return

        self.balance -= amount
        print("Withdrawal successful.")
        print(f"Current Balance: {self.balance} EGP")

    def display_info(self):

        print("\nAccount Information")
        print(f"Bank Name: {BankAccount.bank_name}")
        print(f"Account Owner: {self.owner_name}")
        print(f"Account Number: {self.account_number}")
        print(f"Current Balance: {self.balance} EGP")

    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts

    @classmethod
    def change_bank_name(cls, new_name):
        if not isinstance(new_name, str) or not new_name.strip():
            raise ValueError("Bank name must be a valid string.")

        cls.bank_name = new_name
        print(f"Bank name changed to: {cls.bank_name}")

    @staticmethod
    def validate_account_number(account_number):

        return (
            isinstance(account_number, str)
            and len(account_number) == 10
            and account_number.isdigit()
        )

if __name__ == "__main__":

    print(" Creating Bank Accounts ")

    try:
        account1 = BankAccount("1234567890", "Ahmed Ali", 5000)
        account2 = BankAccount("9876543210", "Mohamed Samir", 3000)
        account3 = BankAccount("1122334455", "Omar Hassan", 7000)

        print("Three accounts created successfully.")

    except ValueError as e:
        print(e)

    account1.display_info()
    account1.deposit(1000)
    account1.deposit(-500)
    account1.withdraw(1500)
    account1.withdraw(7000)

    print("\nBalance using property:", account1.balance)

    try:
        account1.balance = -1000
    except ValueError as e:
        print("Error:", e)

    try:
        invalid_account = BankAccount("1111111111", "Ali Hassan", -500)
    except ValueError as e:
        print("Error:", e)

    try:
        invalid_account = BankAccount("12345", "Khaled Ali", 2000)
    except ValueError as e:
        print("Error:", e)

    BankAccount.change_bank_name("Egypt National Bank")

    print("\nTotal Accounts:", BankAccount.get_total_accounts())

    account1.display_info()

    try:
        account = Account()
    except TypeError as e:
        print("\nAbstract Class Error:", e)
