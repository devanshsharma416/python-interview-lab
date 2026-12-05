# 02. Generics & TypeVar

## Ek line mein
Generic = **ek hi code jo kai types ke saath chale**, aur type checker ko pata rahe ki andar kya type hai.

## Problem
```python
def first(items: list) -> object: ...   # return type kho gaya
```
`first([1,2])` ka result int hai, par checker ko nahi pata.

## TypeVar se solution
```python
from typing import TypeVar
T = TypeVar("T")
def first(items: list[T]) -> T: ...     # list[int] -> int, list[str] -> str
```
**Python 3.12 syntax:**
```python
def first[T](items: list[T]) -> T: ...
class Box[T]: ...
```

## Generic class
```python
class Stack(Generic[T]):
    def push(self, item: T) -> None: ...
    def pop(self) -> T: ...
s: Stack[int] = Stack()
```

## Bound & constraints
- `T = TypeVar("T", bound=Comparable)` → T us type ka subtype hona chahiye
- `T = TypeVar("T", int, str)` → sirf int ya str
- 3.12: `def f[T: (int, str)](x: T)`, `def f[T: Base](x: T)`

## Variance (advanced, bas idea)
- `list[Dog]` **`list[Animal]` nahi** hai (list mutable → invariant)
- `Sequence[Dog]` **hai** `Sequence[Animal]` (read-only → covariant)
- Isliye params mein `Sequence`/`Iterable` lo.

## Interview sawaal
1. **TypeVar kyun, Any kyun nahi?** Any type info kho deta hai; TypeVar input aur output ko jodta hai.
2. **Generic repository kaise banaoge?** `class Repository(Generic[T])`.
3. **`list[Dog]` ko `list[Animal]` param mein bhej sakte ho?** Checker mana karega (invariance).

## Yaad rakh
> TypeVar = placeholder jo bolta hai "jo type andar aaya, wahi bahar jaayega".
