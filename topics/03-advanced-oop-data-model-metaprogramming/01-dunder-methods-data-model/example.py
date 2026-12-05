"""Python data model: python3 example.py"""

import functools


@functools.total_ordering
class Money:
    def __init__(self, amount, currency="INR"):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f"Money({self.amount!r}, {self.currency!r})"

    def __str__(self):
        return f"{self.currency} {self.amount:,.2f}"

    def __format__(self, spec):              # f"{m:short}"
        return f"₹{self.amount:.0f}" if spec == "short" else str(self)

    def __add__(self, other):
        if isinstance(other, (int, float)):
            return Money(self.amount + other, self.currency)
        if isinstance(other, Money) and other.currency == self.currency:
            return Money(self.amount + other.amount, self.currency)
        return NotImplemented                 # Python doosra tareeka try karega

    __radd__ = __add__                        # 0 + money (sum() ke liye)

    def __mul__(self, k):
        return Money(self.amount * k, self.currency)

    __rmul__ = __mul__

    def __eq__(self, other):
        return isinstance(other, Money) and (self.amount, self.currency) == (other.amount, other.currency)

    def __lt__(self, other):
        return self.amount < other.amount

    def __hash__(self):
        return hash((self.amount, self.currency))

    def __bool__(self):
        return self.amount != 0


m = Money(1500)
print(repr(m), "|", m, "|", f"{m:short}")
print("+ :", m + Money(500), "|", m + 100, "|", 3 * m)
print("sum():", sum([Money(10), Money(20), Money(30)]))
print("compare:", Money(5) < Money(10), Money(5) >= Money(10), "(>= total_ordering se)")
print("set mein:", len({Money(1), Money(1)}), "| bool(Money(0)):", bool(Money(0)))


class Inventory:
    """Container protocol."""

    def __init__(self):
        self._items = {}

    def __setitem__(self, name, qty):       # inv["pen"] = 5
        self._items[name] = qty

    def __getitem__(self, name):            # inv["pen"]
        return self._items[name]

    def __delitem__(self, name):            # del inv["pen"]
        del self._items[name]

    def __contains__(self, name):           # "pen" in inv
        return name in self._items

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items.items())

    def __call__(self, name):               # inv("pen") -> stock check
        return self._items.get(name, 0) > 0


inv = Inventory()
inv["pen"] = 5
inv["book"] = 0
print("\nlen:", len(inv), "| 'pen' in:", "pen" in inv, "| inv['pen']:", inv["pen"])
print("for loop:", list(inv), "| callable:", inv("pen"), inv("book"))
del inv["book"]
print("del ke baad:", len(inv))
