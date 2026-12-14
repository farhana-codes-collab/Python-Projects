# Encapsulation Oops BankAccount Balance Project

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print ("Deposit successful")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print ("Withdraw successful")

        else:
            print("Insufficient Balance")


    def check__balance(self):
        print("Your balance:" , self.__balance)



account = BankAccount(1000)

account.deposit(300)
account.withdraw(500)
account.check__balance()
