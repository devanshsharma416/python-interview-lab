"""__slots__: python3 example.py"""

import sys
import tracemalloc
from dataclasses import dataclass


class PointDict:
    def __init__(self, x, y):
        self.x, self.y = x, y


class PointSlots:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x, self.y = x, y


@dataclass(slots=True)
class PointDC:
    x: int
    y: int


p, s = PointDict(1, 2), PointSlots(1, 2)
print("PointDict has __dict__:", hasattr(p, "__dict__"), "| PointSlots:", hasattr(s, "__dict__"))

p.z = 3                                    # chal jaata hai
try:
    s.z = 3
except AttributeError as e:
    print("Slots pe naya attribute nahi:", e)


def measure(cls, n=100_000):
    tracemalloc.start()
    objs = [cls(i, i) for i in range(n)]
    size = tracemalloc.get_traced_memory()[0]
    tracemalloc.stop()
    return size / 1024 / 1024

for cls in (PointDict, PointSlots, PointDC):
    print(f"{cls.__name__:<11} 100k objects: {measure(cls):.1f} MB")


# Inheritance gotcha
class Child(PointSlots):                   # __slots__ nahi likha
    pass

class ChildSlots(PointSlots):
    __slots__ = ("z",)                     # sirf naye attributes

print("Child (bina slots) ke paas __dict__ wapas:", hasattr(Child(1, 2), "__dict__"))
print("ChildSlots ke paas __dict__:", hasattr(ChildSlots(1, 2), "__dict__"))
