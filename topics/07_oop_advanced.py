"""07: OOP advanced: dunder methods, MRO, __new__, singleton, dataclass,
__slots__, descriptors, metaclass, composition, mixins.

Chala:  python3 topics/07_oop_advanced.py
"""

import functools
import sys
from dataclasses import FrozenInstanceError, asdict, dataclass, field

# ---------------------------------------------------------------
# 1. Dunder methods: Vector class (operator overloading)
# ---------------------------------------------------------------
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):                  # developer ke liye, unambiguous
        return f"Vector({self.x}, {self.y})"

    def __str__(self):                   # user ke liye
        return f"({self.x}, {self.y})"

    def __add__(self, other):            # v1 + v2
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, k):                # v * 3
        return Vector(self.x * k, self.y * k)

    def __rmul__(self, k):               # 3 * v  (int.__mul__ fail hua to ye)
        return self * k

    def __eq__(self, other):             # ==
        if not isinstance(other, Vector):
            return NotImplemented        # Python doosre side ko try karega
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):                  # __eq__ ke saath zaroori, warna unhashable
        return hash((self.x, self.y))

    def __abs__(self):                   # abs(v)
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __bool__(self):                  # if v:
        return bool(self.x or self.y)


v = Vector(3, 4)
assert v + Vector(1, 1) == Vector(4, 5)
assert v * 2 == 2 * v == Vector(6, 8)
assert abs(v) == 5.0 and not Vector(0, 0)
assert repr(v) == "Vector(3, 4)" and str(v) == "(3, 4)" and str([v]) == "[Vector(3, 4)]"
assert len({Vector(1, 2), Vector(1, 2)}) == 1     # hashable + equal => set mein ek

# __eq__ bina __hash__ -> unhashable
class NoHash:
    def __eq__(self, other):
        return True
assert NoHash.__hash__ is None

# ---------------------------------------------------------------
# 2. Container protocol: __len__, __getitem__, __contains__, __iter__
# ---------------------------------------------------------------
class Playlist:
    def __init__(self, songs):
        self._songs = list(songs)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, index):        # p[0], p[1:3], aur for-loop bhi chal jaata hai
        return self._songs[index]

    def __contains__(self, song):        # "x" in p
        return song in self._songs

    def __iter__(self):
        return iter(self._songs)


p = Playlist(["a", "b", "c"])
assert len(p) == 3 and p[0] == "a" and p[-1] == "c" and p[0:2] == ["a", "b"]
assert "b" in p and list(p) == ["a", "b", "c"]

# __call__: object function jaisa
class Multiplier:
    def __init__(self, k):
        self.k = k
    def __call__(self, x):
        return x * self.k

double = Multiplier(2)
assert double(5) == 10 and callable(double)

# Comparisons: __lt__ + total_ordering se baaki apne aap
@functools.total_ordering
class Version:
    def __init__(self, text):
        self.parts = tuple(int(x) for x in text.split("."))
    def __eq__(self, other):
        return self.parts == other.parts
    def __lt__(self, other):
        return self.parts < other.parts

assert Version("1.10.0") > Version("1.9.9")          # string compare mein galat aata!
assert "1.10.0" < "1.9.9"
assert max(map(Version, ["1.2", "1.10", "1.9"])).parts == (1, 10)

# ---------------------------------------------------------------
# 3. MRO & multiple inheritance (diamond)
# ---------------------------------------------------------------
class A:
    def who(self):
        return ["A"]

class B(A):
    def who(self):
        return ["B"] + super().who()

class C(A):
    def who(self):
        return ["C"] + super().who()

class D(B, C):
    def who(self):
        return ["D"] + super().who()

assert [k.__name__ for k in D.__mro__] == ["D", "B", "C", "A", "object"]
assert D().who() == ["D", "B", "C", "A"]       # A sirf EK baar; B ka super() -> C (A nahi!)

# Inconsistent MRO error deta hai
try:
    class X(A, B):                              # A ko B se pehle rakhna, par B khud A ka child
        pass
    raise AssertionError
except TypeError:
    pass

# Mixin: chhoti reusable capability
class JsonMixin:
    def to_dict(self):
        return dict(vars(self))

class User(JsonMixin):
    def __init__(self, name):
        self.name = name

assert User("ravi").to_dict() == {"name": "ravi"}

# ---------------------------------------------------------------
# 4. __new__ vs __init__, Singleton
# ---------------------------------------------------------------
class Singleton:
    _instance = None

    def __new__(cls, *args, **kwargs):        # object BANATA hai (pehle chalta hai)
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, value):                # INITIALIZE karta hai (har call pe chalta hai!)
        self.value = value

s1 = Singleton(1)
s2 = Singleton(2)
assert s1 is s2 and s1.value == 2             # gotcha: __init__ dobara chala

# Immutable type ko subclass karne ke liye __new__ chahiye
class UpperStr(str):
    def __new__(cls, text):
        return super().__new__(cls, text.upper())

assert UpperStr("hi") == "HI"

# ---------------------------------------------------------------
# 5. dataclass
# ---------------------------------------------------------------
@dataclass
class Order:
    id: int
    items: list = field(default_factory=list)     # mutable default ka sahi tareeka
    total: float = 0.0

    def __post_init__(self):                       # validation
        if self.total < 0:
            raise ValueError("total negative")

o = Order(1, ["pen"], 10.0)
assert o == Order(1, ["pen"], 10.0)                # __eq__ auto
assert repr(o) == "Order(id=1, items=['pen'], total=10.0)"
assert asdict(o) == {"id": 1, "items": ["pen"], "total": 10.0}
assert Order(2).items is not Order(3).items        # har object ki apni list

@dataclass(frozen=True, order=True)
class Point:
    x: int
    y: int

pt = Point(1, 2)
try:
    pt.x = 5
    raise AssertionError
except FrozenInstanceError:
    pass
assert {pt: "ok"}[Point(1, 2)] == "ok"             # frozen => hashable
assert sorted([Point(2, 0), Point(1, 5)])[0] == Point(1, 5)   # order=True

# ---------------------------------------------------------------
# 6. __slots__: kam memory, fixed attributes
# ---------------------------------------------------------------
class WithDict:
    def __init__(self):
        self.a, self.b = 1, 2

class WithSlots:
    __slots__ = ("a", "b")
    def __init__(self):
        self.a, self.b = 1, 2

ws = WithSlots()
assert not hasattr(ws, "__dict__")
try:
    ws.c = 3
    raise AssertionError
except AttributeError:
    pass
wd = WithDict()
assert sys.getsizeof(ws) < sys.getsizeof(wd) + sys.getsizeof(wd.__dict__)

# ---------------------------------------------------------------
# 7. Descriptors: reusable attribute logic (property isi pe bana hai)
# ---------------------------------------------------------------
class Positive:
    def __set_name__(self, owner, name):
        self.name = "_" + name
    def __get__(self, obj, objtype=None):
        return getattr(obj, self.name)
    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError(f"{self.name[1:]} positive hona chahiye")
        setattr(obj, self.name, value)

class Product:
    price = Positive()
    qty = Positive()
    def __init__(self, price, qty):
        self.price, self.qty = price, qty

prod = Product(10, 2)
try:
    prod.qty = 0
    raise AssertionError
except ValueError:
    pass

# ---------------------------------------------------------------
# 8. Metaclass (class ki class) + __init_subclass__ (simple alternative)
# ---------------------------------------------------------------
assert type(int) is type and type(Product) is type

class RegistryMeta(type):
    registry = {}
    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        mcs.registry[name.lower()] = cls
        return cls

class Plugin(metaclass=RegistryMeta):
    pass

class CsvExporter(Plugin):
    pass

assert RegistryMeta.registry["csvexporter"] is CsvExporter

class Handler:
    handlers = {}
    def __init_subclass__(cls, kind, **kwargs):   # har subclass banne pe chalta hai
        super().__init_subclass__(**kwargs)
        Handler.handlers[kind] = cls

class EmailHandler(Handler, kind="email"):
    pass

assert Handler.handlers["email"] is EmailHandler

# Dynamic class: type(name, bases, dict)
Dog = type("Dog", (), {"sound": lambda self: "woof"})
assert Dog().sound() == "woof"

# ---------------------------------------------------------------
# 9. Composition over inheritance
# ---------------------------------------------------------------
class Engine:
    def start(self):
        return "engine on"

class Car:                       # Car "has-a" Engine (Car "is-a" Engine nahi)
    def __init__(self, engine=None):
        self.engine = engine or Engine()
    def start(self):
        return self.engine.start() + ", car moving"

class ElectricEngine(Engine):
    def start(self):
        return "motor on"

assert Car(ElectricEngine()).start() == "motor on, car moving"   # runtime pe part badla

# Introspection
assert hasattr(prod, "price") and getattr(prod, "missing", "x") == "x"
assert isinstance(True, int)     # bool, int ka subclass hai!

print("07_oop_advanced: all checks passed")
