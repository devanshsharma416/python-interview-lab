# 3. Advanced OOP, Data Model & Metaprogramming

| # | Concept | Ek line mein |
|---|---|---|
| 01 | [Dunder Methods (Data Model)](01-dunder-methods-data-model/) | `__add__`, `__len__`, `__eq__`... apni class ko built-in jaisa banao |
| 02 | [`__new__` vs `__init__` & Singleton](02-new-vs-init-singleton/) | Object banana vs set karna |
| 03 | [`__slots__`](03-slots/) | Fixed attributes, kam memory |
| 04 | [Dataclasses](04-dataclasses/) | Boilerplate-free data classes |
| 05 | [Attribute Access Hooks](05-attribute-access-hooks/) | `__getattr__`, `__getattribute__`, `__setattr__` |
| 06 | [Descriptors](06-descriptors/) | Reusable attribute logic (property ka andar ka raaz) |
| 07 | [Metaclasses & `__init_subclass__`](07-metaclasses-init-subclass/) | Class banne ka tareeka control karna |
| 08 | [Composition, Mixins & Introspection](08-composition-mixins-introspection/) | has-a > is-a, chhoti reusable capabilities, runtime pe objects dekhna |

## 2 minute revision
- **Data model:** Python operators/built-ins andar dunder methods call karte hain: `len(x)` → `x.__len__()`, `a + b` → `a.__add__(b)`.
- `__repr__` (developer) vs `__str__` (user). `__eq__` override → `__hash__ = None`.
- `__new__` (banata, `cls` leta) → `__init__` (set karta, `self`). Singleton / immutable subclass ke liye `__new__`.
- `__slots__` → no `__dict__`, kam memory, naye attributes nahi.
- `@dataclass` → `__init__`/`__repr__`/`__eq__` free; `frozen`, `order`, `slots`, `field(default_factory=...)`, `__post_init__`.
- `__getattr__` sirf **missing** attribute pe; `__getattribute__` **har** access pe (khatarnak).
- **Descriptor:** class attribute jisme `__get__`/`__set__`; property, classmethod, staticmethod, functions (methods) sab descriptors.
- **Metaclass:** class ki class (`type`). `class Meta(type)` + `__new__`. Zyada tar `__init_subclass__` ya class decorator kaafi.
- **Composition over inheritance**, mixins chhoti capabilities ke liye. Introspection: `type`, `isinstance`, `getattr`, `hasattr`, `vars`, `dir`, `inspect`.
