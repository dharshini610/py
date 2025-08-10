from abc import ABC, abstractmethod

class Bank(ABC):
    @abstractmethod
    def loan(self):pass

    @abstractmethod
    def credit(self):pass

    @abstractmethod
    def debit(self):pass

class HDFC(Bank):
    def loan(self):
        print("we can provide loan on 7.5 % intrest")

    def credit(self):
        print("HDFC Provide credit")

    def debit(self):
        print("HDFC PROVIDE DEBIT")

    def card(self):
        print("they provide Card")
o = HDFC()
o.loan()
o.credit()
o.debit()
