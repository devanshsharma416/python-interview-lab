"""08: Exceptions aur context managers.

Chala:  python3 topics/08_context_managers_exceptions.py
"""

import contextlib
import time

# ---------------------------------------------------------------
# 1. try / except / else / finally ka flow
# ---------------------------------------------------------------
def divide(a, b):
    steps = []
    try:
        result = a / b
    except ZeroDivisionError:
        steps.append("except")
        result = None
    else:                        # sirf jab koi exception NAHI aaya
        steps.append("else")
    finally:                     # hamesha (cleanup)
        steps.append("finally")
    return result, steps

assert divide(6, 3) == (2.0, ["else", "finally"])
assert divide(1, 0) == (None, ["except", "finally"])

# Multiple exceptions ek saath, aur exception object
try:
    int("abc")
except (ValueError, TypeError) as e:
    assert "invalid literal" in str(e)

# Order: specific pehle, general baad mein (warna specific kabhi nahi pakda jaayega)
# Bare `except:` mat likho: KeyboardInterrupt/SystemExit bhi pakad leta hai.
# Hierarchy: BaseException > Exception > (ValueError, KeyError -> LookupError, ...)
assert issubclass(KeyError, LookupError) and issubclass(LookupError, Exception)
assert not issubclass(KeyboardInterrupt, Exception)

# ---------------------------------------------------------------
# 2. Custom exceptions + chaining
# ---------------------------------------------------------------
class AppError(Exception):
    """Apni library ka base exception."""

class PaymentError(AppError):
    def __init__(self, order_id, reason):
        super().__init__(f"order {order_id}: {reason}")
        self.order_id = order_id

def charge(order_id):
    try:
        raise ConnectionError("gateway timeout")
    except ConnectionError as e:
        raise PaymentError(order_id, "gateway down") from e    # cause bachta hai

try:
    charge(42)
except AppError as e:                     # base class se subclass bhi pakda jaata hai
    assert isinstance(e, PaymentError) and e.order_id == 42
    assert isinstance(e.__cause__, ConnectionError)
    assert str(e) == "order 42: gateway down"

# Re-raise as-is: bas `raise`
def log_and_reraise():
    try:
        {}["missing"]
    except KeyError:
        raise                             # same exception, same traceback

try:
    log_and_reraise()
except KeyError:
    pass

# EAFP vs LBYL
config = {"port": 8080}
port = config["port"] if "port" in config else 80          # LBYL
try:                                                        # EAFP (Pythonic)
    host = config["host"]
except KeyError:
    host = "localhost"
assert (port, host) == (8080, "localhost")

# ExceptionGroup (3.11+): ek saath kai errors (jaise parallel tasks se)
try:
    raise ExceptionGroup("batch", [ValueError("a"), TypeError("b")])
except* ValueError as eg:
    assert len(eg.exceptions) == 1
except* TypeError:
    pass

# ---------------------------------------------------------------
# 3. Context managers: with = guaranteed setup + cleanup
# ---------------------------------------------------------------
class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self                        # `as t` mein yahi milta hai

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        return False                       # False/None = exception aage jaane do

with Timer() as t:
    sum(range(1000))
assert t.elapsed >= 0

class Suppress:
    def __init__(self, *exc_types):
        self.exc_types = exc_types
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc, tb):
        return exc_type is not None and issubclass(exc_type, self.exc_types)   # True = dabao

with Suppress(ZeroDivisionError):
    1 / 0
# yahan tak pahunche = exception dab gaya

# Generator-based: @contextmanager (yield se pehle setup, baad mein cleanup)
events = []

@contextlib.contextmanager
def transaction(name):
    events.append(f"begin {name}")
    try:
        yield name
        events.append("commit")
    except Exception:
        events.append("rollback")
        raise
    finally:
        events.append("close")

with transaction("t1"):
    pass
try:
    with transaction("t2"):
        raise ValueError("boom")
except ValueError:
    pass
assert events == ["begin t1", "commit", "close", "begin t2", "rollback", "close"]

# Built-in helpers
with contextlib.suppress(FileNotFoundError):
    open("/definitely/not/here.txt")

with contextlib.ExitStack() as stack:      # dynamic number of context managers
    timers = [stack.enter_context(Timer()) for _ in range(3)]
assert all(hasattr(x, "elapsed") for x in timers)

# Real world: files, locks, DB connections
# with open("data.txt") as f: ...         # file apne aap band, error aaye tab bhi
# with lock: ...                           # threading.Lock
# Ek line mein kai: with open(a) as f1, open(b) as f2: ...

print("08_context_managers_exceptions: all checks passed")
