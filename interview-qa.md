# Python Interview Q&A (self-test)

**Tareeka:** sawaal padh, jawab **bol ke** de (30-60 sec), phir khol ke compare kar. Jo atke, uske aage ❌ laga aur 2 din baad dobara.

---

## A. Basics & data types

<details><summary><b>1. Python interpreted hai ya compiled?</b></summary>

Dono. Source `.py` pehle **bytecode** (`.pyc`) mein compile hota hai, phir Python Virtual Machine use interpret karti hai. CPython reference implementation hai; PyPy JIT compile karta hai.
</details>

<details><summary><b>2. Mutable aur immutable types kaun se hain? Fark kyun padta hai?</b></summary>

Mutable: list, dict, set, custom objects. Immutable: int, float, str, tuple, frozenset, bytes. Fark: (1) sirf immutable (hashable) cheezein dict key / set element ban sakti hain, (2) mutable object function mein pass karke badla to caller ko dikhega, (3) shared references wale bugs mutable mein hote hain.
</details>

<details><summary><b>3. Python mein argument passing kaise hoti hai?</b></summary>

"Pass by object reference" / call by sharing. Function ko object ka reference milta hai. Mutable object ko andar modify kiya → bahar dikhega. Parameter naam ko naya object assign kiya → bahar asar nahi.
</details>

<details><summary><b>4. Shallow copy vs deep copy?</b></summary>

Shallow (`copy.copy`, `list[:]`, `.copy()`): naya container, andar ke objects same references. Deep (`copy.deepcopy`): recursively sab naya. Nested mutable data ho to deep copy chahiye.
</details>

<details><summary><b>5. List vs tuple: kab kya?</b></summary>

List: mutable, badalne wala data. Tuple: immutable, fixed record (coordinates, DB row), dict key ban sakta hai, thoda kam memory, "ye data nahi badlega" ka signal.
</details>

<details><summary><b>6. dict andar se kaise kaam karta hai?</b></summary>

Hash table. Key ka `hash()` nikaal ke slot dhundhta hai; collision pe open addressing (probing). Average O(1) get/set/delete. 3.7+ insertion order guaranteed (compact dict design). Keys hashable aur `__eq__` consistent honi chahiye.
</details>

<details><summary><b>7. Hashable kya hota hai?</b></summary>

Object jiska `__hash__` lifetime mein na badle aur `__eq__` ke saath consistent ho (equal objects ka hash equal). Immutable built-ins hashable; list/dict/set nahi.
</details>

<details><summary><b>8. `is` vs `==`?</b></summary>

`==` value equality (`__eq__`), `is` identity (same object, same `id`). `None`, `True`, `False` ke liye `is`; baaki sab ke liye `==`.
</details>

<details><summary><b>9. List comprehension vs `map`/`filter` vs loop?</b></summary>

Comprehension readable aur aam taur pe loop se tez. `map/filter` lazy iterators dete hain. Complex logic ho to normal loop better (readability).
</details>

<details><summary><b>10. String immutable hai to `s += "x"` loop mein kyun slow?</b></summary>

Har baar naya string banta hai → O(n²). `parts.append(...)` phir `"".join(parts)` O(n).
</details>

## B. Functions

<details><summary><b>11. `*args` aur `**kwargs`?</b></summary>

`*args` extra positional args ko tuple mein, `**kwargs` extra keyword args ko dict mein. Call side pe `f(*list, **dict)` unpack karta hai. Wrappers/decorators mein bahut use.
</details>

<details><summary><b>12. Closure kya hai? Example.</b></summary>

Inner function jo enclosing function ke variables yaad rakhe outer return hone ke baad bhi. Example: `make_multiplier(3)` jo `lambda x: x*3` lautaye. Use: decorators, factories, state bina class ke.
</details>

<details><summary><b>13. LEGB rule?</b></summary>

Naam dhundhne ka order: Local → Enclosing → Global → Built-in. `global x` / `nonlocal x` se bahar ke scope ka variable assign kar sakte hain.
</details>

<details><summary><b>14. Decorator kya hai? Ek likh ke dikhao.</b></summary>

Function jo doosra function le, wrapper lautaye jo extra kaam kare (logging, timing, auth, retry, caching). `@functools.wraps(func)` lagao taaki naam/docstring bachen. Code: `topics/04_functions_closures_decorators.py`.
</details>

<details><summary><b>15. Arguments wala decorator kaise banega?</b></summary>

Teen layer: `retry(times)` → `decorator(func)` → `wrapper(*args, **kwargs)`. `@retry(3)` pehle `retry(3)` call karta hai jo asli decorator lautata hai.
</details>

<details><summary><b>16. Class-based decorator?</b></summary>

Class jiska `__init__` func le aur `__call__` wrapper ka kaam kare. State rakhne ke liye useful (call count).
</details>

<details><summary><b>17. `lambda` ki limitations?</b></summary>

Sirf ek expression, statements nahi, naam nahi (debugging mein `<lambda>`). Short key functions ke liye theek.
</details>

<details><summary><b>18. `functools` ke useful tools?</b></summary>

`lru_cache`/`cache` (memoization), `partial` (args fix), `wraps`, `reduce`, `total_ordering`, `singledispatch` (type ke hisaab se function overloading), `cached_property`.
</details>

## C. Iterators & generators

<details><summary><b>19. Iterable vs iterator?</b></summary>

Iterable: `__iter__` deta hai (list, str, dict). Iterator: `__iter__` + `__next__`, state rakhta hai, ek baar chalta hai, khatam pe `StopIteration`. `for` loop andar `iter()` aur `next()` hi karta hai.
</details>

<details><summary><b>20. Generator kya hai, kab use karoge?</b></summary>

`yield` wala function, lazy iterator lautata hai. State pause/resume. Badi files, streams, infinite sequences, pipelines mein memory bachata hai.
</details>

<details><summary><b>21. `return` vs `yield`?</b></summary>

`return` function khatam karke ek value deta hai. `yield` value deke function **pause** karta hai, agla `next()` wahin se resume.
</details>

<details><summary><b>22. `yield from`?</b></summary>

Sub-generator/iterable ki saari values delegate karta hai. `for x in sub: yield x` ka short + `send`/return value bhi pass karta hai.
</details>

<details><summary><b>23. Generator expression vs list comprehension?</b></summary>

`(...)` lazy, O(1) memory, ek baar iterate. `[...]` poori list turant, index/reuse kar sakte ho.
</details>

## D. OOP

<details><summary><b>24. OOP ke 4 pillars Python mein?</b></summary>

Encapsulation (`_x`, `__x`, `@property`), Abstraction (`abc.ABC`, `@abstractmethod`), Inheritance (`class B(A)`, `super()`), Polymorphism (method overriding, duck typing, operator overloading).
</details>

<details><summary><b>25. `self` kya hai?</b></summary>

Current object ka reference, explicit pehla parameter. `obj.method(x)` = `Class.method(obj, x)`. Naam convention hai, keyword nahi.
</details>

<details><summary><b>26. Instance, class, static method mein fark?</b></summary>

Instance: `self`, object data. `@classmethod`: `cls`, factory/alternate constructors (`Date.from_string`), subclass pe sahi class milti hai. `@staticmethod`: na self na cls, logically class se juda utility.
</details>

<details><summary><b>27. Class attribute vs instance attribute?</b></summary>

Class attribute sab instances share karte hain (class pe define). Instance attribute `self.x` per object. Lookup: pehle instance `__dict__`, phir class, phir MRO. Mutable class attribute = shared state bug.
</details>

<details><summary><b>28. Python mein private variables hote hain?</b></summary>

Asli private nahi. `_x` = convention "internal". `__x` = name mangling → `_ClassName__x`, subclass ke naam takraav se bachane ke liye. "We are all consenting adults."
</details>

<details><summary><b>29. `@property` kyun?</b></summary>

Attribute jaisa access (`obj.age`) par andar getter/setter logic (validation, computed value). Public API bina tode baad mein logic add kar sakte ho.
</details>

<details><summary><b>30. `super()` kya karta hai?</b></summary>

MRO mein **agli class** ka method call karta hai (zaroori nahi direct parent). Cooperative multiple inheritance ke liye sab classes `super()` call karein.
</details>

<details><summary><b>31. MRO aur diamond problem?</b></summary>

Multiple inheritance mein method lookup order. Python C3 linearization use karta hai: child parents se pehle, aur parents ka declared order maintain. `D.__mro__` dekho. Diamond (D → B, C → A) mein A sirf ek baar, aakhir mein.
</details>

<details><summary><b>32. `__new__` vs `__init__`?</b></summary>

`__new__(cls)` object banata aur lautata hai (static-like). `__init__(self)` bane hue object ko initialize karta hai, kuch return nahi. `__new__` override: singleton, immutable types (int/str/tuple) ko subclass karna, object pooling.
</details>

<details><summary><b>33. Singleton kaise banaoge?</b></summary>

`__new__` mein `cls._instance` check; ya module-level object (Pythonic, module ek hi baar import hota hai); ya decorator. Code: `topics/07_oop_advanced.py`.
</details>

<details><summary><b>34. `__str__` vs `__repr__`?</b></summary>

`__repr__`: developer ke liye, unambiguous, ideally `eval` karke object wapas ban sake. `__str__`: user ke liye readable. `print` → `__str__` (na ho to `__repr__`). Container print → elements ka `__repr__`.
</details>

<details><summary><b>35. `__eq__` aur `__hash__` ka rishta?</b></summary>

Equal objects ka hash equal hona chahiye. `__eq__` override kiya to Python `__hash__ = None` kar deta hai (unhashable). Immutable value objects ke liye dono define karo, ya `@dataclass(frozen=True)`.
</details>

<details><summary><b>36. Operator overloading?</b></summary>

Dunders: `__add__` (+), `__sub__`, `__mul__`, `__eq__` (==), `__lt__` (<), `__len__`, `__getitem__` ([]), `__contains__` (in), `__call__` (()). `__radd__` jab left operand support na kare (jaise `sum()` 0 se shuru karta hai).
</details>

<details><summary><b>37. Abstract class kaise banaoge?</b></summary>

`from abc import ABC, abstractmethod`. Jab tak subclass saare abstract methods implement na kare, object nahi banega (`TypeError`).
</details>

<details><summary><b>38. ABC vs Protocol?</b></summary>

ABC: nominal typing, explicitly inherit karna padta hai. `typing.Protocol`: structural typing (static duck typing), class mein bas methods hone chahiye, inherit nahi. Type checker (mypy) ke liye.
</details>

<details><summary><b>39. Composition vs inheritance?</b></summary>

Inheritance "is-a", composition "has-a" (object ke andar doosra object). Composition zyada flexible, kam coupling, deep hierarchy se bachata hai. "Favor composition over inheritance."
</details>

<details><summary><b>40. Mixin kya hai?</b></summary>

Chhoti class jo ek specific behaviour deti hai (jaise `JsonMixin` → `to_json()`), multiple inheritance se jodi jaati hai, akele use nahi hoti.
</details>

<details><summary><b>41. dataclass kya deta hai?</b></summary>

`__init__`, `__repr__`, `__eq__` auto. Options: `frozen=True` (immutable + hashable), `order=True` (comparisons), `slots=True` (3.10), `field(default_factory=list)`, `__post_init__` validation ke liye.
</details>

<details><summary><b>42. `__slots__` kya hai?</b></summary>

Fixed attribute list; per-instance `__dict__` nahi banta → kam memory, thoda tez access, naya attribute add nahi ho sakta. Laakhon objects ho tab faydemand.
</details>

<details><summary><b>43. Metaclass kya hai?</b></summary>

Class ki class. Default `type`. Class creation customize karta hai (auto-registration, validation, ORMs jaise Django models). Aaj kal `__init_subclass__` ya class decorators se zyada tar kaam ho jaata hai.
</details>

<details><summary><b>44. Descriptor kya hai?</b></summary>

Object jo `__get__`/`__set__`/`__delete__` define kare aur class attribute ho. `property`, `classmethod`, `staticmethod` andar se descriptors hain. Reusable validation (jaise `PositiveNumber` field).
</details>

## E. Exceptions & context managers

<details><summary><b>45. try/except/else/finally ka flow?</b></summary>

`try` chala; exception → matching `except`; koi exception nahi → `else`; `finally` hamesha (cleanup). `else` mein wo code jo sirf success pe chale par jiske exceptions pakadne nahi.
</details>

<details><summary><b>46. Custom exception kaise aur kyun?</b></summary>

`class PaymentFailed(Exception)`. Specific errors pakadna aasaan, extra info attach kar sakte ho, apni library ka base exception banake hierarchy.
</details>

<details><summary><b>47. `raise ... from e`?</b></summary>

Exception chaining: naya high-level exception, original cause `__cause__` mein. Traceback mein dono dikhte hain. `from None` chain chhupata hai.
</details>

<details><summary><b>48. Context manager kya hai, kaise banaoge?</b></summary>

`with` block ke liye setup/teardown guarantee. Class: `__enter__` + `__exit__(exc_type, exc, tb)`. Ya `@contextlib.contextmanager` + `yield` (try/finally ke saath). Use: files, locks, DB transactions, timers.
</details>

<details><summary><b>49. EAFP vs LBYL?</b></summary>

EAFP: "Easier to Ask Forgiveness than Permission", seedha try karo, exception sambhalo (Pythonic). LBYL: pehle check (`if key in d`). Multi-threaded/file systems mein EAFP race conditions se bachata hai.
</details>

## F. Concurrency & performance

<details><summary><b>50. GIL kya hai? Problem kab hai?</b></summary>

Global Interpreter Lock: CPython mein ek waqt ek thread hi bytecode chalata hai (reference counting ko thread-safe rakhne ke liye). CPU-bound threads parallel nahi chalte. I/O pe GIL release hota hai, isliye I/O-bound mein threads kaam karte hain. 3.13+ mein optional free-threaded build.
</details>

<details><summary><b>51. Threading vs multiprocessing vs asyncio?</b></summary>

Threading: I/O-bound, shared memory, simple. Multiprocessing: CPU-bound, asli parallel, alag memory (pickle overhead). Asyncio: bahut saare concurrent I/O (hazaaron sockets), single thread, cooperative (`await`), libraries async honi chahiye.
</details>

<details><summary><b>52. asyncio mein blocking call (time.sleep, requests) kyun bura?</b></summary>

Poora event loop ruk jaata hai, baaki tasks bhi. `await asyncio.sleep`, async libraries (httpx/aiohttp), ya `asyncio.to_thread` use karo.
</details>

<details><summary><b>53. Race condition kaise rokoge?</b></summary>

`threading.Lock` (`with lock:`), thread-safe `queue.Queue`, immutable data, ya shared state hi na rakho.
</details>

<details><summary><b>54. Python code fast kaise karoge?</b></summary>

Pehle profile (`cProfile`, `timeit`). Sahi data structure (set for lookup), built-ins aur comprehensions, `lru_cache`, generators, NumPy vectorization, multiprocessing CPU ke liye, async I/O ke liye, hot path C/Cython/PyPy.
</details>

## G. Memory & internals

<details><summary><b>55. Python memory management?</b></summary>

Private heap; **reference counting** (count 0 → turant free); **generational cyclic GC** reference cycles ke liye; `pymalloc` chhote objects ke liye.
</details>

<details><summary><b>56. Memory leak Python mein kaise ho sakta hai?</b></summary>

Global caches/lists jo badhti rahein, unbounded `lru_cache`, `__del__` wale cycles (purane versions), closures/callbacks jo bade objects pakde rahein. `tracemalloc` se dhundho; `weakref` se fix.
</details>

<details><summary><b>57. `weakref` kya hai?</b></summary>

Reference jo refcount nahi badhata; object free ho sakta hai. Caches aur observer pattern mein leaks rokne ke liye.
</details>

## H. Modern Python & misc

<details><summary><b>58. Type hints runtime pe enforce hote hain?</b></summary>

Nahi. Documentation + static checkers (mypy, pyright) + IDE. Runtime validation ke liye pydantic jaise tools.
</details>

<details><summary><b>59. Walrus operator?</b></summary>

`:=` expression ke andar assign: `while (line := f.readline()):`, `if (n := len(a)) > 10:`.
</details>

<details><summary><b>60. `match` statement `if/elif` se better kab?</b></summary>

Structured data (tuples, dicts, class objects) ka shape match karke values nikalna ho: `case {"type": "error", "code": code}:`.
</details>

<details><summary><b>61. `if __name__ == "__main__":` kyun?</b></summary>

File direct chalayi to code chale, import hone pe nahi.
</details>

<details><summary><b>62. Virtual environment kyun?</b></summary>

Har project ki alag dependencies/versions, system Python ganda nahi hota. `python -m venv .venv`; dependencies `requirements.txt` / `pyproject.toml` mein.
</details>

<details><summary><b>63. Monkey patching?</b></summary>

Runtime pe class/module ka attribute badalna. Testing mein mocking ke liye useful (`unittest.mock.patch`), production mein khatarnak.
</details>

<details><summary><b>64. pytest basics?</b></summary>

`test_*.py` mein `test_*` functions, simple `assert`. Fixtures (`@pytest.fixture`) setup ke liye, `@pytest.mark.parametrize` kai inputs ke liye, `pytest.raises` exceptions ke liye.
</details>
