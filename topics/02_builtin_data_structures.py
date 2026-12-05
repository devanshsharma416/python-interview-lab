"""02: Built-in data structures: list, tuple, dict, set, str + time complexity.

Chala:  python3 topics/02_builtin_data_structures.py
"""

# ---------------------------------------------------------------
# COMPLEXITY TABLE (interview mein yaad hona chahiye)
#
#  list:  x[i] O(1) | append O(1) amortized | pop() O(1) | pop(0)/insert(0) O(n)
#         `in` O(n) | sort O(n log n) | slicing x[a:b] O(b-a)
#  dict:  get/set/del/`in` O(1) average, O(n) worst (collisions)
#  set:   add/remove/`in` O(1) average | union O(len a + len b) | intersection O(min)
#  str:   immutable; s + t O(len); "".join(parts) O(total)
# ---------------------------------------------------------------

# ---------------- LIST ----------------
nums = [5, 3, 8]
nums.append(1)               # end pe
nums.extend([9, 2])          # multiple add
nums.insert(0, 7)            # O(n): sab elements khisakte hain
assert nums == [7, 5, 3, 8, 1, 9, 2]
assert nums.pop() == 2       # last
assert nums.pop(0) == 7      # first, O(n)
nums.remove(8)               # pehli occurrence, value se (nahi mila to ValueError)
assert nums == [5, 3, 1, 9]
assert nums.index(1) == 2

# sort() in-place aur None lautata hai; sorted() naya list
assert nums.sort() is None and nums == [1, 3, 5, 9]
words = ["banana", "Apple", "cherry"]
assert sorted(words) == ["Apple", "banana", "cherry"]           # uppercase pehle (ASCII)
assert sorted(words, key=str.lower) == ["Apple", "banana", "cherry"]
assert sorted(words, key=len, reverse=True) == ["banana", "cherry", "Apple"]   # stable sort

# Multi-key sort: score desc, phir name asc
people = [("ravi", 90), ("amit", 95), ("neha", 90)]
assert sorted(people, key=lambda p: (-p[1], p[0])) == [("amit", 95), ("neha", 90), ("ravi", 90)]

# Slicing: [start:stop:step], stop exclusive, kabhi IndexError nahi
a = [0, 1, 2, 3, 4, 5]
assert a[1:4] == [1, 2, 3]
assert a[::-1] == [5, 4, 3, 2, 1, 0]
assert a[::2] == [0, 2, 4]
assert a[-2:] == [4, 5]
assert a[10:20] == []

# Comprehensions
squares = [x * x for x in range(5) if x % 2 == 0]
assert squares == [0, 4, 16]
matrix = [[1, 2], [3, 4]]
assert [n for row in matrix for n in row] == [1, 2, 3, 4]     # flatten (loops ka order same)
assert [list(col) for col in zip(*matrix)] == [[1, 3], [2, 4]] # transpose

# ---------------- TUPLE ----------------
point = (3, 4)
x, y = point                                  # unpacking
first, *rest = (1, 2, 3, 4)
assert rest == [2, 3, 4]                      # star hamesha list deta hai
single = (5,)                                 # comma zaroori! (5) sirf int hai
assert isinstance(single, tuple) and not isinstance((5), tuple)
a1, b1 = 1, 2
a1, b1 = b1, a1                               # swap bina temp
assert (a1, b1) == (2, 1)

# ---------------- DICT ----------------
d = {"a": 1, "b": 2}
d["c"] = 3
assert list(d) == ["a", "b", "c"]             # insertion order (3.7+)
assert d.get("z") is None and d.get("z", 0) == 0
assert d.setdefault("d", 4) == 4              # nahi hai to set karke lautao
assert d.pop("d") == 4
assert {**d, "a": 100} == {"a": 100, "b": 2, "c": 3}   # merge (right wins)
assert (d | {"e": 5})["e"] == 5               # 3.9+ merge operator

for key, value in d.items():                  # keys(), values(), items() = views (live)
    pass

inverted = {v: k for k, v in d.items()}       # dict comprehension
assert inverted[1] == "a"
assert dict(zip(["x", "y"], [1, 2])) == {"x": 1, "y": 2}

# Iterate karte waqt dict ka size nahi badal sakte
try:
    for k in d:
        d["new"] = 1
    raise AssertionError
except RuntimeError:
    pass
d.pop("new", None)

# Keys hashable honi chahiye
try:
    {[1, 2]: "x"}
    raise AssertionError
except TypeError:
    pass

# 1, 1.0, True same key (equal + same hash)
assert len({1: "a", 1.0: "b", True: "c"}) == 1

# ---------------- SET ----------------
s1 = {1, 2, 3}
s2 = {3, 4}
assert s1 | s2 == {1, 2, 3, 4}       # union
assert s1 & s2 == {3}                # intersection
assert s1 - s2 == {1, 2}             # difference
assert s1 ^ s2 == {1, 2, 4}          # symmetric difference
assert {1, 2} <= s1                  # subset
empty = set()                        # {} khaali DICT hai, set nahi!
assert type({}) is dict
fs = frozenset([1, 2])               # immutable set, dict key ban sakta hai
assert {fs: "ok"}[frozenset([2, 1])] == "ok"

# Order bachate hue duplicates hatao
assert list(dict.fromkeys([3, 1, 3, 2, 1])) == [3, 1, 2]

# ---------------- STRING ----------------
text = "  Hello, World  "
assert text.strip() == "Hello, World"
assert "a,b,,c".split(",") == ["a", "b", "", "c"]
assert "a b  c".split() == ["a", "b", "c"]          # bina arg: whitespace pe, khaali hata deta hai
assert "-".join(["2026", "12", "05"]) == "2026-12-05"
assert "hello"[::-1] == "olleh"
assert "Hello".lower() == "hello" and "abc".upper() == "ABC"
assert "hello world".title() == "Hello World"
assert "abc".startswith("ab") and "data.csv".endswith(".csv")
assert "banana".count("a") == 3 and "banana".find("n") == 2 and "banana".find("z") == -1
assert "a1".isalnum() and "123".isdigit() and "abc".isalpha()
assert ord("a") == 97 and chr(98) == "b"
name, score = "Ravi", 92.456
assert f"{name:>6}|{score:.1f}|{1234567:,}" == "  Ravi|92.5|1,234,567"

# Loop mein string jodna O(n^2); join O(n)
parts = []
for i in range(5):
    parts.append(str(i))
assert "".join(parts) == "01234"

# ---------------- Useful built-ins ----------------
assert list(enumerate("ab", start=1)) == [(1, "a"), (2, "b")]
assert list(zip([1, 2, 3], "ab")) == [(1, "a"), (2, "b")]       # chhote pe ruk jaata hai
assert any(x > 2 for x in [1, 3]) and all(x > 0 for x in [1, 3])
assert max(["aa", "b", "ccc"], key=len) == "ccc"
assert sum([[1], [2]], []) == [1, 2]
assert divmod(17, 5) == (3, 2)
assert list(map(int, "123")) == [1, 2, 3]
assert list(filter(None, [0, 1, "", "a"])) == [1, "a"]
assert list(reversed([1, 2, 3])) == [3, 2, 1]

print("02_builtin_data_structures: all checks passed")
