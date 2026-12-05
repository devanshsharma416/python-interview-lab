"""Metaclasses & __init_subclass__: python3 example.py"""


# 1. Class bhi object hai, type ka
class Dog:
    pass

print("1. type(Dog()):", type(Dog()).__name__, "| type(Dog):", type(Dog).__name__)

# 2. type() se class banana (class keyword ke bina)
def bark(self):
    return f"{self.name} says woof"

Puppy = type("Puppy", (object,), {"name": "Tommy", "bark": bark})
print("2. Dynamic class:", Puppy().bark())


# 3. Metaclass: registry + rule enforcement
class PluginMeta(type):
    registry = {}

    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        if bases:                                       # base class ko skip
            if "run" not in namespace:
                raise TypeError(f"{name} ko run() likhna zaroori hai")
            mcs.registry[name.lower()] = cls
        return cls

class Plugin(metaclass=PluginMeta):
    pass

class CsvExport(Plugin):
    def run(self):
        return "csv bana"

class PdfExport(Plugin):
    def run(self):
        return "pdf bana"

print("3. Auto-registered:", list(PluginMeta.registry))
print("   by name:", PluginMeta.registry["pdfexport"]().run())

try:
    class Broken(Plugin):
        pass
except TypeError as e:
    print("   rule:", e)


# 4. Same kaam __init_subclass__ se (simple, recommended)
class Handler:
    handlers = {}

    def __init_subclass__(cls, event, **kwargs):
        super().__init_subclass__(**kwargs)
        Handler.handlers[event] = cls

class OnSignup(Handler, event="signup"):
    def handle(self):
        return "welcome email"

class OnPayment(Handler, event="payment"):
    def handle(self):
        return "receipt bheji"

for event in ("signup", "payment"):
    print(f"4. {event} ->", Handler.handlers[event]().handle())


# 5. Class decorator: ek class ko modify
def add_repr(cls):
    def __repr__(self):
        fields = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
        return f"{cls.__name__}({fields})"
    cls.__repr__ = __repr__
    return cls

@add_repr
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

print("5. Class decorator:", Point(1, 2))
