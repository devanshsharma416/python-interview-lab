# 08. Composition, Mixins & Introspection

## 1. Composition over Inheritance
- **Inheritance = "is-a"**: Car *is a* Vehicle.
- **Composition = "has-a"**: Car *has an* Engine.

Inheritance ki problems: deep hierarchy, tight coupling, parent badla to sab children pe asar, "gorilla-banana problem" (banana chahiye tha, poora jungle aa gaya).
Composition: object ke andar doosre objects rakho aur kaam unhe **delegate** karo. Runtime pe part badal sakte ho (electric engine), testing mein fake daal sakte ho.

> Rule: pehle composition socho. Inheritance tab jab sach mein "is-a" ho aur polymorphism chahiye.

## 2. Mixins
- Chhoti class jo **ek specific capability** deti hai: `JsonMixin`, `LoggingMixin`, `TimestampMixin`.
- Akele use nahi hoti, multiple inheritance se jodi jaati hai: `class User(JsonMixin, LoggingMixin, BaseModel)`.
- Rules: mixin mein `__init__` se bacho (ya `super()` cooperative rakho), state kam, naam se clear (`...Mixin`), **left side** mein likho (MRO).
- Django class-based views mixins ka famous example hain.

## 3. Introspection (runtime pe objects ko dekhna)
| Function | Kya batata hai |
|---|---|
| `type(obj)`, `isinstance(obj, C)`, `issubclass(A, B)` | Type info |
| `dir(obj)` | Saare attributes/methods ke naam |
| `vars(obj)` / `obj.__dict__` | Instance attributes |
| `hasattr`, `getattr(obj, name, default)`, `setattr`, `delattr` | Naam se attribute |
| `callable(obj)` | Call ho sakta hai? |
| `id(obj)` | Identity |
| `Class.__mro__`, `Class.__bases__`, `obj.__class__` | Hierarchy |
| `inspect.signature(func)`, `inspect.getsource`, `inspect.getmembers` | Functions/classes ki detail |

Use: plugin systems, serializers, dependency injection, debugging, CLI frameworks (function signature se arguments).

## Interview sawaal
1. **Composition vs inheritance?** has-a vs is-a; composition flexible, loosely coupled, testable.
2. **Mixin kya hai?** Reusable capability class jo multiple inheritance se jodi jaati hai.
3. **Runtime pe method naam se kaise call karoge?** `getattr(obj, "name")()`.

## Yaad rakh
> Inheritance = DNA (badal nahi sakte). Composition = Lego (part badlo, naya bana lo).
