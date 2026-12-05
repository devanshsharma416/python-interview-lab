# Python: 30-Minute Revision

> Interview se pehle sirf ye file. Har section ke saath topic file ka naam hai, detail chahiye to wahan ja.

---

## 1. Mutability & references (5 min) · `topics/01`

| Mutable | Immutable |
|---|---|
| list, dict, set, bytearray, custom objects | int, float, str, tuple, frozenset, bytes, bool, None |

- Python mein **variable = naam jo object ko point karta hai**. Assignment copy nahi karta.
- Function argument passing = **"pass by object reference"** (call by sharing). Mutable object andar badla to bahar dikhega; naam ko reassign kiya to nahi.
- `==` value compare, `is` identity (same object?). `None` ke liye hamesha `is None`.
- Small ints (-5 se 256) aur kuch strings cached/interned hote hain, isliye `is` kabhi-kabhi "galti se" True deta hai. Bharosa mat karo.
- **Shallow copy** (`list(x)`, `x[:]`, `copy.copy`): bahar ka naya, andar ke objects same. **Deep copy** (`copy.deepcopy`): poora naya.
- `[[0]*3]*3` → teeno rows **same list**. Sahi: `[[0]*3 for _ in range(3)]`.
- **Mutable default argument bug:** `def f(x=[])` → list ek baar bani, har call share. Fix: `x=None` phir `if x is None: x = []`.
- Tuple immutable hai par uske andar list ho to list badal sakti hai. Aisa tuple hashable nahi.

## 2. Data structures & complexity (4 min) · `topics/02`, `topics/03`

| Operation | list | dict / set | deque |
|---|---|---|---|
| index `x[i]` | O(1) | – | O(n) |
| append / pop end | O(1)* | – | O(1) |
| insert/pop **front** | **O(n)** | – | **O(1)** |
| `in` (search) | **O(n)** | **O(1)** avg | O(n) |
| get/set by key | – | O(1) avg | – |

- dict **insertion order** maintain karta hai (3.7+ guarantee). Keys **hashable** honi chahiye.
- set: unique, unordered, O(1) membership. `a | b`, `a & b`, `a - b`, `a ^ b`.
- `sorted()` naya list deta hai; `.sort()` in-place, `None` return. Dono **stable**, Timsort, O(n log n).
- `collections`: **Counter** (gino), **defaultdict** (missing key pe default), **deque** (dono taraf O(1)), **OrderedDict** (`move_to_end`, LRU), **namedtuple**.
- `heapq` = **min-heap**. Max-heap ke liye negative push. Top-k: `heapq.nlargest(k, x)`.
- `bisect`: sorted list mein binary search / insert position.

## 3. Functions, closures, decorators (5 min) · `topics/04`

- Functions **first-class objects**: variable mein rakho, pass karo, return karo.
- `*args` → tuple of extra positional; `**kwargs` → dict of extra keyword.
- **LEGB** scope: Local → Enclosing → Global → Built-in. Bahar ka variable badalna: `global` / `nonlocal`.
- **Closure:** inner function jo enclosing scope ke variable yaad rakhe, outer function khatam hone ke baad bhi.
- **Late binding trap:** `[lambda: i for i in range(3)]` → sab `2` return. Fix: `lambda i=i: i`.
- **Decorator** = function jo function le aur naya function lauta de. `@deco` = `f = deco(f)`.
  ```python
  def timer(func):
      @functools.wraps(func)          # naam/docstring bachata hai
      def wrapper(*args, **kwargs):
          start = time.perf_counter()
          result = func(*args, **kwargs)
          print(time.perf_counter() - start)
          return result
      return wrapper
  ```
- Argument wala decorator = **3 levels**: `def retry(n): def deco(func): def wrapper(...)`.
- `functools.lru_cache` / `cache`: memoization. `functools.partial`: kuch args pehle se fix.

## 4. Iterators & generators (3 min) · `topics/05`

- **Iterable**: jispe `iter()` chale (`__iter__`). **Iterator**: `__next__` hai, khatam pe `StopIteration`. Iterator **ek baar** hi chalta hai.
- **Generator**: `yield` wala function → lazy iterator. Memory O(1), values maang pe banti hain.
- Generator expression `(x*x for x in data)` vs list comprehension `[...]`: pehla lazy, doosra poori list memory mein.
- `yield from sub_gen` → delegate.
- Use case: badi file line-by-line, infinite sequences, pipelines.
- `itertools`: `chain`, `islice`, `groupby` (pehle sort!), `product`, `permutations`, `combinations`, `accumulate`, `count`, `cycle`.

## 5. OOP (7 min) · `topics/06`, `topics/07`

**4 pillars:**
- **Encapsulation:** data + methods ek saath; `_x` = convention "internal", `__x` = **name mangling** (`_Class__x`), private nahi.
- **Abstraction:** `abc.ABC` + `@abstractmethod` → bina implement kiye object nahi banega.
- **Inheritance:** `class B(A)`, `super().__init__()`.
- **Polymorphism:** same method naam, alag behaviour. Python mein **duck typing**: "quack karta hai to duck hai".

**Methods:**
| | Pehla arg | Use |
|---|---|---|
| instance method | `self` | object ka data |
| `@classmethod` | `cls` | alternative constructors (`from_json`) |
| `@staticmethod` | kuch nahi | utility, class se juda hua |
| `@property` | `self` | getter/setter validation ke saath, attribute jaisa access |

- **Class attribute** sab objects mein shared; instance attribute per object. Mutable class attribute = shared bug.
- **MRO** (Method Resolution Order): multiple inheritance mein method kis order mein dhoondha jaaye. **C3 linearization**. `Class.__mro__` / `Class.mro()`. Diamond problem isi se solve hota hai; `super()` MRO mein *agli* class ko call karta hai, zaroori nahi parent ko.
- `__new__` object **banata** hai (pehle), `__init__` **initialize** karta hai (baad mein). Singleton / immutable subclass mein `__new__`.

**Dunder methods (sabse zyada pooche jaate):**
- `__repr__` (developer ke liye, unambiguous) vs `__str__` (user ke liye). `print` → `__str__`, fallback `__repr__`.
- `__eq__` override kiya to `__hash__` **None** ho jaata hai (object unhashable). Dono saath define karo agar dict key/set mein chahiye.
- `__lt__` → sorting; `functools.total_ordering` baaki comparisons bana deta hai.
- `__len__`, `__getitem__`, `__contains__`, `__iter__` → container jaisa behaviour.
- `__call__` → object ko function ki tarah call karo.
- `__enter__` / `__exit__` → context manager.
- `__add__`, `__mul__` → operator overloading.

- **`@dataclass`**: `__init__`, `__repr__`, `__eq__` auto. `frozen=True` → immutable + hashable. `field(default_factory=list)` mutable defaults ke liye. `order=True` → comparison.
- **`__slots__`**: `__dict__` nahi banta → kam memory, tez access, naye attributes add nahi kar sakte.
- **Composition over inheritance:** "has-a" relation zyada flexible hai "is-a" se.
- **Metaclass:** class ki class (`type`). Class banne ka tareeka control karta hai. Rarely needed; `__init_subclass__` aksar kaafi hai.

## 6. Context managers & exceptions (2 min) · `topics/08`

- `with` → setup + guaranteed cleanup, exception aaye tab bhi. `__exit__` True return kare to exception **dab** jaata hai.
- `contextlib.contextmanager` → `yield` se upar setup, neeche cleanup (try/finally mein).
- `try / except / else / finally`: `else` tab chalta hai jab koi exception **nahi** aaya; `finally` hamesha.
- Specific exception pakdo, bare `except:` nahi (KeyboardInterrupt bhi pakad leta hai).
- `raise NewError(...) from e` → original cause chain mein rehta hai.
- Custom exception: `class MyError(Exception): pass`.
- **EAFP** (try karo, fail pe sambhalo) Pythonic hai; **LBYL** (pehle check karo) bhi theek, race conditions mein EAFP better.

## 7. Concurrency (3 min) · `topics/09`

- **GIL** (CPython): ek waqt pe ek hi thread Python bytecode chalata hai.
- **I/O-bound** (network, disk, API calls) → **threading** ya **asyncio** (wait ke time GIL chhoot jaata hai).
- **CPU-bound** (calculation) → **multiprocessing** (alag process, alag GIL, asli parallelism).
- **asyncio**: single thread, event loop, `async def` + `await`; hazaaron connections ke liye. `asyncio.gather` se parallel await.
- `concurrent.futures`: `ThreadPoolExecutor` / `ProcessPoolExecutor`, same API.
- Race condition → `threading.Lock`.
- (3.13+ mein experimental "free-threaded" build bhi hai jisme GIL hata sakte hain. Bonus point.)

## 8. Memory & internals (2 min) · `topics/10`

- CPython: **reference counting** (count 0 → turant free) + **cyclic garbage collector** (cycles ke liye, `gc` module).
- `sys.getrefcount`, `sys.getsizeof` (shallow size), `id()` (identity).
- `.py` → **bytecode** (`.pyc`) → PVM interpret karta hai. `dis` module bytecode dikhata hai.
- `is` ke liye interning; string concat loop mein slow → `"".join(list)`.
- Generators, `__slots__`, `array`/numpy → memory bachate hain.

## 9. Modern Python (1 min) · `topics/11`

- Type hints: `list[int]`, `dict[str, int]`, `int | None`, `Optional`, `TypeVar`, `Protocol` (structural typing). Runtime pe enforce nahi hote; mypy check karta hai.
- `match`/`case` (3.10): structural pattern matching.
- Walrus `:=`: assign + use ek expression mein.
- f-strings: `f"{x=}"`, `f"{n:,}"`, `f"{pi:.2f}"`.

---

## 10. Coding interview ke Python tricks (2 min)

```python
Counter(s).most_common(k)              # top-k frequent
sorted(items, key=lambda x: (-x[1], x[0]))   # multi-key sort
dict(zip(keys, values))                # 2 lists → dict
{v: k for k, v in d.items()}           # dict invert
seen = set(); dupes = {x for x in a if x in seen or seen.add(x)}
list(dict.fromkeys(a))                 # duplicates hatao, order bachao
a[::-1]                                # reverse
"".join(reversed(s))                   # string reverse
any(...), all(...)                     # short-circuit
enumerate(a, start=1)                  # index + value
for a, b in zip(x, y, strict=True)     # length mismatch pe error (3.10)
heapq.heappush(h, (priority, item))    # tuple ka pehla element priority
deque(maxlen=k)                        # sliding window, last k items
float("inf")                           # min/max ke liye starting value
divmod(a, b)                           # (quotient, remainder)
```

**Problem solving checklist (bol ke):** samjho + examples → brute force + complexity → optimize (hash map? two pointers? sliding window? heap? sort?) → code → dry run → edge cases (empty, ek element, duplicates, negative, bada input).

---

## 11. Top 25 one-line jawab

1. **List vs tuple?** List mutable, tuple immutable + hashable (agar andar sab hashable) + thoda tez/kam memory.
2. **dict ka time complexity?** Hash table: get/set/in average O(1), worst O(n).
3. **Shallow vs deep copy?** Shallow andar ke objects share, deep sab naya.
4. **`is` vs `==`?** Identity vs equality.
5. **Mutable default arg?** Ek baar banta hai, sab calls share. `None` use karo.
6. **Decorator?** Function ko wrap karke behaviour add karna bina code badle.
7. **`functools.wraps` kyun?** Original function ka naam/docstring bachata hai.
8. **Generator vs list?** Lazy vs eager; memory O(1) vs O(n); ek baar iterate.
9. **Iterator vs iterable?** Iterable se iterator milta hai; iterator `__next__` rakhta hai.
10. **`*args/**kwargs`?** Variable positional (tuple) / keyword (dict) args.
11. **Closure?** Inner function jo bahar ke variables yaad rakhe.
12. **GIL?** Ek waqt ek thread bytecode; CPU-bound ke liye multiprocessing.
13. **Thread vs process vs async?** I/O → thread/async; CPU → process.
14. **`__init__` vs `__new__`?** `__new__` banata, `__init__` set karta.
15. **classmethod vs staticmethod?** `cls` milta hai vs kuch nahi milta.
16. **MRO?** Multiple inheritance mein lookup order, C3 algorithm.
17. **`super()`?** MRO mein agli class ka method.
18. **`__repr__` vs `__str__`?** Developer vs user.
19. **`__eq__` ke saath `__hash__`?** `__eq__` override kiya to hash None; set/dict ke liye dono chahiye.
20. **dataclass?** Boilerplate (`__init__`, `__repr__`, `__eq__`) auto.
21. **`__slots__`?** Fixed attributes, kam memory.
22. **Context manager?** `with` mein setup/cleanup guarantee.
23. **Python memory management?** Ref counting + cyclic GC + private heap.
24. **Duck typing?** Type nahi, behaviour dekho.
25. **Pythonic code?** Readable, comprehensions, `with`, EAFP, built-ins (`enumerate`, `zip`, `any`).
