"""Instance vs class vs static methods: python3 example.py"""

from datetime import date


class Employee:
    company = "Acme"
    count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.count += 1

    # Instance method: object ka data
    def give_raise(self, pct):
        self.salary = round(self.salary * (1 + pct / 100))
        return self.salary

    # Class method: alternative constructor
    @classmethod
    def from_csv(cls, line):
        name, salary = line.split(",")
        return cls(name.strip(), int(salary))

    # Class method: class-level data
    @classmethod
    def total(cls):
        return f"{cls.company} mein {cls.count} employees"

    # Static method: utility, na self na cls
    @staticmethod
    def is_valid_email(email):
        return "@" in email and "." in email.split("@")[-1]


class Manager(Employee):
    def __repr__(self):
        return f"Manager({self.name})"


e = Employee("Ravi", 50000)
print("Raise ke baad:", e.give_raise(10))

m = Manager.from_csv("Neha, 90000")         # cls = Manager, isliye Manager bana
print("from_csv ne banaya:", m, type(m).__name__)

print(Employee.total())
print(Employee.is_valid_email("ravi@acme.com"), e.is_valid_email("bad-email"))

# Built-in examples
print(dict.fromkeys(["a", "b"], 0))         # classmethod
print(date.fromisoformat("2026-12-06"))     # classmethod (alternative constructor)
