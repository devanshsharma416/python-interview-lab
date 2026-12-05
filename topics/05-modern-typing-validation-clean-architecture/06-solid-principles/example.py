"""SOLID principles: python3 example.py"""

from dataclasses import dataclass
from typing import Protocol


# S: Single Responsibility -----------------------------------------
# BAD: ek class sab kuch karti hai (validate + save + email)
# GOOD: alag-alag classes
@dataclass
class User:
    name: str
    email: str

class UserValidator:
    def validate(self, user: User) -> None:
        if "@" not in user.email:
            raise ValueError("invalid email")

class UserRepository:
    def __init__(self) -> None:
        self.rows: list[User] = []
    def save(self, user: User) -> None:
        self.rows.append(user)

class WelcomeMailer:
    def send(self, user: User) -> str:
        return f"Welcome {user.name}"

print("S:", WelcomeMailer().send(User("Ravi", "r@x.com")))


# O: Open/Closed ----------------------------------------------------
# BAD:  if kind == "flat": ... elif kind == "percent": ...  (har naye type pe edit)
class Discount(Protocol):
    def apply(self, amount: float) -> float: ...

class NoDiscount:
    def apply(self, amount: float) -> float: return amount

class FlatDiscount:
    def __init__(self, off: float) -> None: self.off = off
    def apply(self, amount: float) -> float: return max(amount - self.off, 0)

class PercentDiscount:
    def __init__(self, pct: float) -> None: self.pct = pct
    def apply(self, amount: float) -> float: return amount * (1 - self.pct / 100)

def checkout(amount: float, discount: Discount) -> float:   # kabhi badalna nahi padega
    return round(discount.apply(amount), 2)

print("O:", [checkout(1000, d) for d in (NoDiscount(), FlatDiscount(100), PercentDiscount(10))])


# L: Liskov Substitution --------------------------------------------
class Bird:
    def move(self) -> str: return "moving"

class Sparrow(Bird):
    def move(self) -> str: return "flying"

class Penguin(Bird):                       # fly() nahi diya parent mein, isliye safe
    def move(self) -> str: return "swimming"

print("L:", [b.move() for b in (Sparrow(), Penguin())], "<- har child parent ki jagah chal gaya")
# BAD design: Bird.fly() aur Penguin.fly() -> raise NotImplementedError  (LSP toot jaata)


# I: Interface Segregation -----------------------------------------
class Printer(Protocol):
    def print_doc(self, doc: str) -> str: ...

class Scanner(Protocol):
    def scan(self) -> str: ...

class SimplePrinter:                        # sirf print, scan implement karne ki zaroorat nahi
    def print_doc(self, doc: str) -> str: return f"printed {doc}"

class OfficeMachine:                        # dono
    def print_doc(self, doc: str) -> str: return f"printed {doc}"
    def scan(self) -> str: return "scanned page"

def print_all(p: Printer, docs: list[str]) -> list[str]:
    return [p.print_doc(d) for d in docs]

print("I:", print_all(SimplePrinter(), ["a.pdf"]), OfficeMachine().scan())


# D: Dependency Inversion --------------------------------------------
class PaymentGateway(Protocol):
    def charge(self, amount: float) -> str: ...

class StripeGateway:
    def charge(self, amount: float) -> str: return f"stripe charged {amount}"

class FakeGateway:
    def __init__(self) -> None: self.calls: list[float] = []
    def charge(self, amount: float) -> str:
        self.calls.append(amount)
        return "fake ok"

class OrderService:
    def __init__(self, gateway: PaymentGateway) -> None:    # inject, andar new mat karo
        self.gateway = gateway
    def place(self, amount: float) -> str:
        return self.gateway.charge(amount)

print("D:", OrderService(StripeGateway()).place(500))
fake = FakeGateway()
OrderService(fake).place(99)
print("   test mein fake:", fake.calls)
