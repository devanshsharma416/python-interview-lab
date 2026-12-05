"""Polymorphism: python3 example.py"""


# 1. Method overriding
class Shape:
    def area(self):
        raise NotImplementedError

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return round(3.14159 * self.r ** 2, 2)

class Square(Shape):
    def __init__(self, s):
        self.s = s
    def area(self):
        return self.s * self.s

for shape in [Circle(1), Square(3)]:            # ek hi code, alag behaviour
    print(type(shape).__name__, "area:", shape.area())


# 2. Duck typing: koi common parent nahi
class Duck:
    def speak(self):
        return "Quack"

class Robot:
    def speak(self):
        return "Beep boop"

class Person:
    def speak(self):
        return "Namaste"

def make_it_speak(thing):                       # type check nahi, bas speak() chahiye
    return thing.speak()

print([make_it_speak(x) for x in (Duck(), Robot(), Person())])


# 3. Operator overloading
class Money:
    def __init__(self, amount):
        self.amount = amount
    def __add__(self, other):                   # money1 + money2
        return Money(self.amount + other.amount)
    def __gt__(self, other):                    # money1 > money2
        return self.amount > other.amount
    def __repr__(self):
        return f"Money({self.amount})"

print(Money(100) + Money(50), Money(100) > Money(50))


# 4. Same operator, alag types
print(2 + 3, "ab" + "cd", [1] + [2])
print(len("hello"), len([1, 2, 3]), len({"a": 1}))
