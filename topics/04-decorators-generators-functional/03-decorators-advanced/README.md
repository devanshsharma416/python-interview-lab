# 03. Decorators Advanced

## 1. Arguments wala decorator (decorator factory)
`@retry(times=3)` → pehle `retry(3)` chalta hai, jo **asli decorator** lautata hai. Isliye **3 layers**:
```python
def retry(times):              # layer 1: arguments
    def decorator(func):       # layer 2: function
        @functools.wraps(func)
        def wrapper(*a, **k):  # layer 3: har call
            ...
        return wrapper
    return decorator
```

## 2. Optional arguments wala (`@cache` aur `@cache(ttl=5)` dono chalein)
`func=None` pehla param rakho; agar function mila to seedha decorate, warna decorator lautao.

## 3. Class-based decorator
`__init__(self, func)` + `__call__(self, *args)`. **State** rakhna ho (call count, cache) to useful. `functools.update_wrapper(self, func)` lagao.
Dhyaan: methods pe lagana ho to `__get__` bhi chahiye (warna `self` nahi milta).

## 4. Stacking
```python
@a
@b
def f(): ...
```
= `f = a(b(f))`. **Neeche wala pehle lagta hai**, par call ke time `a` ka wrapper bahar se pehle chalta hai.

## 5. Methods pe decorators
Normal function decorator methods pe chalta hai kyunki `self` bhi `*args` mein aa jaata hai.

## 6. Class decorators
Class ko le kar modify karke lautao: methods add karna, registry, `@dataclass` khud class decorator hai.

## 7. Decorators with state / built-ins
`@property`, `@classmethod`, `@staticmethod`, `@functools.lru_cache`, `@functools.cache`, `@contextlib.contextmanager`, `@dataclass`, `@abstractmethod`: sab decorators hain.

## Interview sawaal
1. **Arguments wala decorator kaise?** 3 layers: factory → decorator → wrapper.
2. **Stacking order?** Bottom-up apply, top-down execute.
3. **Class-based decorator kab?** Jab state rakhni ho.
4. **Rate limiter / cache decorator likho.** Example dekho.

## Yaad rakh
> Arguments chahiye = ek layer aur. State chahiye = class.
