# 07. functools & Functional Programming

## Functional programming ke idea (Python mein)
- **Pure functions:** same input → same output, koi side effect nahi
- **Immutability:** data badlo mat, naya banao
- **Higher-order functions:** function lo/lautao
- Python multi-paradigm hai: functional style use karo jahan readable ho.

## map / filter / reduce / lambda
| | Kya | Pythonic alternative |
|---|---|---|
| `map(f, it)` | Har item pe f | `[f(x) for x in it]` |
| `filter(pred, it)` | Jo pred True | `[x for x in it if pred(x)]` |
| `reduce(f, it, init)` | Sab ko ek value mein jodo | `sum`, `max`, loop (zyada readable) |
| `lambda x: ...` | Chhota anonymous function | `operator.itemgetter`, `attrgetter` |

Comprehensions aam taur pe zyada readable. `map`/`filter` lazy iterators lautate hain.

## functools ke important tools
| Tool | Kaam |
|---|---|
| `lru_cache(maxsize)` / `cache` | Memoization (recursive DP, repeated calls). Args hashable hone chahiye |
| `partial(f, *args)` | Kuch arguments pehle se fix → naya function |
| `reduce` | Fold |
| `wraps` | Decorators mein metadata |
| `singledispatch` | **Type ke hisaab se** alag implementation (function overloading jaisa) |
| `total_ordering` | `__eq__` + ek comparison se baaki sab |
| `cached_property` | Ek baar calculate hone wali property |
| `cmp_to_key` | Purane compare function ko `key=` mein |

## `operator` module
`itemgetter(1)`, `attrgetter("name")`, `methodcaller("upper")`, `add`, `mul`: lambda se tez aur clean.

## lru_cache dhyaan
- Methods pe lagaya to `self` bhi key mein → objects free nahi honge (memory leak). Module-level functions pe use karo ya `maxsize` do.
- `func.cache_info()`, `func.cache_clear()`

## Interview sawaal
1. **map vs list comprehension?** Same kaam; comprehension readable, map lazy aur kabhi tez (built-in function ke saath).
2. **lru_cache kaise kaam karta hai?** Args ko key bana ke dict mein result; LRU eviction.
3. **partial ka use?** Callback mein extra args fix karna, config wale functions.
4. **singledispatch?** Pehle argument ke type se implementation chunna.

## Yaad rakh
> Comprehension pehle, `functools` jab cache/partial/dispatch chahiye.
