"""Protocol vs ABC: python3 example.py"""

from abc import ABC, abstractmethod
from collections.abc import Iterable, Sized
from typing import Protocol, runtime_checkable


# 1. Protocol: structural
@runtime_checkable
class Notifier(Protocol):
    def send(self, to: str, msg: str) -> bool: ...

class EmailClient:                       # inherit nahi kiya
    def send(self, to: str, msg: str) -> bool:
        print(f"   email -> {to}: {msg}")
        return True

class SmsClient:
    def send(self, to: str, msg: str) -> bool:
        print(f"   sms -> {to}: {msg}")
        return True

class Logger:                             # send nahi hai
    def log(self, msg: str) -> None: ...

def alert_all(notifiers: list[Notifier], msg: str) -> int:
    return sum(n.send("ops-team", msg) for n in notifiers)

print("1. sent:", alert_all([EmailClient(), SmsClient()], "server down"))
print("   isinstance check:", isinstance(EmailClient(), Notifier), isinstance(Logger(), Notifier))


# 2. ABC: nominal + enforcement + shared code
class PaymentGateway(ABC):
    def pay(self, amount: float) -> str:              # template method (shared)
        if amount <= 0:
            raise ValueError("invalid amount")
        return f"{type(self).__name__}: {self._charge(amount)}"

    @abstractmethod
    def _charge(self, amount: float) -> str: ...

class Razorpay(PaymentGateway):
    def _charge(self, amount: float) -> str:
        return f"charged ₹{amount}"

class Broken(PaymentGateway):
    pass

print("2.", Razorpay().pay(499))
try:
    Broken()
except TypeError as e:
    print("   ABC enforcement:", e)


# 3. Testing ke liye fake (Protocol ka fayda)
class FakeNotifier:
    def __init__(self) -> None:
        self.sent: list[str] = []

    def send(self, to: str, msg: str) -> bool:
        self.sent.append(msg)
        return True

fake = FakeNotifier()
alert_all([fake], "disk full")
print("3. fake ne record kiya:", fake.sent)


# 4. collections.abc structural checks
class Bag:
    def __init__(self, *items):
        self.items = items
    def __len__(self):
        return len(self.items)
    def __iter__(self):
        return iter(self.items)

b = Bag(1, 2)
print("4. Bag Sized?", isinstance(b, Sized), "| Iterable?", isinstance(b, Iterable), "(bina inherit kiye)")
