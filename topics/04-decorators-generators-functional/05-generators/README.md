# 05. Generators

## Ek line mein
Generator = `yield` wala function. Ye **ek-ek value maang pe** banata hai aur beech mein **pause** ho jaata hai. Memory bahut kam.

## Simple explanation
List = poora khana ek saath plate mein. Generator = waiter jo ek-ek roti garam laata hai jab tum maango.

```python
def countdown(n):
    while n > 0:
        yield n      # value do, yahin ruk jao
        n -= 1       # agle next() pe yahan se shuru
```
Call karne se function chalta nahi, **generator object** milta hai. `next()` / `for` se chalta hai.

## `return` vs `yield`
| `return` | `yield` |
|---|---|
| Value deke function khatam | Value deke **pause**, state yaad |
| Ek value | Kai values, ek-ek karke |

## Generator expression
`(x * x for x in data)` → list comprehension jaisa par lazy. Function ke andar akela argument ho to brackets optional: `sum(x*x for x in data)`.

## Kab use karein
- **Badi files** line-by-line (pura file memory mein nahi)
- **Infinite sequences** (IDs, fibonacci)
- **Data pipelines:** read → filter → transform → write, har step lazy
- **Streaming** API responses

## Advanced
- **`yield from sub`**: sub-generator ki saari values delegate (recursion mein bhi)
- **`gen.send(value)`**: generator ke andar value bhejna (`x = yield`), coroutine style
- **`gen.close()`** / `gen.throw(exc)`
- Generator ka `return value` → `StopIteration.value` mein
- Generator **ek baar** hi chalta hai

## Interview sawaal
1. **Generator kya hai, list se better kab?** Lazy; bada/infinite data, memory O(1).
2. **`yield from`?** Sub-iterable delegate.
3. **Generator function vs normal function call mein fark?** Generator call body nahi chalata, generator object deta hai.

## Yaad rakh
> Generator = garam roti wala waiter. Jitna maango, utna aata hai.
