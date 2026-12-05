"""Functional tools: python3 example.py"""

import functools
import operator
import time
from decimal import Decimal

orders = [
    {"id": 1, "user": "ravi", "amount": 250},
    {"id": 2, "user": "neha", "amount": 900},
    {"id": 3, "user": "ravi", "amount": 120},
]

# 1. map / filter / reduce vs comprehension
amounts = list(map(operator.itemgetter("amount"), orders))
big = list(filter(lambda o: o["amount"] > 200, orders))
total = functools.reduce(operator.add, amounts, 0)
print("1. map:", amounts, "| filter ids:", [o["id"] for o in big], "| reduce total:", total)
print("   comprehension:", [o["amount"] for o in orders if o["amount"] > 200], "| sum():", sum(amounts))

# 2. operator helpers
print("2. sort by amount desc:", [o["id"] for o in sorted(orders, key=operator.itemgetter("amount"), reverse=True)])
print("   methodcaller:", list(map(operator.methodcaller("upper"), ["a", "b"])))

# 3. lru_cache
@functools.lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

start = time.perf_counter()
print("3. fib(200) =", str(fib(200))[:15] + "...", f"in {(time.perf_counter() - start) * 1000:.2f} ms")
print("   ", fib.cache_info())

# 4. partial
def apply_tax(amount, rate):
    return round(amount * (1 + rate), 2)

gst = functools.partial(apply_tax, rate=0.18)
print("4. partial:", gst(100), list(map(gst, [10, 20])))

# 5. singledispatch: type ke hisaab se
@functools.singledispatch
def to_json(value):
    raise TypeError(f"unsupported: {type(value).__name__}")

@to_json.register
def _(value: int):
    return str(value)

@to_json.register
def _(value: str):
    return f'"{value}"'

@to_json.register
def _(value: list):
    return "[" + ", ".join(to_json(v) for v in value) + "]"

@to_json.register
def _(value: Decimal):
    return str(float(value))

print("5. singledispatch:", to_json([1, "a", [2, Decimal("3.5")]]))

# 6. Pure vs impure
def add_item_impure(cart, item):
    cart.append(item)                     # input badal diya (side effect)
    return cart

def add_item_pure(cart, item):
    return [*cart, item]                  # naya list

cart = ["pen"]
new_cart = add_item_pure(cart, "book")
print("6. pure: original", cart, "| new", new_cart)

# 7. Function composition
def compose(*funcs):
    return functools.reduce(lambda f, g: lambda x: g(f(x)), funcs)

clean = compose(str.strip, str.lower, lambda s: s.replace(" ", "-"))
print("7. compose:", clean("  Hello World Post  "))
