# 04. Dataclasses

## Ek line mein
`@dataclass` lagao aur `__init__`, `__repr__`, `__eq__` **apne aap** ban jaate hain. Data rakhne wali classes ke liye boilerplate khatam.

## Bina dataclass
```python
class User:
    def __init__(self, name, age): self.name = name; self.age = age
    def __repr__(self): ...
    def __eq__(self, other): ...
```
## Dataclass ke saath
```python
@dataclass
class User:
    name: str
    age: int = 0
```

## Options
| Option | Kya deta hai |
|---|---|
| `frozen=True` | Immutable (assign pe `FrozenInstanceError`) + hashable |
| `order=True` | `<`, `>` etc. (fields ke order mein compare) |
| `slots=True` | `__slots__` (3.10+), kam memory |
| `kw_only=True` | Sirf keyword arguments (3.10+) |
| `eq=False` | `__eq__` mat banao (identity compare) |

## Fields
- **Mutable default** seedha nahi: `items: list = []` → `ValueError`. Use `field(default_factory=list)`.
- `field(repr=False)` (password chhupao), `field(compare=False)`, `field(init=False)`
- Default wale fields, bina default walon ke **baad** aane chahiye.
- `__post_init__` → validation / derived fields
- `InitVar` → sirf `__init__` mein aaye, store na ho

## Helpers
`asdict(obj)`, `astuple(obj)`, `replace(obj, age=30)` (naya object), `fields(cls)`

## Dataclass vs namedtuple vs Pydantic vs normal class
| | Kab |
|---|---|
| `namedtuple` / `NamedTuple` | Immutable, tuple jaisa, bahut halka |
| `@dataclass` | Normal data objects, standard library |
| Pydantic `BaseModel` | Bahar ka data (API/JSON) validate + parse karna (Typing folder) |
| Normal class | Behaviour zyada, data kam |

**Type hints dataclass mein bhi runtime pe check nahi hote.**

## Interview sawaal
1. **dataclass kya generate karta hai?** `__init__`, `__repr__`, `__eq__` (aur options se order, hash, slots).
2. **Mutable default kaise?** `field(default_factory=list)`.
3. **Immutable dataclass?** `frozen=True`; hashable bhi ban jaata hai.

## Yaad rakh
> `@dataclass` = form bharo (fields), class khud ban jaayegi.
