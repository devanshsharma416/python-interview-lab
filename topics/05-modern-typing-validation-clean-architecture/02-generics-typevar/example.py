"""Generics: python3 example.py"""

from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from typing import Generic, Protocol, TypeVar

T = TypeVar("T")
K = TypeVar("K")


# 1. Generic function
def first(items: Iterable[T], default: T) -> T:
    for item in items:
        return item
    return default

print("1.", first([3, 4], 0), first([], "empty"))


# 2. Generic class: Stack[T]
class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if not self._items:
            raise IndexError("stack empty")
        return self._items.pop()

    def __len__(self) -> int:
        return len(self._items)

s: Stack[str] = Stack()
s.push("a"); s.push("b")
print("2.", s.pop(), len(s))


# 3. Bound TypeVar
class HasPriority(Protocol):
    priority: int

P = TypeVar("P", bound=HasPriority)

@dataclass
class Task:
    name: str
    priority: int

def most_urgent(items: list[P]) -> P:
    return max(items, key=lambda x: x.priority)

print("3.", most_urgent([Task("email", 1), Task("bugfix", 5)]))


# 4. Generic repository (backend favourite)
@dataclass
class User:
    id: int
    name: str

@dataclass
class InMemoryRepo(Generic[T]):
    key: Callable[[T], int]
    _data: dict[int, T] = field(default_factory=dict)

    def add(self, obj: T) -> T:
        self._data[self.key(obj)] = obj
        return obj

    def get(self, obj_id: int) -> T | None:
        return self._data.get(obj_id)

users: InMemoryRepo[User] = InMemoryRepo(key=lambda u: u.id)
users.add(User(1, "ravi"))
print("4.", users.get(1), users.get(2))


# 5. Two TypeVars: group_by
def group_by(items: Iterable[T], key: Callable[[T], K]) -> dict[K, list[T]]:
    out: dict[K, list[T]] = {}
    for item in items:
        out.setdefault(key(item), []).append(item)
    return out

print("5.", group_by(["apple", "avocado", "banana"], key=lambda w: w[0]))


# 6. Python 3.12 syntax (version check, purane Python pe SyntaxError na aaye isliye exec)
import sys
if sys.version_info >= (3, 12):
    ns: dict = {}
    exec("def last[T](xs: list[T]) -> T:\n    return xs[-1]", ns)
    print("6. 3.12 generic syntax:", ns["last"]([1, 2, 3]))
