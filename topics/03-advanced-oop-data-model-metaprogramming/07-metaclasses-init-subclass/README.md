# 07. Metaclasses & `__init_subclass__`

## Ek line mein
**Metaclass = class ki class.** Jaise object class se banta hai, waise **class metaclass se banti hai**. Default metaclass `type` hai.

## Simple explanation
```
obj   → instance of → MyClass
MyClass → instance of → type
```
`class Dog: ...` likhte ho to Python andar karta hai:
```python
Dog = type("Dog", (bases), {namespace dict})
```
Metaclass likh ke tum is "class banne" ke process mein ghus sakte ho: class ko register karna, naming rules check karna, methods add karna.

## Metaclass kaise likhein
```python
class Meta(type):
    def __new__(mcs, name, bases, namespace):
        # class banne se pehle/baad kuch karo
        return super().__new__(mcs, name, bases, namespace)

class Base(metaclass=Meta): ...
```
- `__new__` / `__init__` → class creation customize
- `__call__` → jab class se object banta hai (`Base()`); singleton yahan se

## Real use cases
- **ORMs:** Django models, SQLAlchemy (class fields → DB columns)
- **Registries:** plugins apne aap register
- **API/validation:** saari subclasses mein required methods enforce
- **ABCMeta** (abc module) khud ek metaclass hai

## Simple alternatives (pehle inhe try karo)
| Tool | Kab |
|---|---|
| **`__init_subclass__`** (3.6+) | Subclass bante hi hook: registration, validation. 90% cases |
| **Class decorator** | Ek class ko modify karna |
| `__set_name__` (descriptors) | Field naam jaanna |

> "Metaclasses are deeper magic than 99% of users should ever worry about." (Tim Peters)

## Interview sawaal
1. **Metaclass kya hai?** Class ki class; class creation control karti hai. Default `type`.
2. **`type` ke do kaam?** `type(obj)` type batata hai; `type(name, bases, dict)` nayi class banata hai.
3. **Metaclass kab use karoge?** Framework/ORM jaisa kaam; warna `__init_subclass__` ya decorator.

## Yaad rakh
> Object ki factory = class. Class ki factory = metaclass.
