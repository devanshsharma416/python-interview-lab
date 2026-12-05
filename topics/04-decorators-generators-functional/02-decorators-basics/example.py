"""Decorators basics: python3 example.py"""

import functools
import time


# 1. Bina @ ke samjho
def shout(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).upper()
    return wrapper

def greet(name):
    return f"hello {name}"

greet_loud = shout(greet)                  # yahi @shout karta hai
print("1.", greet_loud("ravi"))


# 2. Timer decorator (with wraps)
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"   {func.__name__} took {(time.perf_counter() - start) * 1000:.1f} ms")
        return result
    return wrapper

@timer
def slow_sum(n):
    """1 se n tak jodo."""
    return sum(range(n))

print("2.", slow_sum(1_000_000))
print("   naam bacha:", slow_sum.__name__, "| doc:", slow_sum.__doc__)


# 3. Bina wraps ke kya hota hai
def no_wraps(func):
    def wrapper(*a, **k):
        return func(*a, **k)
    return wrapper

@no_wraps
def important():
    """Zaroori docs."""

print("3. bina wraps:", important.__name__, important.__doc__)


# 4. Logging decorator
def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        params = ", ".join([repr(a) for a in args] + [f"{k}={v!r}" for k, v in kwargs.items()])
        result = func(*args, **kwargs)
        print(f"   {func.__name__}({params}) -> {result!r}")
        return result
    return wrapper

@log_calls
def add(a, b=0):
    return a + b

print("4.")
add(2, b=3)


# 5. Auth check decorator
current_user = {"name": "ravi", "role": "viewer"}

def admin_only(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if current_user["role"] != "admin":
            raise PermissionError(f"{func.__name__} sirf admin ke liye")
        return func(*args, **kwargs)
    return wrapper

@admin_only
def delete_user(uid):
    return f"user {uid} deleted"

try:
    delete_user(5)
except PermissionError as e:
    print("5.", e)


# 6. Decorator define-time pe chalta hai: registry pattern
ROUTES = {}

def route(path):
    def register(func):
        ROUTES[path] = func                # import ke waqt hi register
        return func
    return register

@route("/home")
def home():
    return "Home page"

print("6. Routes:", list(ROUTES), "->", ROUTES["/home"]())
