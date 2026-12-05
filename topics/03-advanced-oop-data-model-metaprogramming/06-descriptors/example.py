"""Descriptors: python3 example.py"""


class Validated:
    """Base descriptor: naam khud seekhta hai, value instance __dict__ mein rakhta hai."""

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, obj, objtype=None):
        if obj is None:                        # Class.attr se access
            return self
        return obj.__dict__.get(self.name)

    def __set__(self, obj, value):
        self.validate(value)
        obj.__dict__[self.name] = value

    def validate(self, value):
        pass


class Positive(Validated):
    def validate(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError(f"{self.name} positive number hona chahiye, mila {value!r}")


class OneOf(Validated):
    def __init__(self, *options):
        self.options = options

    def validate(self, value):
        if value not in self.options:
            raise ValueError(f"{self.name} in mein se ho: {self.options}")


class Product:
    price = Positive()
    qty = Positive()
    category = OneOf("book", "pen", "bag")

    def __init__(self, price, qty, category):
        self.price, self.qty, self.category = price, qty, category


p = Product(250, 2, "book")
print("1. Product:", p.price, p.qty, p.category, "| stored in:", vars(p))
for field, bad in (("price", -5), ("qty", "two"), ("category", "laptop")):
    try:
        setattr(p, field, bad)
    except ValueError as e:
        print("   ", e)

print("2. Class se access descriptor deta hai:", type(Product.price).__name__)


# 3. Functions bhi descriptors hain
class Greeter:
    def hello(self):
        return "hi"

g = Greeter()
print("3. Greeter.hello:", Greeter.__dict__["hello"])
print("   g.hello (bound):", g.hello)
print("   manual __get__:", Greeter.__dict__["hello"].__get__(g, Greeter)())


# 4. Non-data descriptor: lazy/cached attribute (cached_property jaisa)
class lazy:
    def __init__(self, func):
        self.func = func

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        value = self.func(obj)
        obj.__dict__[self.name] = value        # agli baar instance dict jeetega (non-data)
        return value

class Report:
    @lazy
    def data(self):
        print("   (heavy query chal rahi hai)")
        return [1, 2, 3]

r = Report()
print("4. pehli baar:", r.data)
print("   doosri baar:", r.data)
