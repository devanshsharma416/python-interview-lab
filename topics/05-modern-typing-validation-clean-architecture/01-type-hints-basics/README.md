# 01. Type Hints Basics

## Ek line mein
Type hints batate hain variable/function **kis type ka data expect karta hai**. Python inhe runtime pe **check nahi karta**; mypy/pyright/IDE karte hain.

## Kyun?
- Bugs **chalane se pehle** pakdo (`"5" + 1` jaisi galti)
- IDE autocomplete aur refactoring
- Code khud documentation ban jaata hai
- FastAPI, Pydantic, dataclasses inhi hints se kaam karte hain

## Basic syntax (3.9+/3.10+)
```python
age: int = 25
names: list[str] = []
scores: dict[str, float] = {}
point: tuple[int, int] = (1, 2)        # fixed size
row: tuple[int, ...] = (1, 2, 3)       # koi bhi size
def find(uid: int) -> str | None: ...  # Optional
def log(msg: str) -> None: ...
```

| Purana (typing) | Naya |
|---|---|
| `List[int]`, `Dict[str,int]` | `list[int]`, `dict[str,int]` (3.9) |
| `Optional[int]` | `int \| None` (3.10) |
| `Union[int, str]` | `int \| str` (3.10) |
| `TypeAlias` | `type UserId = int` (3.12) |

## Important types
- `Any`: type checking band (escape hatch, kam use karo)
- `object`: koi bhi value, par uspe kuch bhi call nahi kar sakte bina check
- `Iterable[T]`, `Sequence[T]`, `Mapping[K, V]` (`collections.abc` se): **parameters** ke liye flexible types lo, **return** mein concrete do
- `Self` (3.11): method jo apni hi class lautaye
- `from __future__ import annotations`: annotations string ban jaate hain (forward references)

## Runtime pe kya hota hai
Hints `__annotations__` mein store hote hain. `typing.get_type_hints(f)` se padh sakte ho. Galat type pass karo to Python kuch nahi kehta.

## Type narrowing
`if x is None: return` ke baad checker jaanta hai `x` None nahi. `isinstance` bhi narrow karta hai.

## Interview sawaal
1. **Type hints runtime pe enforce hote hain?** Nahi. Tools check karte hain; Pydantic jaise libraries runtime pe use karti hain.
2. **`Any` vs `object`?** Any = checking off; object = sab allowed par operations restricted.
3. **Parameter mein `list` ya `Iterable`?** Jo minimum chahiye: sirf loop chahiye to `Iterable`.

## Yaad rakh
> Hints = signboard. Police (mypy) check karti hai, Python nahi.
