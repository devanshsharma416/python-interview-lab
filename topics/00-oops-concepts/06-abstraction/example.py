"""Abstraction with ABC: python3 example.py"""

from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    def __init__(self, owner):
        self.owner = owner

    @abstractmethod
    def pay(self, amount):                 # har child ko likhna hi padega
        ...

    @property
    @abstractmethod
    def fee_percent(self):                 # abstract property
        ...

    def checkout(self, amount):            # concrete method: sab share karte hain
        total = amount + amount * self.fee_percent / 100
        return f"{self.owner}: {self.pay(total)}"


class UPI(PaymentMethod):
    fee_percent = 0

    def pay(self, amount):
        return f"UPI se Rs {amount:.2f} bheje"


class CreditCard(PaymentMethod):
    fee_percent = 2

    def pay(self, amount):
        return f"Card se Rs {amount:.2f} charge kiye"


try:
    PaymentMethod("x")
except TypeError as e:
    print("Abstract class ka object nahi:", e)


class Broken(PaymentMethod):               # pay() likhna bhool gaye
    fee_percent = 1

try:
    Broken("x")
except TypeError as e:
    print("Adhoori class ka bhi nahi:", e)

# Caller ko sirf checkout() pata hai, andar ka nahi
for method in (UPI("Ravi"), CreditCard("Neha")):
    print(method.checkout(1000))
