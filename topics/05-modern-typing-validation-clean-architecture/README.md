# 5. Modern Typing, Validation & Clean Architecture

| # | Concept | Ek line mein |
|---|---|---|
| 01 | [Type Hints Basics](01-type-hints-basics/) | Code mein types likhna; runtime pe check nahi hota |
| 02 | [Generics & TypeVar](02-generics-typevar/) | Ek code, kai types, type-safety ke saath |
| 03 | [Protocols vs ABC](03-protocols-abc-structural/) | Duck typing + type checker = Protocol |
| 04 | [Advanced Typing](04-advanced-typing/) | TypedDict, Literal, Callable, overload, NewType, Final, ParamSpec |
| 05 | [Runtime Validation & Pydantic](05-runtime-validation-pydantic/) | Bahar ka data runtime pe validate karna |
| 06 | [SOLID Principles](06-solid-principles/) | Maintainable OOP ke 5 rules |
| 07 | [Clean Architecture](07-clean-architecture/) | Business logic ko framework/DB se alag rakhna |
| 08 | [Design Patterns](08-design-patterns/) | Factory, Strategy, Observer, Adapter, Repository... |

## 2 minute revision
- Type hints = documentation + tools (mypy/pyright/IDE). Runtime pe **enforce nahi** hote.
- `list[int]`, `dict[str, int]`, `X | None`, `TypeVar`, `Generic[T]` / 3.12 `def f[T](x: T)`.
- **Protocol** = structural typing (shape match), **ABC** = nominal (inheritance chahiye).
- `TypedDict` (dict ka shape), `Literal["a","b"]`, `Callable[[int], str]`, `@overload`, `NewType`, `Final`, `ParamSpec` (decorators).
- Bahar se aane wala data (API, JSON, env) → **Pydantic** / dataclass + `__post_init__` se validate.
- **SOLID:** Single responsibility, Open/closed, Liskov, Interface segregation, Dependency inversion.
- **Clean architecture:** Domain (entities) ← Use cases ← Adapters (API, DB). Dependencies **andar ki taraf**.
- Patterns: Factory (object banana), Strategy (algorithm swap), Observer (events), Adapter (interface convert), Repository (data access chhupana).
