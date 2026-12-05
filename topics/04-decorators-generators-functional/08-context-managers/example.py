"""Context managers: python3 example.py"""

import contextlib
import io
import os
import time


# 1. Class-based: timer
class Timer:
    def __init__(self, label):
        self.label = label

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        print(f"1. {self.label}: {self.elapsed * 1000:.2f} ms (error: {exc_type.__name__ if exc_type else None})")
        return False                       # exception aage jaane do

with Timer("sum") as t:
    sum(range(100_000))


# 2. Generator-based: DB transaction (commit/rollback)
@contextlib.contextmanager
def transaction(db):
    db.append("BEGIN")
    try:
        yield db
        db.append("COMMIT")
    except Exception:
        db.append("ROLLBACK")
        raise
    finally:
        db.append("CLOSE")

log = []
with transaction(log):
    log.append("INSERT order")
try:
    with transaction(log):
        log.append("INSERT payment")
        raise ValueError("card declined")
except ValueError:
    pass
print("2.", log)


# 3. Temporary environment variable
@contextlib.contextmanager
def temp_env(key, value):
    old = os.environ.get(key)
    os.environ[key] = value
    try:
        yield
    finally:
        if old is None:
            del os.environ[key]
        else:
            os.environ[key] = old

with temp_env("APP_MODE", "test"):
    inside = os.environ["APP_MODE"]
print("3. andar:", inside, "| bahar:", os.environ.get("APP_MODE"))


# 4. Exception suppress
class IgnoreErrors:
    def __init__(self, *types):
        self.types = types
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc, tb):
        return exc_type is not None and issubclass(exc_type, self.types)

with IgnoreErrors(KeyError):
    {}["missing"]
with contextlib.suppress(FileNotFoundError):
    open("/no/such/file")
print("4. dono errors dab gaye")


# 5. ExitStack: kitne context managers pata nahi
files = [io.StringIO(f"file{i}") for i in range(3)]
with contextlib.ExitStack() as stack:
    opened = [stack.enter_context(contextlib.closing(f)) for f in files]
    print("5.", [f.read() for f in opened])
print("   sab closed:", all(f.closed for f in files))


# 6. redirect_stdout
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    print("ye screen pe nahi jaayega")
print("6. capture kiya:", buf.getvalue().strip())
