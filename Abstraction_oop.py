# Abstraction oop python project Smart Payment System

from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod

    def pay(self, amount):
        pass


class CreditCard(Payment):
    def pay (self , amount):
        print (f"paid {amount} using Credit card")


class JazzCash(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using JazzCash")


payment1 = CreditCard()
payment2 = JazzCash()


payment1.pay(1000)
payment2.pay(2500)


        

    

