class BankAccount:
    def __init__(self, account_number, balance=0):
        self.__account_number = account_number  
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited: ${amount}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient funds!")
        else:
            self.__balance -= amount
            print(f"Withdrew: ${amount}")

    def get_account_details(self):
        print(f"Account Number: {self.__account_number}")
        print(f"Balance: ${self.__balance}")


account1 = BankAccount("123456789", 1000)
account1.deposit(500)
account1.withdraw(300)
account1.withdraw(1500)
account1.get_account_details()
