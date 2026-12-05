"""06: OOP basics: class, object, 4 pillars, methods, properties.

Chala:  python3 topics/06_oop_basics.py
"""

from abc import ABC, abstractmethod

# ---------------------------------------------------------------
# 1. Class & object, class attribute vs instance attribute
# ---------------------------------------------------------------
class Employee:
    company = "Acme"                  # CLASS attribute: sab objects share
    _count = 0

    def __init__(self, name, salary):
        self.name = name              # INSTANCE attributes: har object ka apna
        self.salary = salary
        Employee._count += 1

    def raise_salary(self, pct):      # instance method: self = current object
        self.salary = round(self.salary * (1 + pct / 100))
        return self.salary

    @classmethod
    def from_string(cls, text):       # alternative constructor; cls = class (subclass pe subclass)
        name, salary = text.split(",")
        return cls(name, int(salary))

    @classmethod
    def headcount(cls):
        return cls._count

    @staticmethod
    def is_valid_salary(amount):      # na self na cls: class se juda utility
        return amount > 0


e1 = Employee("Ravi", 1000)
e2 = Employee.from_string("Neha,2000")
assert e1.raise_salary(10) == 1100
assert Employee.raise_salary(e1, 0) == 1100     # obj.method() == Class.method(obj)
assert e1.company == e2.company == "Acme"
assert Employee.headcount() == 2
assert Employee.is_valid_salary(5)

e1.company = "Other"                  # e1 pe NAYA instance attr; class wala chhup gaya
assert e1.company == "Other" and e2.company == "Acme" and Employee.company == "Acme"
assert "company" in vars(e1) and "company" not in vars(e2)

# ---------------------------------------------------------------
# 2. ENCAPSULATION: _protected (convention), __private (name mangling), @property
# ---------------------------------------------------------------
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._history = []            # "internal, mat chhuo" (sirf convention)
        self.__balance = balance      # name mangled -> _BankAccount__balance

    @property
    def balance(self):                # getter: attribute jaisa access, method jaisa logic
        return self.__balance

    @balance.setter
    def balance(self, value):         # setter: validation
        if value < 0:
            raise ValueError("balance negative nahi ho sakta")
        self.__balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount positive hona chahiye")
        self.__balance += amount
        self._history.append(("deposit", amount))


acc = BankAccount("Ravi", 100)
acc.deposit(50)
assert acc.balance == 150
try:
    acc.balance = -1
    raise AssertionError
except ValueError:
    pass
try:
    acc.__balance                     # bahar se is naam se nahi milega
    raise AssertionError
except AttributeError:
    pass
assert acc._BankAccount__balance == 150   # par mangled naam se mil jaata hai: asli private nahi


class Temperature:                    # computed property (read-only)
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32

t = Temperature(100)
assert t.fahrenheit == 212
try:
    t.fahrenheit = 0                  # setter nahi diya to read-only
    raise AssertionError
except AttributeError:
    pass

# ---------------------------------------------------------------
# 3. ABSTRACTION: ABC + abstractmethod
# ---------------------------------------------------------------
class Shape(ABC):
    @abstractmethod
    def area(self):
        ...

    def describe(self):               # concrete method bhi ho sakta hai
        return f"{type(self).__name__} with area {self.area():.1f}"


try:
    Shape()                           # abstract class ka object nahi banta
    raise AssertionError
except TypeError:
    pass

# ---------------------------------------------------------------
# 4. INHERITANCE + super()
# ---------------------------------------------------------------
class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h


class Square(Rectangle):              # multilevel: Square -> Rectangle -> Shape
    def __init__(self, side):
        super().__init__(side, side)  # parent ka __init__ reuse


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14159 * self.r ** 2


sq = Square(3)
assert sq.area() == 9
assert isinstance(sq, Rectangle) and isinstance(sq, Shape)
assert issubclass(Square, Shape) and not issubclass(Shape, Square)
assert sq.describe() == "Square with area 9.0"

# ---------------------------------------------------------------
# 5. POLYMORPHISM: same interface, alag behaviour
# ---------------------------------------------------------------
shapes = [Rectangle(2, 3), Square(2), Circle(1)]
assert [round(s.area(), 2) for s in shapes] == [6, 4, 3.14]   # kaun sa class hai, farak nahi

# Duck typing: inheritance zaroori nahi, bas method hona chahiye
class Duck:
    def speak(self):
        return "Quack"

class Robot:
    def speak(self):
        return "Beep"

assert [x.speak() for x in (Duck(), Robot())] == ["Quack", "Beep"]

# Method overriding + parent ka version bhi call karna
class Logger:
    def log(self, msg):
        return f"LOG: {msg}"

class TimestampLogger(Logger):
    def log(self, msg):
        return "[12:00] " + super().log(msg)

assert TimestampLogger().log("hi") == "[12:00] LOG: hi"

# Python mein method OVERLOADING (same naam, alag params) nahi hota: aakhri definition jeetti hai.
# Iski jagah default args / *args / functools.singledispatch use karte hain.
class Calc:
    def add(self, a, b=0, c=0):
        return a + b + c

assert Calc().add(1) == 1 and Calc().add(1, 2, 3) == 6

# ---------------------------------------------------------------
# 6. Types of inheritance: single, multilevel, hierarchical, multiple, hybrid
#    Multiple + MRO -> topics/07
# ---------------------------------------------------------------
assert Square.__mro__[:3] == (Square, Rectangle, Shape)

# INTERVIEW QUESTIONS
# 1. 4 pillars example ke saath                    -> sections 2-5
# 2. classmethod vs staticmethod, real use          -> section 1 (from_string, is_valid_salary)
# 3. Private variable Python mein?                  -> section 2 (name mangling)
# 4. Overloading vs overriding Python mein?         -> section 5

print("06_oop_basics: all checks passed")
