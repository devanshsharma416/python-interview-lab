# 03. Protocols vs ABC (Structural vs Nominal typing)

## Ek line mein
- **ABC (nominal):** "Tum mere **khaandaan** se ho (inherit kiya) tabhi chalega."
- **Protocol (structural):** "Tumhare paas **ye methods** hain? Bas chalega." (duck typing + type checking)

## Protocol
```python
from typing import Protocol

class Notifier(Protocol):
    def send(self, to: str, msg: str) -> bool: ...

class EmailClient:                      # Notifier se inherit NAHI kiya
    def send(self, to: str, msg: str) -> bool: ...

def alert(n: Notifier): ...
alert(EmailClient())                    # checker khush: shape match
```
- Third-party classes ko bhi bina badle fit kar sakte ho
- `@runtime_checkable` lagao to `isinstance(x, Notifier)` bhi chalega (sirf method **naam** check karta hai, signature nahi)

## ABC
- `class Notifier(ABC)` + `@abstractmethod`
- Subclass ko **inherit karna padta hai**, aur saare abstract methods implement karne padte hain warna object nahi banega (runtime error)
- Shared code (template method) bhi rakh sakte ho

## Kab kya?
| Situation | Use |
|---|---|
| Apne code ke andar family of classes, shared logic chahiye | ABC |
| Interface define karna, implementations kahin se bhi aayen (libraries, tests ke fakes) | **Protocol** |
| Runtime pe enforce chahiye ki methods implement hon | ABC |
| Clean architecture ke "ports" | Protocol (loose coupling) |

## Built-in protocols
`Iterable`, `Sized`, `Hashable`, `SupportsInt`, `Callable`, `ContextManager`... `collections.abc` mein (ye ABC hain par `__subclasshook__` se structural jaisa kaam karte hain: `isinstance([], Iterable)` True bina inherit kiye).

## Interview sawaal
1. **Protocol vs ABC?** Structural vs nominal; Protocol ko inheritance nahi chahiye.
2. **Duck typing kya hai?** "Agar batakh jaisa chalta aur bolta hai to batakh hai": type nahi, behaviour dekho.
3. **Testing mein Protocol kyun helpful?** Fake class bina inheritance ke bana lo.

## Yaad rakh
> ABC = family tree. Protocol = job description.
