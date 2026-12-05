# 05. Attribute Access Hooks (`__getattr__`, `__getattribute__`, `__setattr__`, `__delattr__`)

## Ek line mein
In methods se tum control kar sakte ho ki `obj.x` **padhne, likhne, delete karne** pe kya ho.

## Kaun kab chalta hai
| Method | Kab |
|---|---|
| `__getattribute__(self, name)` | **Har** attribute read pe (pehle) |
| `__getattr__(self, name)` | Sirf jab normal lookup **fail** ho (attribute nahi mila) |
| `__setattr__(self, name, value)` | Har assignment `obj.x = v` pe (`__init__` ke andar bhi!) |
| `__delattr__(self, name)` | `del obj.x` pe |

## Use cases
- **`__getattr__`**: proxy/wrapper (missing attributes andar wale object ko forward), lazy loading, default values, dynamic APIs (`client.users.list`)
- **`__setattr__`**: validation, read-only objects, change tracking (dirty fields)
- **`__getattribute__`**: logging/tracing har access. Bahut kam use karo; galti se infinite recursion.

## Infinite recursion se bachna
`__setattr__` ke andar `self.x = v` likha → wapas `__setattr__` → recursion.
Sahi: `super().__setattr__(name, value)` ya `object.__setattr__(self, name, value)`.
`__getattribute__` ke andar bhi `self.something` mat padho; `super().__getattribute__(name)` use karo.

## Lookup ka poora order (simplified)
1. `type(obj).__mro__` mein **data descriptor** (property jaisa) → wahi jeetega
2. `obj.__dict__` (instance attributes)
3. Class mein non-data descriptor / normal attribute (methods)
4. Kuch nahi mila → `__getattr__`

## Interview sawaal
1. **`__getattr__` vs `__getattribute__`?** Pehla sirf missing pe, doosra har access pe.
2. **Proxy object kaise banaoge?** `__getattr__` mein `getattr(self._wrapped, name)`.
3. **`__setattr__` mein recursion kaise rokoge?** `super().__setattr__`.

## Yaad rakh
> `__getattr__` = "nahi mila to mujhse pucho". `__getattribute__` = "har baar mujhse pucho".
