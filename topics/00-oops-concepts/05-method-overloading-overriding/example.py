"""Overloading (workarounds) aur overriding: python3 example.py"""

from functools import singledispatchmethod


# 1. Overloading try karo: doosra method pehle ko mita deta hai
class Calc:
    def add(self, a, b):
        return a + b

    def add(self, a, b, c):          # pehla add() GAYA
        return a + b + c

try:
    Calc().add(1, 2)
except TypeError as e:
    print("Asli overloading nahi:", e)


# 2. Workaround: default arguments + *args
class BetterCalc:
    def add(self, *numbers):
        return sum(numbers)

    def greet(self, name="Guest", greeting="Hello"):
        return f"{greeting}, {name}"

c = BetterCalc()
print(c.add(1, 2), c.add(1, 2, 3, 4))
print(c.greet(), "|", c.greet("Ravi"), "|", c.greet("Ravi", "Namaste"))


# 3. Workaround: type ke hisaab se alag method (singledispatchmethod)
class Printer:
    @singledispatchmethod
    def show(self, value):
        return f"kuch aur: {value!r}"

    @show.register
    def _(self, value: int):
        return f"integer: {value}"

    @show.register
    def _(self, value: list):
        return f"list jisme {len(value)} items"

p = Printer()
print(p.show(5), "|", p.show([1, 2]), "|", p.show("hi"))


# 4. Overriding
class Notification:
    def send(self, msg):
        return f"Sending: {msg}"

class EmailNotification(Notification):
    def send(self, msg):                              # override
        base = super().send(msg)                      # parent ka bhi use
        return base + " via EMAIL"

class SMSNotification(Notification):
    def send(self, msg):
        return f"SMS: {msg[:20]}"                     # poora alag logic

for n in (Notification(), EmailNotification(), SMSNotification()):
    print(n.send("Your order has been shipped today"))
