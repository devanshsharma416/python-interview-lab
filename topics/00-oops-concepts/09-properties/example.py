"""@property: python3 example.py"""

from functools import cached_property


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age                      # ye bhi setter se guzrega

    @property
    def age(self):                          # getter
        return self._age

    @age.setter
    def age(self, value):                   # setter with validation
        if not isinstance(value, int) or value < 0:
            raise ValueError(f"Galat age: {value}")
        self._age = value

    @property
    def is_adult(self):                     # computed + read-only
        return self._age >= 18


p = Person("Ravi", 25)
print(p.age, p.is_adult)
p.age = 30                                  # normal attribute jaisa syntax
print("Nayi age:", p.age)

for bad in (-5, "thirty"):
    try:
        p.age = bad
    except ValueError as e:
        print("Rok diya:", e)

try:
    p.is_adult = False
except AttributeError:
    print("is_adult read-only hai")


class Report:
    def __init__(self, rows):
        self.rows = rows

    @cached_property
    def summary(self):                      # pehli baar calculate, phir cache
        print("  (mehenga calculation chal raha hai...)")
        return sum(self.rows) / len(self.rows)

r = Report([10, 20, 30])
print("Summary:", r.summary)
print("Summary dobara (cache se):", r.summary)
