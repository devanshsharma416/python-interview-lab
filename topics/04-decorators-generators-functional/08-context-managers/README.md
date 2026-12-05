# 08. Context Managers

## Ek line mein
`with` block **setup aur cleanup ki guarantee** deta hai, chahe andar exception aaye ya `return` ho.

## Simple explanation
```python
with open("data.txt") as f:
    data = f.read()
# yahan file apne aap band, error aaye tab bhi
```
Bina `with` ke `try/finally` likhna padta. Context manager wahi pattern reusable bana deta hai.

## Do tareeke se banao
**1. Class:**
```python
class Timer:
    def __enter__(self):  ...; return self        # `as` mein yahi milta hai
    def __exit__(self, exc_type, exc, tb): ...    # cleanup; True return = exception dabao
```
**2. Generator + `@contextmanager`:**
```python
@contextmanager
def timer():
    start = time.time()        # __enter__
    try:
        yield                  # with block yahan chalta hai
    finally:
        print(time.time() - start)   # __exit__
```
`try/finally` zaroor lagao, warna exception pe cleanup nahi chalega.

## `__exit__` ke arguments
`exc_type, exc_value, traceback`: exception nahi aaya to teeno `None`. **True** return kiya to exception suppress, False/None to aage jaayega.

## contextlib ke helpers
| Tool | Kaam |
|---|---|
| `contextmanager` | Generator se context manager |
| `suppress(Exc)` | Ye exception ignore |
| `ExitStack` | Dynamic number of context managers |
| `closing(obj)` | `obj.close()` guarantee |
| `redirect_stdout` | Print ko kahin aur bhejo |
| `nullcontext` | "Kuch nahi" wala placeholder |
| `asynccontextmanager` | `async with` ke liye |

## Real uses
Files, DB transactions (commit/rollback), locks, timers, temporary settings/env change, network connections, test mocks (`patch`).

## Interview sawaal
1. **Context manager kya hai?** `__enter__`/`__exit__` wala object jo `with` mein setup/cleanup guarantee kare.
2. **Exception suppress kaise?** `__exit__` se True.
3. **Generator se kaise banaoge?** `@contextmanager`, `yield` se pehle setup, `finally` mein cleanup.

## Yaad rakh
> `with` = "kaam ke baad safai pakki".
