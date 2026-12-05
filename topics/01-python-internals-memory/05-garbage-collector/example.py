"""Cyclic GC: python3 example.py"""

import gc
import weakref


class Node:
    def __init__(self, name):
        self.name = name
        self.other = None


print("GC thresholds:", gc.get_threshold())
print("Abhi har generation mein count:", gc.get_count())

gc.disable()                                # demo ke liye auto GC band

a, b = Node("a"), Node("b")
a.other, b.other = b, a                     # cycle
alive = weakref.ref(a)
del a, b                                    # naam gaye

print("\nNaam hata diye. Object zinda? ", alive() is not None)   # cycle ki wajah se haan
found = gc.collect()                        # manual collection
print(f"gc.collect() ne {found} unreachable objects dhundhe")
print("Ab object zinda?", alive() is not None)

gc.enable()

# Kaun track hota hai: sirf containers
print("\nTracked by GC?")
for obj in (5, "text", (1, 2), [1, 2], {"a": 1}, Node("x")):
    print(f"  {type(obj).__name__:<6} -> {gc.is_tracked(obj)}")
