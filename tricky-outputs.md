# Tricky Outputs: "Batao output kya aayega?"

Interviewers ye bahut poochte hain. **Pehle khud guess kar, phir jawab khol.**
Saare jawab `python3 tools/check_tricky.py` se verify hote hain.

---

### 1. Mutable default argument

```python
def add(item, bucket=[]):
    bucket.append(item)
    return bucket

print(add(1))
print(add(2))
print(add(3, []))
print(add(4))
```

<details><summary>Output</summary>

```text
[1]
[1, 2]
[3]
[1, 2, 4]
```

Default list function **define hote waqt ek baar** banti hai aur har call mein wahi share hoti hai. `add(3, [])` ne apni nayi list di, isliye wo alag rahi.
</details>

### 2. List multiplication

```python
grid = [[0] * 3] * 3
grid[0][0] = 1
print(grid)
```

<details><summary>Output</summary>

```text
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]
```

`* 3` ne **same inner list ke 3 references** banaye. Fix: `[[0] * 3 for _ in range(3)]`.
</details>

### 3. Late binding closures

```python
funcs = [lambda: i for i in range(3)]
print([f() for f in funcs])
funcs = [lambda i=i: i for i in range(3)]
print([f() for f in funcs])
```

<details><summary>Output</summary>

```text
[2, 2, 2]
[0, 1, 2]
```

Lambda `i` ki value **call ke time** dekhta hai, tab tak loop khatam aur `i = 2`. Default argument value **define ke time** fix ho jaati hai.
</details>

### 4. `is` vs `==`

```python
a = [1, 2]
b = [1, 2]
c = a
print(a == b, a is b, a is c)
x = 256
y = 256
print(x is y)
```

<details><summary>Output</summary>

```text
True False True
True
```

`==` value, `is` identity. -5 se 256 tak ke ints CPython cache karta hai, isliye `x is y` True. Iske bahar ke numbers pe bharosa mat karo; numbers/strings ke liye hamesha `==`.
</details>

### 5. Shallow copy

```python
import copy
a = [[1, 2], [3, 4]]
b = a.copy()
c = copy.deepcopy(a)
a[0].append(99)
a.append([5])
print(b)
print(c)
```

<details><summary>Output</summary>

```text
[[1, 2, 99], [3, 4]]
[[1, 2], [3, 4]]
```

Shallow copy: bahar ki list nayi (isliye `[5]` b mein nahi aaya), par andar ki lists same (isliye 99 aa gaya). Deep copy poori tarah alag.
</details>

### 6. Tuple ke andar list

```python
t = (1, [2, 3])
t[1].append(4)
print(t)
try:
    t[1] += [5]
except TypeError as e:
    print("TypeError")
print(t)
```

<details><summary>Output</summary>

```text
(1, [2, 3, 4])
TypeError
(1, [2, 3, 4, 5])
```

Famous trick: `t[1] += [5]` pehle list ko in-place extend karta hai (kaamyab), **phir** tuple mein assign karne ki koshish karta hai (fail). Isliye error bhi aaya aur list bhi badal gayi.
</details>

### 7. Class attribute shared

```python
class Team:
    members = []
    def add(self, name):
        self.members.append(name)

a, b = Team(), Team()
a.add("Ravi")
b.add("Neha")
print(a.members)
```

<details><summary>Output</summary>

```text
['Ravi', 'Neha']
```

`members` **class attribute** hai, saare objects ek hi list share karte hain. Fix: `__init__` mein `self.members = []`.
</details>

### 8. Class attribute shadowing

```python
class Counter:
    count = 0

a, b = Counter(), Counter()
a.count += 1
print(a.count, b.count, Counter.count)
```

<details><summary>Output</summary>

```text
1 0 0
```

`a.count += 1` ne `a` pe ek **naya instance attribute** bana diya jo class attribute ko chhupa deta hai. Class wala 0 hi raha. (Int immutable hai, isliye ye Q7 se alag behave karta hai.)
</details>

### 9. Generator ek baar hi chalta hai

```python
gen = (x * x for x in range(3))
print(list(gen))
print(list(gen))
print(sum(x for x in range(4)))
```

<details><summary>Output</summary>

```text
[0, 1, 4]
[]
6
```

Generator khatam (exhaust) hone ke baad khaali rehta hai.
</details>

### 10. `finally` return ko override karta hai

```python
def f():
    try:
        return "try"
    finally:
        return "finally"

def g():
    try:
        1 / 0
    except ZeroDivisionError:
        return "except"
    else:
        return "else"
    finally:
        print("cleanup")

print(f())
print(g())
```

<details><summary>Output</summary>

```text
finally
cleanup
except
```

`finally` hamesha chalta hai, aur agar wahan `return` hai to wo jeet jaata hai. (Python 3.14 isko warning deta hai; real code mein `finally` mein `return` mat likho.)
</details>

### 11. MRO: diamond

```python
class A:
    def hi(self): return "A"
class B(A):
    def hi(self): return "B" + super().hi()
class C(A):
    def hi(self): return "C" + super().hi()
class D(B, C):
    pass

print(D().hi())
print([k.__name__ for k in D.__mro__])
```

<details><summary>Output</summary>

```text
BCA
['D', 'B', 'C', 'A', 'object']
```

`super()` parent ko nahi, **MRO mein agli class** ko call karta hai. B ke andar `super()` → C (A nahi!), kyunki D ka MRO D → B → C → A hai.
</details>

### 12. `__eq__` without `__hash__`

```python
class P:
    def __init__(self, x): self.x = x
    def __eq__(self, other): return self.x == other.x

print(P(1) == P(1))
try:
    print({P(1)})
except TypeError:
    print("unhashable")
```

<details><summary>Output</summary>

```text
True
unhashable
```

`__eq__` define karte hi Python `__hash__ = None` kar deta hai. Set/dict key ke liye `__hash__` bhi define karo (jaise `hash(self.x)`), ya `@dataclass(frozen=True)` use karo.
</details>

### 13. Dict keys: `1`, `1.0`, `True`

```python
d = {1: "int", 1.0: "float", True: "bool"}
print(d)
print(len(d))
```

<details><summary>Output</summary>

```text
{1: 'bool'}
1
```

`1 == 1.0 == True` aur teeno ka hash same, to ye **ek hi key** hain. Key pehli wali (`1`) rahi, value aakhri wali.
</details>

### 14. Chained comparison

```python
print(1 < 2 < 3)
print(3 > 2 > 1 == 1)
print((3 > 2) > 1)
print(False == False in [False])
```

<details><summary>Output</summary>

```text
True
True
False
True
```

`a < b < c` = `a < b and b < c`. Teesre mein brackets ki wajah se `True > 1` → `1 > 1` → False. Chautha: `False == False and False in [False]`.
</details>

### 15. `nonlocal`

```python
def outer():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    return inc

c = outer()
c(); c()
print(c())
```

<details><summary>Output</summary>

```text
3
```

Closure `count` ko yaad rakhta hai. `nonlocal` ke bina `count += 1` pe `UnboundLocalError` aata.
</details>

### 16. Slicing never errors

```python
a = [1, 2, 3]
print(a[5:10])
print(a[-100:2])
print(a[::-1][:2])
print("python"[1::2])
```

<details><summary>Output</summary>

```text
[]
[1, 2]
[3, 2]
yhn
```

Indexing (`a[5]`) range ke bahar error deta hai, slicing nahi.
</details>

### 17. `sort()` returns None

```python
nums = [3, 1, 2]
result = nums.sort()
print(result, nums)
print(sorted("bca"))
```

<details><summary>Output</summary>

```text
None [1, 2, 3]
['a', 'b', 'c']
```
</details>

### 18. Integer division & rounding

```python
print(7 // 2, -7 // 2, 7 % 3, -7 % 3)
print(round(2.5), round(3.5), round(2.675, 2))
print(0.1 + 0.2 == 0.3)
```

<details><summary>Output</summary>

```text
3 -4 1 2
2 4 2.67
False
```

`//` floor karta hai (neeche ki taraf, -3.5 → -4). `round` "banker's rounding" (barabar duri pe even). Float binary mein exact nahi hota; compare ke liye `math.isclose`.
</details>

### 19. Modifying list while iterating

```python
nums = [1, 2, 2, 3, 4]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)
```

<details><summary>Output</summary>

```text
[1, 2, 3]
```

Remove karne se elements khisak jaate hain aur loop ek element skip kar deta hai. Fix: `nums = [n for n in nums if n % 2]`.
</details>

### 20. `*` unpacking

```python
first, *middle, last = [1, 2, 3, 4, 5]
print(first, middle, last)
a, b = b, a = 1, 2
print(a, b)
print(*[1, 2, 3], sep="-")
```

<details><summary>Output</summary>

```text
1 [2, 3, 4] 5
2 1
1-2-3
```

Doosra tricky hai: chained assignment left se right: pehle `a, b = (1, 2)`, phir `b, a = (1, 2)` → b=1, a=2.
</details>

### 21. `__str__` vs `__repr__`

```python
class Money:
    def __init__(self, amt): self.amt = amt
    def __repr__(self): return f"Money({self.amt})"
    def __str__(self): return f"Rs {self.amt}"

m = Money(50)
print(m)
print([m])
print(f"{m!r}")
```

<details><summary>Output</summary>

```text
Rs 50
[Money(50)]
Money(50)
```

`print(obj)` → `__str__`. Container ke andar → har element ka `__repr__`.
</details>

### 22. Decorator order

```python
def bold(f):
    return lambda: "<b>" + f() + "</b>"
def italic(f):
    return lambda: "<i>" + f() + "</i>"

@bold
@italic
def hi():
    return "hi"

print(hi())
```

<details><summary>Output</summary>

```text
<b><i>hi</i></b>
```

Neeche wala decorator pehle lagta hai: `hi = bold(italic(hi))`.
</details>

### 23. `global` trap

```python
x = 10
def f():
    print(x)
def g():
    try:
        print(x)
        x = 5
    except UnboundLocalError:
        print("UnboundLocalError")

f()
g()
```

<details><summary>Output</summary>

```text
10
UnboundLocalError
```

Function mein kahin bhi `x = ...` hai to Python `x` ko **poore function ke liye local** maan leta hai, assignment se pehle wali line pe bhi.
</details>

### 24. `and` / `or` return values

```python
print(0 or "default")
print("" and "never")
print([] or {} or None)
print(3 and 5)
```

<details><summary>Output</summary>

```text
default
(empty line)
None
5
```

`or` pehla truthy (ya aakhri) value lautata hai, `and` pehla falsy (ya aakhri). Ye True/False nahi, **asli value** lautate hain. (Doosri line pe khaali string print hoti hai.)
</details>
