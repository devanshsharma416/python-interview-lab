# 01. First-class Functions & Closures

## First-class functions
Python mein function **ek value** hai, jaise int ya string:
- Variable mein rakh sakte ho: `f = print`
- Argument mein bhej sakte ho: `sorted(data, key=len)`
- Function se return kar sakte ho
- List/dict mein rakh sakte ho: `ops = {"+": add, "-": sub}`
**Higher-order function** = jo function le ya lautaye (`map`, `sorted`, decorators).

## Scope: LEGB
Naam dhundhne ka order: **L**ocal → **E**nclosing (bahar wala function) → **G**lobal (module) → **B**uilt-in.
- Function ke andar kahin bhi `x = ...` → poore function mein `x` local (assignment se pehle padha to `UnboundLocalError`).
- Global badalna: `global x`. Enclosing badalna: `nonlocal x`.

## Closure
Inner function jo **enclosing function ke variables yaad rakhta hai**, outer function khatam hone ke baad bhi.
```python
def multiplier(n):
    def mul(x): return x * n   # n yaad hai
    return mul
triple = multiplier(3)
```
- Yaad rakha data `triple.__closure__` mein "cells" ke roop mein.
- Use: decorators, factories, callbacks, chhota state bina class ke.

## Late binding trap
```python
funcs = [lambda: i for i in range(3)]   # sab 2 lautayenge
```
Closure **variable** yaad rakhta hai, value nahi; value call ke time padhi jaati hai. Fix: `lambda i=i: i` ya `functools.partial`.

## Interview sawaal
1. **Closure kya hai?** Inner function + enclosing scope ke variables jo baad tak zinda rahein.
2. **`nonlocal` vs `global`?** Enclosing function ka variable vs module ka variable.
3. **Late binding kya hai?** Closure variable ki value call-time pe padhta hai.

## Yaad rakh
> Closure = function jo apne ghar (enclosing scope) ki yaadein saath le jaata hai.
