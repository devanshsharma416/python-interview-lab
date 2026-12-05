"""Mutability & copying: python3 example.py"""

import copy

# Immutable "badla" to naya object
s = "hi"
before = id(s)
s += "!"
print("String naya object bana:", id(s) != before)

lst = [1]
before = id(lst)
lst += [2]                                 # list pe in-place
print("List same object raha:", id(lst) == before)

# Shallow vs deep
original = {"name": "Ravi", "skills": ["python"]}
shallow = original.copy()
deep = copy.deepcopy(original)
original["skills"].append("sql")
original["name"] = "Changed"
print("shallow:", shallow)                 # skills badle, name nahi
print("deep   :", deep)                    # kuch nahi badla

# [[0]*3]*3 trap
bad = [[0] * 3] * 3
bad[0][0] = 9
good = [[0] * 3 for _ in range(3)]
good[0][0] = 9
print("bad :", bad)
print("good:", good)

# Mutable default argument
def add_item(item, cart=[]):
    cart.append(item)
    return cart
print("Bug:", add_item("pen"), add_item("book"))

def add_item_fixed(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart
print("Fixed:", add_item_fixed("pen"), add_item_fixed("book"))

# Tuple ke andar list
t = (1, [2, 3])
try:
    t[1] += [4]
except TypeError as e:
    print("Error aaya:", e, "| par list badal gayi:", t)

# Hashable check
for obj in (5, "a", (1, 2), [1], {1: 2}, frozenset([1])):
    try:
        hash(obj)
        print(f"  {obj!r:<12} hashable")
    except TypeError:
        print(f"  {obj!r:<12} NOT hashable")
