"""05: Iterables, iterators, generators, itertools.

Chala:  python3 topics/05_iterators_generators.py
"""

import itertools
import sys

# ---------------------------------------------------------------
# 1. Iterable vs iterator
#    Iterable: iter(x) chal sake (__iter__). list, str, dict, file...
#    Iterator: __iter__ + __next__, state rakhta hai, EK BAAR chalta hai.
# ---------------------------------------------------------------
nums = [1, 2, 3]
it = iter(nums)
assert next(it) == 1 and next(it) == 2 and next(it) == 3
try:
    next(it)
    raise AssertionError
except StopIteration:
    pass
assert next(iter([]), "default") == "default"

# for loop andar se yahi karta hai:
#   it = iter(obj); while True: try: x = next(it) except StopIteration: break

# ---------------------------------------------------------------
# 2. Custom iterator class
# ---------------------------------------------------------------
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

assert list(Countdown(3)) == [3, 2, 1]

# Iterable (reusable) vs iterator (one-shot): __iter__ har baar NAYA iterator de
class Range2:
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        return iter(range(self.n))   # ya generator: yield from range(self.n)

r = Range2(3)
assert list(r) == [0, 1, 2] and list(r) == [0, 1, 2]   # dobara chalta hai

# ---------------------------------------------------------------
# 3. Generators: yield wala function -> lazy iterator
# ---------------------------------------------------------------
def countdown(n):
    while n > 0:
        yield n          # value do, yahin PAUSE
        n -= 1           # agle next() pe yahan se resume

gen = countdown(3)
assert next(gen) == 3
assert list(gen) == [2, 1]       # bacha hua
assert list(gen) == []           # khatam (exhausted)

def fibonacci():                 # infinite generator: memory O(1)
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

assert list(itertools.islice(fibonacci(), 8)) == [0, 1, 1, 2, 3, 5, 8, 13]

# Generator expression vs list comprehension: memory
big_list = [x for x in range(100_000)]
big_gen = (x for x in range(100_000))
assert sys.getsizeof(big_gen) < 500 < sys.getsizeof(big_list)
assert sum(x * x for x in range(4)) == 14     # function ke andar brackets optional

# yield from: delegate
def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

assert list(flatten([1, [2, [3, [4]]], 5])) == [1, 2, 3, 4, 5]

# Pipeline: har step lazy, ek-ek item pura chain se guzarta hai (badi log files ke liye)
log_lines = ["INFO ok", "ERROR db down", "INFO ok", "ERROR timeout"]
errors = (line for line in log_lines if line.startswith("ERROR"))
messages = (line.split(" ", 1)[1] for line in errors)
assert list(messages) == ["db down", "timeout"]

# Real use: badi file
# def read_large(path):
#     with open(path) as f:
#         for line in f:            # file object khud lazy iterator hai
#             yield line.rstrip("\n")

# send(): generator mein value bhejna (coroutine style)
def running_avg():
    total = count = 0
    avg = None
    while True:
        value = yield avg
        total += value
        count += 1
        avg = total / count

ra = running_avg()
next(ra)                         # prime karna padta hai
assert ra.send(10) == 10 and ra.send(20) == 15

# Generator return value StopIteration.value mein jaati hai
def g():
    yield 1
    return "done"
gg = g()
next(gg)
try:
    next(gg)
except StopIteration as e:
    assert e.value == "done"

# ---------------------------------------------------------------
# 4. itertools: interview favourites
# ---------------------------------------------------------------
assert list(itertools.chain([1, 2], [3])) == [1, 2, 3]
assert list(itertools.chain.from_iterable([[1], [2, 3]])) == [1, 2, 3]
assert list(itertools.islice(itertools.count(10, 5), 3)) == [10, 15, 20]
assert list(itertools.islice(itertools.cycle("ab"), 5)) == ["a", "b", "a", "b", "a"]
assert list(itertools.accumulate([1, 2, 3, 4])) == [1, 3, 6, 10]          # prefix sums
assert list(itertools.product("ab", repeat=2)) == [("a", "a"), ("a", "b"), ("b", "a"), ("b", "b")]
assert len(list(itertools.permutations([1, 2, 3]))) == 6                    # order matters
assert list(itertools.combinations([1, 2, 3], 2)) == [(1, 2), (1, 3), (2, 3)]
assert list(itertools.pairwise([1, 2, 3])) == [(1, 2), (2, 3)]               # 3.10+
assert list(itertools.zip_longest("ab", "x", fillvalue="-")) == [("a", "x"), ("b", "-")]
assert list(itertools.takewhile(lambda x: x < 3, [1, 2, 5, 1])) == [1, 2]
if sys.version_info >= (3, 12):
    assert list(itertools.batched("abcde", 2)) == [("a", "b"), ("c", "d"), ("e",)]  # 3.12+

# groupby: sirf LAGATAAR same keys group karta hai, isliye pehle sort!
data = ["apple", "avocado", "banana", "blueberry", "apricot"]
grouped = {k: list(v) for k, v in itertools.groupby(sorted(data), key=lambda w: w[0])}
assert grouped == {"a": ["apple", "apricot", "avocado"], "b": ["banana", "blueberry"]}
# Run-length encoding
assert "".join(f"{k}{len(list(g))}" for k, g in itertools.groupby("aaabcc")) == "a3b1c2"

print("05_iterators_generators: all checks passed")
