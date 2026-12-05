"""01: Data types, mutability, references, copy.

Chala:  python3 topics/01_data_types_mutability.py
Har assert ek "fact" hai. Sab pass = notes sahi. Koi line badal ke dekh kya tootta hai.
"""

import copy

# ---------------------------------------------------------------
# 1. Variable = naam, object pe label. Assignment COPY nahi karta.
# ---------------------------------------------------------------
a = [1, 2, 3]
b = a                # b aur a SAME list ko point karte hain
b.append(4)
assert a == [1, 2, 3, 4]
assert a is b and id(a) == id(b)

# Immutable object "badla" nahi jaa sakta; naya object banta hai
x = 10
y = x
y += 1               # y ab naye int object ko point karta hai
assert x == 10 and y == 11

s = "hi"
old_id = id(s)
s += "!"             # naya string bana
assert id(s) != old_id

# ---------------------------------------------------------------
# 2. Mutable vs immutable
#    Mutable:   list, dict, set, bytearray, custom objects
#    Immutable: int, float, bool, str, tuple, frozenset, bytes, None
# ---------------------------------------------------------------
try:
    "abc"[0] = "z"
    raise AssertionError("string immutable hona chahiye")
except TypeError:
    pass

# Tuple immutable hai, par andar ka list mutable hi hai
t = (1, [2, 3])
t[1].append(4)
assert t == (1, [2, 3, 4])
try:
    hash(t)          # andar list hai to tuple hashable nahi
    raise AssertionError
except TypeError:
    pass
assert hash((1, 2)) == hash((1, 2))   # sab immutable ho to hashable

# ---------------------------------------------------------------
# 3. == (value) vs is (identity)
# ---------------------------------------------------------------
p = [1, 2]
q = [1, 2]
assert p == q and p is not q
val = None
assert val is None   # None/True/False ke liye `is`, baaki sab ke liye `==`

# Small int caching (-5..256) CPython ka implementation detail hai, bharosa mat karo
n1 = int("256")
n2 = int("256")
assert n1 is n2
# 1000 ke liye `is` False ho sakta hai, isliye numbers ke liye hamesha ==

# ---------------------------------------------------------------
# 4. Pass by object reference (call by sharing)
# ---------------------------------------------------------------
def mutate(lst):
    lst.append("added")      # caller ki list badlegi

def rebind(lst):
    lst = ["new"]            # sirf local naam badla, caller pe asar nahi
    return lst

data = []
mutate(data)
rebind(data)
assert data == ["added"]

# ---------------------------------------------------------------
# 5. Shallow vs deep copy
# ---------------------------------------------------------------
original = [[1, 2], [3, 4]]
shallow = original.copy()            # = list(original) = original[:] = copy.copy(original)
deep = copy.deepcopy(original)

original[0].append(99)
assert shallow[0] == [1, 2, 99]      # andar ki list shared
assert deep[0] == [1, 2]             # poora alag
assert shallow is not original       # bahar ka container naya

# dict bhi same: d.copy() shallow
cfg = {"tags": ["a"]}
cfg2 = cfg.copy()
cfg2["tags"].append("b")
assert cfg["tags"] == ["a", "b"]

# ---------------------------------------------------------------
# 6. [[0]*3]*3 trap
# ---------------------------------------------------------------
bad = [[0] * 3] * 3
bad[0][0] = 1
assert bad == [[1, 0, 0], [1, 0, 0], [1, 0, 0]]   # teeno rows same object

good = [[0] * 3 for _ in range(3)]
good[0][0] = 1
assert good == [[1, 0, 0], [0, 0, 0], [0, 0, 0]]

# ---------------------------------------------------------------
# 7. Mutable default argument (sabse famous bug)
# ---------------------------------------------------------------
def buggy(item, bucket=[]):          # list sirf EK baar bani (def ke time)
    bucket.append(item)
    return bucket

assert buggy(1) == [1]
assert buggy(2) == [1, 2]            # pichli call ka data!

def fixed(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

assert fixed(1) == [1] and fixed(2) == [2]

# ---------------------------------------------------------------
# 8. Truthiness: falsy values
# ---------------------------------------------------------------
for falsy in [0, 0.0, "", [], {}, set(), (), None, False]:
    assert not falsy
assert bool([0]) and bool("0") and bool(" ")   # khaali nahi hain, to truthy

# ---------------------------------------------------------------
# 9. Numbers ke gotchas
# ---------------------------------------------------------------
assert 7 // 2 == 3 and -7 // 2 == -4     # floor division (neeche ki taraf)
assert -7 % 3 == 2                       # result ka sign divisor jaisa
assert round(2.5) == 2 and round(3.5) == 4   # banker's rounding
assert 0.1 + 0.2 != 0.3
import math
assert math.isclose(0.1 + 0.2, 0.3)
assert 2 ** 100 > 10 ** 30               # int ki koi limit nahi (arbitrary precision)

# INTERVIEW QUESTIONS
# 1. Python mein argument passing kaise hoti hai?      -> section 4
# 2. Shallow vs deep copy, example ke saath?           -> section 5
# 3. Mutable default argument ka bug aur fix?          -> section 7
# 4. Tuple immutable hai to t[1].append kaise chala?   -> section 2

print("01_data_types_mutability: all checks passed")
