# 02. `__new__` vs `__init__` & Singleton

## Ek line mein
- **`__new__(cls, ...)`**: object **banata** hai aur lautata hai. Pehle chalta hai.
- **`__init__(self, ...)`**: bane hue object ko **set up** karta hai. Kuch return nahi karta.

## Flow
```
obj = MyClass(args)
  → instance = MyClass.__new__(MyClass, args)
  → agar instance MyClass ka hai: instance.__init__(args)
  → obj = instance
```
Agar `__new__` kisi **doosri class** ka object lautaye, to `__init__` **nahi** chalta.

## `__new__` kab override karein
1. **Singleton:** hamesha same object lautao
2. **Immutable types ko subclass karna** (`int`, `str`, `tuple`): inki value `__init__` tak fix ho chuki hoti hai, isliye `__new__` mein badlo
3. **Object caching/pooling** (flyweight): same input → same object
4. Factory jaisa: input ke hisaab se alag subclass lautana

## Singleton ke 4 tareeke
| Tareeka | Note |
|---|---|
| `__new__` mein `_instance` check | Classic. Gotcha: `__init__` har baar chalta hai |
| **Module-level object** | Sabse Pythonic: module ek hi baar import hota hai |
| Decorator jo instance cache kare | Simple |
| Metaclass `__call__` | Flexible, `__init__` bhi ek baar |

Thread-safe singleton ke liye `__new__` mein `Lock` lagao.

## Interview sawaal
1. **`__new__` vs `__init__`?** Banana vs initialize; `__new__` static-like (cls), return zaroori.
2. **Singleton kaise banaoge?** `__new__`, module, decorator, ya metaclass; Pythonic jawab: module.
3. **`str` subclass mein uppercase force karna?** `__new__` override, kyunki str immutable.

## Yaad rakh
> `__new__` = ghar banana. `__init__` = furniture lagana.
