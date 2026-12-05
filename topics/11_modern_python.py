"""11: Modern Python: type hints, Protocol, generics, match, walrus, f-strings, enum.

Chala:  python3 topics/11_modern_python.py
"""

from enum import Enum, auto
from typing import Callable, Iterable, Literal, Protocol, TypedDict, TypeVar

# ---------------------------------------------------------------
# 1. Type hints: documentation + static checking (mypy/pyright). Runtime pe enforce NAHI.
# ---------------------------------------------------------------
def average(values: list[float], default: float | None = None) -> float | None:
    return sum(values) / len(values) if values else default

assert average([1, 2, 3]) == 2.0
assert average((1, 3)) == 2.0                          # tuple diya (hint list[float] tha), phir bhi chala: runtime check nahi
assert average.__annotations__["return"] == float | None

T = TypeVar("T")

def first(items: Iterable[T]) -> T | None:              # generic: input ka type = output ka type
    return next(iter(items), None)

assert first(["a", "b"]) == "a" and first([]) is None

Handler = Callable[[str], int]                          # type alias
def run(h: Handler) -> int:
    return h("abc")
assert run(len) == 3

class UserDict(TypedDict):                              # dict ka shape
    name: str
    age: int

u: UserDict = {"name": "ravi", "age": 30}

Mode = Literal["r", "w"]

# ---------------------------------------------------------------
# 2. Protocol: structural typing ("static duck typing")
# ---------------------------------------------------------------
class Closeable(Protocol):
    def close(self) -> None: ...

class FileLike:                                         # Closeable se inherit nahi kiya
    def __init__(self):
        self.closed = False
    def close(self) -> None:
        self.closed = True

def shutdown(resource: Closeable) -> None:              # type checker FileLike accept karega
    resource.close()

f = FileLike()
shutdown(f)
assert f.closed

# ---------------------------------------------------------------
# 3. match / case (3.10): structural pattern matching
# ---------------------------------------------------------------
def handle(event):
    match event:
        case {"type": "error", "code": int(code)} if code >= 500:
            return f"server error {code}"
        case {"type": "error", "code": code}:
            return f"client error {code}"
        case {"type": "login", "user": str(name)}:
            return f"welcome {name}"
        case [x, y]:
            return f"point {x},{y}"
        case [first_item, *rest]:
            return f"list starting {first_item}, {len(rest)} more"
        case str() | bytes():
            return "text"
        case _:
            return "unknown"

assert handle({"type": "error", "code": 503}) == "server error 503"
assert handle({"type": "error", "code": 404}) == "client error 404"
assert handle({"type": "login", "user": "ravi", "extra": 1}) == "welcome ravi"   # extra keys ok
assert handle([1, 2]) == "point 1,2"
assert handle([1, 2, 3]) == "list starting 1, 2 more"
assert handle("hi") == "text" and handle(3.5) == "unknown"

# ---------------------------------------------------------------
# 4. Walrus := (assign + use ek saath)
# ---------------------------------------------------------------
data = [1, 5, 12, 7, 20]
if (n := len(data)) > 3:
    assert n == 5
big = [y for x in data if (y := x * 2) > 20]          # do baar calculate nahi karna pada
assert big == [24, 40]

chunks = iter(["a", "b", ""])
collected = []
while (chunk := next(chunks)):
    collected.append(chunk)
assert collected == ["a", "b"]

# ---------------------------------------------------------------
# 5. f-strings
# ---------------------------------------------------------------
name, pi, big_num, ratio = "ravi", 3.14159, 1234567, 0.256
assert f"{name!r}" == "'ravi'"
assert f"{pi:.2f}" == "3.14" and f"{big_num:,}" == "1,234,567" and f"{ratio:.1%}" == "25.6%"
assert f"{name:>6}" == "  ravi" and f"{name:*^8}" == "**ravi**" and f"{7:03d}" == "007"
x = 10
assert f"{x=}" == "x=10"                               # debugging ke liye (3.8+)
assert f"{x * 2 = }" == "x * 2 = 20"

# ---------------------------------------------------------------
# 6. Enum
# ---------------------------------------------------------------
class Status(Enum):
    ACTIVE = auto()
    INACTIVE = auto()

assert Status.ACTIVE.name == "ACTIVE" and Status["INACTIVE"] is Status.INACTIVE
assert [s.name for s in Status] == ["ACTIVE", "INACTIVE"]
assert Status.ACTIVE != 1                              # plain int se compare nahi hota

# ---------------------------------------------------------------
# 7. Chhote modern tricks
# ---------------------------------------------------------------
assert "report.final.pdf".removesuffix(".pdf") == "report.final"   # 3.9
assert "v1.2".removeprefix("v") == "1.2"
assert {"a": 1} | {"b": 2} == {"a": 1, "b": 2}                     # 3.9 dict merge
try:
    list(zip([1, 2], [1], strict=True))                            # 3.10 length check
    raise AssertionError
except ValueError:
    pass
assert 1_000_000 == 10 ** 6                                        # underscores readability ke liye

print("11_modern_python: all checks passed")
