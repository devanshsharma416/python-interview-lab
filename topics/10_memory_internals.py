"""10: Memory management aur CPython internals.

Chala:  python3 topics/10_memory_internals.py

SUMMARY:
  - Sab kuch object hai; har object ka id (identity), type, value.
  - Memory: private heap. Chhote objects ke liye pymalloc.
  - Garbage collection = reference counting (main) + cyclic GC (cycles ke liye, generational).
  - .py -> bytecode (.pyc, __pycache__) -> Python Virtual Machine interpret karti hai.
"""

import dis
import gc
import sys
import weakref

# ---------------------------------------------------------------
# 1. Reference counting
# ---------------------------------------------------------------
data = []
base = sys.getrefcount(data)       # getrefcount khud ek temporary reference jodta hai
alias = data
assert sys.getrefcount(data) == base + 1
del alias                          # del naam hatata hai, object nahi
assert sys.getrefcount(data) == base
# Count 0 hote hi object turant free ho jaata hai (CPython)

# ---------------------------------------------------------------
# 2. Reference cycles -> cyclic GC
# ---------------------------------------------------------------
class Node:
    def __init__(self, name):
        self.name = name
        self.other = None

freed = []
a, b = Node("a"), Node("b")
a.other, b.other = b, a            # cycle: refcount kabhi 0 nahi hoga
weakref.finalize(a, freed.append, "a")
del a, b                           # naam gaye, par cycle ki wajah se object zinda
assert freed == []
gc.collect()                       # cycle detector ne pakda
assert freed == ["a"]
assert len(gc.get_threshold()) == 3     # 3 generations (0,1,2): naye objects zyada baar check

# ---------------------------------------------------------------
# 3. weakref: reference jo object ko zinda nahi rakhta (caches, observers)
# ---------------------------------------------------------------
class Big:
    pass

obj = Big()
ref = weakref.ref(obj)
assert ref() is obj
del obj
assert ref() is None               # object chala gaya

cache = weakref.WeakValueDictionary()
item = Big()
cache["k"] = item
assert "k" in cache
del item
assert "k" not in cache            # apne aap saaf: memory leak nahi

# ---------------------------------------------------------------
# 4. Sizes: getsizeof SHALLOW size deta hai
# ---------------------------------------------------------------
assert sys.getsizeof([1, 2, 3]) < sys.getsizeof([1, 2, 3, 4, 5, 6, 7, 8])
nested = [[0] * 1000]
assert sys.getsizeof(nested) < 100       # andar ki badi list count nahi hui
assert sys.getsizeof(()) < sys.getsizeof([])   # tuple list se halka

# List over-allocation: append amortized O(1) kyun hai
sizes = set()
lst = []
for i in range(20):
    lst.append(i)
    sizes.add(sys.getsizeof(lst))
assert len(sizes) < 20                   # har append pe resize nahi hota, chunks mein badhta hai

# ---------------------------------------------------------------
# 5. Interning & caching (implementation details, bharosa mat karo)
# ---------------------------------------------------------------
x = int("100")
y = int("100")
assert x is y                            # -5..256 cached
s1 = sys.intern("hello world!")
s2 = sys.intern("hello world!")
assert s1 is s2                          # manually interned strings

# ---------------------------------------------------------------
# 6. Bytecode
# ---------------------------------------------------------------
def add(a, b):
    return a + b

ops = [ins.opname for ins in dis.get_instructions(add)]
assert "RETURN_VALUE" in ops
assert add.__code__.co_varnames == ("a", "b")
# dis.dis(add) chala ke dekh: Python andar kya instructions chalata hai

# ---------------------------------------------------------------
# 7. Memory bachane ke tareeke
#    - generators (lazy) instead of lists
#    - __slots__ bahut saare objects ke liye (topics/07)
#    - array module / numpy for numbers
#    - tracemalloc se leak dhundho:
# ---------------------------------------------------------------
import tracemalloc
tracemalloc.start()
waste = [str(i) * 10 for i in range(10_000)]
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
assert peak > 100_000

# Common leak sources: global lists/dicts jo badhte rahen, unbounded lru_cache,
# callbacks/closures jo bade objects pakde rahen.

print("10_memory_internals: all checks passed")
