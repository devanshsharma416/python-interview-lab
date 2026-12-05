# 08. Design Patterns (Pythonic)

## Ek line mein
Design patterns = baar-baar aane wali problems ke **tested solutions**. Python mein kai patterns functions/modules se hi ban jaate hain, Java jitna boilerplate nahi.

## Creational (object kaise banein)
| Pattern | Problem | Pythonic tareeka |
|---|---|---|
| **Singleton** | Ek hi instance (config, pool) | Module-level object (module khud singleton hai) |
| **Factory** | Kaunsi class banegi runtime pe decide | Dict registry `{"email": EmailNotifier}` ya `@classmethod from_x` |
| **Builder** | Bahut saare optional params | Keyword args / dataclass defaults / fluent methods |

## Structural (objects kaise judein)
| Pattern | Problem | Example |
|---|---|---|
| **Adapter** | Third-party ka interface hamare interface se match nahi | Wrapper class |
| **Decorator** | Behaviour jodna bina class badle | Python `@decorator` / wrapper object |
| **Facade** | Complex subsystem ke liye simple entry | `CheckoutFacade.buy()` |
| **Proxy** | Access control / lazy load / caching | Cache proxy |

## Behavioral (objects kaise baat karein)
| Pattern | Problem | Pythonic tareeka |
|---|---|---|
| **Strategy** | Algorithm runtime pe swap | Function pass karo ya Protocol |
| **Observer** | Event hone pe kai logon ko batana | Callbacks list / event bus |
| **Command** | Action ko object bana do (undo, queue) | Callable objects |
| **Template Method** | Steps fixed, kuch steps child decide kare | ABC + abstract steps |
| **Chain of Responsibility** | Request handlers ki chain (middleware) | List of handlers |
| **Iterator** | Collection traverse | `__iter__` / generator |

## Backend mein kahan dikhte hain
- Django/FastAPI **middleware** = Chain of Responsibility
- Django **signals** = Observer
- **Repository** + **Unit of Work** = data access
- Payment providers ka **Adapter**, **Strategy** for pricing/discount
- **Factory** for creating notifiers/parsers by config

## Interview sawaal
1. **Strategy vs if-else?** Naya algorithm = nayi class/function, purana code untouched (Open/Closed).
2. **Python mein Singleton kaise?** Module, ya `__new__`; aksar DI better.
3. **Observer ka real example?** Order placed → email, inventory, analytics listeners.

## Yaad rakh
> Pattern ka naam yaad rakhne se zyada zaroori: **kaunsi problem solve karta hai**.
