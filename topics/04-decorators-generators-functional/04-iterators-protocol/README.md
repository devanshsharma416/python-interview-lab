# 04. Iterators & Iterator Protocol

## Do alag cheezein
| | Iterable | Iterator |
|---|---|---|
| Kya hai | Jis pe loop chal sake | Jo **ek-ek karke** value deta hai aur yaad rakhta hai kahan tak pahuncha |
| Method | `__iter__` (iterator lautata hai) | `__iter__` (khud ko lautata) + **`__next__`** |
| Examples | list, str, dict, set, file, range | `iter(list)`, file object, generator, `map`, `zip` |
| Dobara loop | Haan | **Nahi**, ek baar khatam to khatam |

## `for` loop andar kya karta hai
```python
it = iter(obj)            # obj.__iter__()
while True:
    try:
        x = next(it)      # it.__next__()
    except StopIteration:
        break
```

## Custom iterator
- Class mein `__iter__` (return self) aur `__next__` (agla value, ya `raise StopIteration`).
- **Better design:** container class ka `__iter__` har baar **naya iterator** (ya generator) lautaye → baar-baar loop chal sake.

## Lazy evaluation
Iterators values **maang pe** banate hain. `range(10**12)` memory nahi khaata. `map`, `filter`, `zip`, `enumerate` sab lazy iterators hain (Python 3).

## Useful
- `next(it, default)` → khatam pe default, error nahi
- `iter(callable, sentinel)` → callable ko tab tak bulao jab tak sentinel na aaye (jaise file chunks padhna)
- Iterator ek baar consume ho gaya to khaali; dobara chahiye to `list()` mein save ya naya iterator

## Interview sawaal
1. **Iterable vs iterator?** Iterable iterator deta hai; iterator `__next__` se values deta hai aur one-shot hai.
2. **`for` loop kaise kaam karta hai?** `iter()` + `next()` + `StopIteration`.
3. **`zip` ka result do baar list kiya to?** Doosri baar khaali, kyunki iterator hai.

## Yaad rakh
> Iterable = kitaab. Iterator = bookmark. Bookmark aage hi badhta hai.
