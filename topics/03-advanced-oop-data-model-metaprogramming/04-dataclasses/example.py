"""Dataclasses: python3 example.py"""

from dataclasses import FrozenInstanceError, InitVar, asdict, dataclass, field, replace


@dataclass
class Order:
    id: int
    customer: str
    items: list[str] = field(default_factory=list)   # mutable default ka sahi tareeka
    discount: float = 0.0
    total: float = field(init=False, default=0.0)     # __init__ mein nahi, calculate hoga
    price_each: InitVar[float] = 100.0                # sirf init ke liye, store nahi

    def __post_init__(self, price_each):
        if not 0 <= self.discount <= 1:
            raise ValueError("discount 0 aur 1 ke beech")
        self.total = len(self.items) * price_each * (1 - self.discount)


o = Order(1, "Ravi", ["pen", "book"], discount=0.1)
print(o)                                         # __repr__ free
print("== :", o == Order(1, "Ravi", ["pen", "book"], discount=0.1))
print("asdict:", asdict(o))

try:
    Order(2, "Neha", discount=5)
except ValueError as e:
    print("__post_init__ validation:", e)

try:
    @dataclass
    class Bad:
        tags: list = []
except ValueError as e:
    print("Mutable default error:", e)


@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int
    patch: int = 0

v = Version(1, 2)
try:
    v.major = 9
except FrozenInstanceError:
    print("\nfrozen: badal nahi sakte")
print("replace (naya object):", replace(v, minor=5))
print("order=True sort:", sorted([Version(1, 10), Version(1, 2), Version(0, 9)]))
print("hashable (set):", {Version(1, 0), Version(1, 0)})


@dataclass(kw_only=True, slots=True)
class Credentials:
    username: str
    password: str = field(repr=False)            # print mein nahi dikhega

print("\nrepr=False:", Credentials(username="ravi", password="secret"))
