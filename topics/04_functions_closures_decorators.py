"""04: Functions, *args/**kwargs, scope (LEGB), closures, decorators, functools.

Chala:  python3 topics/04_functions_closures_decorators.py
"""

import functools
import time

# ---------------------------------------------------------------
# 1. Functions first-class objects hain
# ---------------------------------------------------------------
def shout(text):
    return text.upper()

speak = shout                       # variable mein
assert speak("hi") == "HI"
assert list(map(shout, ["a", "b"])) == ["A", "B"]   # argument ki tarah
assert shout.__name__ == "shout"

# ---------------------------------------------------------------
# 2. Parameters: positional, keyword, default, *args, **kwargs,
#    positional-only (/) aur keyword-only (*)
# ---------------------------------------------------------------
def demo(a, b=2, *args, c, d=4, **kwargs):
    return a, b, args, c, d, kwargs

assert demo(1, c=3) == (1, 2, (), 3, 4, {})
assert demo(1, 5, 6, 7, c=3, z=9) == (1, 5, (6, 7), 3, 4, {"z": 9})

def pos_only(x, y, /, *, scale):    # x,y sirf position se; scale sirf naam se
    return (x + y) * scale
assert pos_only(1, 2, scale=10) == 30

# Call side unpacking
def add3(a, b, c):
    return a + b + c
assert add3(*[1, 2], **{"c": 3}) == 6

# ---------------------------------------------------------------
# 3. Scope: LEGB (Local, Enclosing, Global, Built-in)
# ---------------------------------------------------------------
counter = 0

def increment_global():
    global counter                  # bina iske counter += 1 -> UnboundLocalError
    counter += 1

increment_global()
assert counter == 1

# ---------------------------------------------------------------
# 4. Closures
# ---------------------------------------------------------------
def make_multiplier(n):
    def multiply(x):
        return x * n                # n enclosing scope se yaad hai
    return multiply

triple = make_multiplier(3)
assert triple(5) == 15
assert triple.__closure__[0].cell_contents == 3     # closure ka "yaad" rakha hua data

def make_counter():
    count = 0
    def inc():
        nonlocal count              # enclosing variable ko BADALNA hai to nonlocal
        count += 1
        return count
    return inc

c = make_counter()
c(); c()
assert c() == 3

# Late binding trap
fns = [lambda: i for i in range(3)]
assert [f() for f in fns] == [2, 2, 2]
fns = [lambda i=i: i for i in range(3)]
assert [f() for f in fns] == [0, 1, 2]

# ---------------------------------------------------------------
# 5. Decorators: @deco  ==  func = deco(func)
# ---------------------------------------------------------------
def timer(func):
    @functools.wraps(func)                    # naam, docstring bachao
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        wrapper.last_elapsed = time.perf_counter() - start
        return result
    return wrapper

@timer
def slow_add(a, b):
    """Do numbers jodo."""
    return a + b

assert slow_add(2, 3) == 5
assert slow_add.__name__ == "slow_add" and slow_add.__doc__ == "Do numbers jodo."
assert slow_add.last_elapsed >= 0
assert slow_add.__wrapped__(1, 1) == 2        # wraps original bhi deta hai

# Argument wala decorator: 3 layers
def retry(times, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_error = e
            raise last_error
        return wrapper
    return decorator

attempts = {"n": 0}

@retry(times=3, exceptions=(ConnectionError,))
def flaky():
    attempts["n"] += 1
    if attempts["n"] < 3:
        raise ConnectionError("network")
    return "ok"

assert flaky() == "ok" and attempts["n"] == 3

# Stateful decorator: class-based
class CountCalls:
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        return self.func(*args, **kwargs)

@CountCalls
def greet(name):
    return f"hi {name}"

greet("a"); greet("b")
assert greet.calls == 2

# Decorator stacking: neeche wala pehle lagta hai
def bold(f):
    return lambda: "<b>" + f() + "</b>"
def italic(f):
    return lambda: "<i>" + f() + "</i>"

@bold
@italic
def word():
    return "x"
assert word() == "<b><i>x</i></b>"           # bold(italic(word))

# Memoize decorator khud se (lru_cache ka simple version)
def memoize(func):
    cache = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper

@memoize
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
assert fib(80) == 23416728348467685          # bina memo ke ye kabhi khatam nahi hota

# ---------------------------------------------------------------
# 6. functools
# ---------------------------------------------------------------
@functools.lru_cache(maxsize=None)            # 3.9+: @functools.cache
def ways(n):
    return 1 if n <= 1 else ways(n - 1) + ways(n - 2)
assert ways(50) == 20365011074
assert ways.cache_info().hits > 0

power_of_2 = functools.partial(pow, 2)        # pehla arg fix
assert power_of_2(10) == 1024
assert functools.reduce(lambda acc, x: acc * x, [1, 2, 3, 4]) == 24

@functools.singledispatch                     # type ke hisaab se alag function
def describe(x):
    return "something"

@describe.register
def _(x: int):
    return "int"

@describe.register
def _(x: list):
    return "list"

assert describe(5) == "int" and describe([1]) == "list" and describe("s") == "something"

# lambda: ek expression, chhote key functions ke liye
assert sorted(["bb", "a", "ccc"], key=lambda s: len(s)) == ["a", "bb", "ccc"]

print("04_functions_closures_decorators: all checks passed")
