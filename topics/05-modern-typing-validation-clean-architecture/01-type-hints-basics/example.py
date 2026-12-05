"""Type hints basics: python3 example.py  (mypy example.py se static check bhi kar sakte ho)"""

from collections.abc import Iterable, Mapping, Sequence
from typing import Any, Self, get_type_hints


# 1. Basic annotations
def average(scores: Iterable[float]) -> float:
    values = list(scores)
    return sum(values) / len(values) if values else 0.0

print("1.", average([80, 90.5]), average(x for x in (1, 2, 3)))


# 2. Optional / Union + narrowing
USERS: dict[int, str] = {1: "ravi", 2: "neha"}

def find_user(uid: int) -> str | None:
    return USERS.get(uid)

def greet(uid: int) -> str:
    name = find_user(uid)
    if name is None:                 # narrowing: iske baad name: str
        return "unknown user"
    return "hello " + name.title()

print("2.", greet(1), "|", greet(9))


# 3. Runtime pe enforce nahi hota
def double(x: int) -> int:
    return x * 2

print("3. double('ab') =", double("ab"), "<- Python ne roka nahi, mypy rokega")


# 4. Annotations padhna
print("4.", get_type_hints(find_user))


# 5. Self type (fluent builder)
class QueryBuilder:
    def __init__(self) -> None:
        self.parts: list[str] = []

    def where(self, cond: str) -> Self:
        self.parts.append(f"WHERE {cond}")
        return self

    def limit(self, n: int) -> Self:
        self.parts.append(f"LIMIT {n}")
        return self

print("5.", " ".join(QueryBuilder().where("age > 18").limit(10).parts))


# 6. Flexible inputs, concrete outputs
def to_lookup(pairs: Sequence[tuple[str, int]]) -> dict[str, int]:
    return dict(pairs)

def total(prices: Mapping[str, float]) -> float:
    return sum(prices.values())

print("6.", to_lookup([("a", 1)]), total({"pen": 10.0, "book": 250.5}))


# 7. type alias (3.12+ ka 'type' statement; purane version ke liye simple alias)
JSON = dict[str, Any]
def parse(payload: JSON) -> list[str]:
    return list(payload)
print("7.", parse({"id": 1, "name": "x"}))
