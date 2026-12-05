# 4. Decorators, Generators & Functional Patterns

| # | Concept | Ek line mein |
|---|---|---|
| 01 | [First-class Functions & Closures](01-first-class-functions-closures/) | Function = value; closure = yaad rakhne wala function |
| 02 | [Decorators Basics](02-decorators-basics/) | Function ko wrap karke behaviour jodna |
| 03 | [Decorators Advanced](03-decorators-advanced/) | Arguments wale, class-based, stacking, methods/classes pe |
| 04 | [Iterators & Iterator Protocol](04-iterators-protocol/) | `__iter__` + `__next__` |
| 05 | [Generators](05-generators/) | `yield` se lazy values, pipelines, `send`, `yield from` |
| 06 | [itertools](06-itertools/) | Iterators ke ready-made tools |
| 07 | [functools & Functional Programming](07-functools-functional/) | map/filter/reduce, partial, lru_cache, singledispatch, lambda |
| 08 | [Context Managers](08-context-managers/) | `with` = guaranteed setup + cleanup |

## 2 minute revision
- Functions first-class: variable mein rakho, pass karo, return karo. **Closure** = inner function + enclosing variables (`nonlocal` se badlo). **Late binding** trap: `lambda i=i: i`.
- **Decorator** = `f = deco(f)`. Wrapper mein `*args, **kwargs`, `@functools.wraps`. Arguments wala = 3 layers. Stacking: neeche wala pehle lagta hai.
- **Iterable** (`__iter__`) vs **iterator** (`__next__`, one-shot, `StopIteration`).
- **Generator** = `yield` wala function; lazy, O(1) memory; `yield from`, `send`, generator expressions `( )`.
- **itertools:** `chain`, `islice`, `groupby` (pehle sort), `product`, `permutations`, `combinations`, `accumulate`, `count`, `cycle`, `pairwise`, `batched`.
- **functools:** `lru_cache`/`cache`, `partial`, `reduce`, `wraps`, `singledispatch`, `total_ordering`, `cached_property`.
- **Context manager:** `__enter__`/`__exit__` ya `@contextmanager` + `yield`; `ExitStack`, `suppress`.
