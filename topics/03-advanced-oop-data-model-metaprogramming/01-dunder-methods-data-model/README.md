# 01. Dunder Methods (Python Data Model)

## Ek line mein
**Dunder** = **d**ouble **under**score (`__len__`). Ye special methods Python ke operators aur built-in functions ke peeche ka code hain. Inhe likh ke tumhari class **built-in types jaisi behave** karti hai.

## Simple explanation
`len(x)` likha → Python andar `x.__len__()` bulata hai. `a + b` → `a.__add__(b)`. `for i in x` → `x.__iter__()`.
Tum ye methods apni class mein likh do, to `len`, `+`, `for`, `in`, `[]` sab tumhari class pe chalne lagte hain.

## Sabse important dunders

| Category | Methods | Kab chalta hai |
|---|---|---|
| Creation | `__new__`, `__init__`, `__del__` | Object banana / set karna / free hona |
| Representation | `__repr__`, `__str__`, `__format__` | `repr(x)`, `print(x)`, `f"{x:spec}"` |
| Comparison | `__eq__`, `__ne__`, `__lt__`, `__le__`, `__gt__`, `__ge__` | `==`, `<`, ... |
| Hashing / truth | `__hash__`, `__bool__` | dict key/set, `if x:` |
| Arithmetic | `__add__`, `__sub__`, `__mul__`, `__truediv__`, `__floordiv__`, `__mod__`, `__pow__` | `+ - * / // % **` |
| Reverse | `__radd__`, `__rmul__` | `5 + x` jab int ko x jodna nahi aata |
| In-place | `__iadd__` | `x += y` |
| Container | `__len__`, `__getitem__`, `__setitem__`, `__delitem__`, `__contains__`, `__iter__`, `__reversed__` | `len`, `x[i]`, `in`, `for` |
| Callable | `__call__` | `x()` |
| Context manager | `__enter__`, `__exit__` | `with x:` |
| Attribute | `__getattr__`, `__setattr__`, `__getattribute__` | `x.attr` (05 folder) |

## Rules jo yaad rakhne hain
- `__repr__` hamesha likho (debugging mein kaam aata hai). Ideal: `eval(repr(x))` se object wapas ban sake.
- `__eq__` override kiya → Python `__hash__ = None` kar deta hai. Set/dict mein chahiye to `__hash__` bhi likho (immutable fields se).
- Unsupported type mile to `NotImplemented` **return** karo (raise nahi); Python doosri side ka reverse method try karega.
- `@functools.total_ordering`: `__eq__` + ek (`__lt__`) likho, baaki comparisons free.
- `__getitem__` likh diya to `for` loop aur `in` bhi chal jaate hain (fallback).
- `__bool__` nahi hai to Python `__len__` dekhta hai (0 = False).

## Interview sawaal
1. **`len()` kaise kaam karta hai?** `obj.__len__()` call karta hai.
2. **`__repr__` vs `__str__`?** Developer vs user; container print pe repr.
3. **`__radd__` kab chalta hai?** Left operand `__add__` mein `NotImplemented` de; jaise `sum()` 0 se shuru karta hai.
4. **`NotImplemented` vs `NotImplementedError`?** Pehla value hai (operators ke liye), doosra exception (abstract methods ke liye).

## Yaad rakh
> Dunder = Python ke operators ka "backend". Tum backend likho, operators free milte hain.
