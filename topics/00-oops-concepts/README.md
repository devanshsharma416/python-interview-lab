# OOPS Concepts (Python)

Is folder ko upar se neeche padh. Har subfolder mein:
- `README.md`: theory, simple bhasha mein + interview sawaal
- `example.py`: chalane layak example (`python3 example.py`)

| # | Concept | Ek line mein |
|---|---|---|
| 01 | [Classes & Objects](01-classes-and-objects/) | Class = blueprint, object = us blueprint se bani cheez |
| 02 | [Encapsulation](02-encapsulation/) | Data + methods ek saath, andar ka data surakshit |
| 03 | [Inheritance](03-inheritance/) | Child class parent ki cheezein le leti hai |
| 04 | [Polymorphism](04-polymorphism/) | Ek naam, alag-alag behaviour |
| 05 | [Method Overloading & Overriding](05-method-overloading-overriding/) | Python mein overloading asli nahi hota, overriding hota hai |
| 06 | [Abstraction](06-abstraction/) | Kya karna hai batao, kaise karna hai chhupao |
| 07 | [MRO & super()](07-mro-and-super/) | Multiple inheritance mein method kis order mein dhoondha jaata hai |
| 08 | [Instance, Class & Static Methods](08-instance-class-static-methods/) | `self`, `cls`, ya kuch nahi |
| 09 | [Properties (getter/setter)](09-properties/) | Attribute jaisa dikhe, method jaisa kaam kare |
| 10 | [Class vs Instance Attributes](10-class-vs-instance-attributes/) | Shared data vs har object ka apna data |

## 2 minute revision

- **4 pillars:** Encapsulation, Abstraction, Inheritance, Polymorphism.
- **Encapsulation:** `_x` = "internal" (convention), `__x` = name mangling (`_Class__x`). Asli private kuch nahi.
- **Abstraction:** `ABC` + `@abstractmethod` → bina implement kiye object nahi banega.
- **Inheritance types:** single, multilevel, hierarchical, multiple, hybrid.
- **Polymorphism:** overriding, duck typing, operator overloading (`__add__`).
- **Overloading:** same naam ke do methods → aakhri wala jeetta hai. Default args / `*args` / `singledispatchmethod` use karo.
- **MRO:** C3 linearization, `Class.__mro__`. `super()` = MRO mein **agli** class, parent nahi.
- **Methods:** instance (`self`), `@classmethod` (`cls`, factory), `@staticmethod` (utility).
- **Property:** `@property` + `@x.setter` → validation bina API badle.
- **Class attribute** sab objects share karte hain; mutable class attribute = bug ka ghar.
