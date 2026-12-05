# 02. Decorators Basics

## Ek line mein
Decorator ek function hai jo **doosre function ko le kar uske around extra kaam jod deta hai**, original code badle bina.

## Simple explanation
Gift (function) ko wrapping paper (decorator) mein lapet do. Gift wahi hai, bas upar se kuch extra (logging, timing, auth check).

```python
@timer
def report(): ...
```
bilkul same hai:
```python
report = timer(report)
```

## Standard template
```python
import functools

def my_decorator(func):
    @functools.wraps(func)                 # naam, docstring bachao
    def wrapper(*args, **kwargs):          # kuch bhi arguments accept
        # pehle ka kaam
        result = func(*args, **kwargs)     # asli function
        # baad ka kaam
        return result                       # result lautana mat bhoolna
    return wrapper
```

## `functools.wraps` kyun?
Bina iske `report.__name__` = `"wrapper"` ho jaata hai, docstring gayab, debugging/logging/docs gadbad. `wraps` original ki details copy karta hai aur `__wrapped__` bhi deta hai.

## Common real-world decorators
- **Logging / timing**
- **Retry** on failure
- **Caching** (`@lru_cache`)
- **Auth / permission check** (`@login_required` in Django/Flask)
- **Validation** of inputs
- **Rate limiting**
- **Routes register** karna (`@app.get("/users")` in FastAPI)

## Decorator kab chalta hai?
Decorator **function define hote waqt** (import time) chalta hai, wrapper **har call pe**.

## Interview sawaal
1. **Decorator kya hai? Ek likh ke dikhao.** Upar ka template + timer/logger.
2. **`@functools.wraps` kyun?** Metadata preserve.
3. **`*args, **kwargs` kyun?** Decorator kisi bhi signature wale function pe lage.

## Yaad rakh
> `@deco` = `func = deco(func)`. Wrapper banao, wraps lagao, result lautao.
