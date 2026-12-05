"""Memory allocation, caching, interning: python3 example.py"""

import sys

# Small int cache
a, b = int("256"), int("256")
c, d = int("1000"), int("1000")
print("256 is 256:", a is b, "| 1000 is 1000:", c is d)

# Interning
s1 = "".join(["hello", "_world"])
s2 = "".join(["hello", "_world"])
print("Runtime pe bani strings same object?", s1 is s2)
s1, s2 = sys.intern(s1), sys.intern(s2)
print("sys.intern ke baad:", s1 is s2)

# Object sizes (bytes)
for obj in (0, 10 ** 30, "", "a" * 100, [], [1, 2, 3], (), {}, set()):
    print(f"  {type(obj).__name__:<5} {str(obj)[:15]:<16} {sys.getsizeof(obj)} bytes")

# getsizeof shallow hai
nested = [[0] * 10_000]
print("Nested list (shallow):", sys.getsizeof(nested), "| andar wali:", sys.getsizeof(nested[0]))

# List over-allocation: size chunks mein badhta hai
lst, last = [], None
print("\nAppend karte waqt list ka size:")
for i in range(18):
    size = sys.getsizeof(lst)
    if size != last:
        print(f"  len={len(lst):<3} size={size}")
        last = size
    lst.append(i)

# Generator vs list memory
print("\nlist(range(1M)):", sys.getsizeof(list(range(1_000_000))), "bytes")
print("generator      :", sys.getsizeof(x for x in range(1_000_000)), "bytes")
