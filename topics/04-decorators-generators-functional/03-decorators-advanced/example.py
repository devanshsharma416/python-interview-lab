"""Decorators advanced: python3 example.py"""

import functools
import time


# 1. Decorator factory: retry with backoff
def retry(times=3, exceptions=(Exception,), backoff=0.01):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    if attempt == times:
                        raise
                    print(f"   attempt {attempt} fail ({e}), retry...")
                    time.sleep(backoff * 2 ** attempt)        # exponential backoff
        return wrapper
    return decorator

state = {"n": 0}

@retry(times=3, exceptions=(ConnectionError,))
def call_api():
    state["n"] += 1
    if state["n"] < 3:
        raise ConnectionError("timeout")
    return "200 OK"

print("1.", call_api())


# 2. Optional arguments: @memo aur @memo(maxsize=2) dono
def memo(func=None, *, maxsize=128):
    def decorator(f):
        cache = {}
        @functools.wraps(f)
        def wrapper(*args):
            if args not in cache:
                if len(cache) >= maxsize:
                    cache.pop(next(iter(cache)))        # sabse purana hatao
                cache[args] = f(*args)
            return cache[args]
        wrapper.cache = cache
        return wrapper
    return decorator(func) if func else decorator

@memo
def square(x):
    return x * x

@memo(maxsize=2)
def cube(x):
    return x ** 3

square(3); square(3)
cube(1); cube(2); cube(3)
print("2. square cache:", square.cache, "| cube cache (max 2):", cube.cache)


# 3. Class-based decorator with state
class CountCalls:
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        return self.func(*args, **kwargs)

@CountCalls
def ping():
    return "pong"

ping(); ping(); ping()
print("3. ping called", ping.calls, "times")


# 4. Rate limiter (simple fixed window)
def rate_limit(max_calls, per_seconds):
    def decorator(func):
        calls = []
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            now = time.monotonic()
            while calls and now - calls[0] > per_seconds:
                calls.pop(0)
            if len(calls) >= max_calls:
                raise RuntimeError("Rate limit exceeded")
            calls.append(now)
            return func(*args, **kwargs)
        return wrapper
    return decorator

@rate_limit(max_calls=2, per_seconds=1)
def send_otp():
    return "sent"

results = []
for _ in range(3):
    try:
        results.append(send_otp())
    except RuntimeError as e:
        results.append(str(e))
print("4.", results)


# 5. Stacking order
def tag(name):
    def decorator(func):
        @functools.wraps(func)
        def wrapper():
            print(f"   enter {name}")
            result = f"<{name}>{func()}</{name}>"
            print(f"   exit {name}")
            return result
        return wrapper
    return decorator

@tag("b")
@tag("i")
def text():
    return "hi"

print("5. stacking:")
print("  ", text())


# 6. Method pe decorator + class decorator
def validate_positive(func):
    @functools.wraps(func)
    def wrapper(self, amount):
        if amount <= 0:
            raise ValueError("amount positive ho")
        return func(self, amount)
    return wrapper

def auto_str(cls):
    cls.__str__ = lambda self: f"{cls.__name__}{vars(self)}"
    return cls

@auto_str
class Wallet:
    def __init__(self):
        self.balance = 0

    @validate_positive
    def add(self, amount):
        self.balance += amount
        return self

print("6.", Wallet().add(50))
