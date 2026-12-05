"""Errors, retries, idempotency: python3 example.py"""

import functools
import random
import time
import uuid


# 1. Custom exception hierarchy -> HTTP mapping
class AppError(Exception):
    status = 500

class NotFound(AppError):
    status = 404

class ValidationError(AppError):
    status = 400

class TransientError(AppError):          # retry-able
    status = 503

def to_http(exc: Exception) -> tuple[int, str]:
    if isinstance(exc, AppError):
        return exc.status, str(exc)
    return 500, "internal error"          # unknown: detail mat dikhao

for e in (NotFound("order 9 nahi mila"), ValidationError("qty > 0"), KeyError("x")):
    print("1.", type(e).__name__, "->", to_http(e))


# 2. Exception chaining + add_note
def load_config(raw: str) -> dict:
    try:
        key, value = raw.split("=")
        return {key: int(value)}
    except ValueError as e:
        err = ValidationError(f"bad config line {raw!r}")
        err.add_note("format: KEY=<int>")
        raise err from e

try:
    load_config("port=abc")
except ValidationError as e:
    print("2.", e, "| cause:", repr(e.__cause__), "| note:", e.__notes__)


# 3. Retry with exponential backoff + jitter (sirf transient errors)
def retry(max_attempts=4, base=0.01, retry_on=(TransientError,)):
    def deco(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except retry_on as e:
                    if attempt == max_attempts - 1:
                        raise
                    delay = base * 2 ** attempt + random.uniform(0, base)
                    print(f"   attempt {attempt + 1} failed ({e}); {delay * 1000:.0f} ms baad retry")
                    time.sleep(delay)
        return wrapper
    return deco

calls = {"n": 0}

@retry()
def flaky_inventory_api():
    calls["n"] += 1
    if calls["n"] < 3:
        raise TransientError("503 service unavailable")
    return {"stock": 12}

print("3.", flaky_inventory_api())

@retry()
def bad_request():
    raise ValidationError("invalid sku")       # retry nahi hona chahiye

try:
    bad_request()
except ValidationError as e:
    print("   non-transient turant fail:", e)


# 4. Idempotency key: retry pe double charge nahi
class PaymentService:
    def __init__(self) -> None:
        self.balance = 1000
        self._processed: dict[str, dict] = {}       # prod: Redis/DB with TTL + unique constraint

    def charge(self, idempotency_key: str, amount: int) -> dict:
        if idempotency_key in self._processed:
            return {**self._processed[idempotency_key], "replayed": True}
        self.balance -= amount
        result = {"txn_id": uuid.uuid4().hex[:8], "amount": amount, "balance": self.balance}
        self._processed[idempotency_key] = result
        return result

svc = PaymentService()
key = str(uuid.uuid4())
first = svc.charge(key, 300)
retry_same = svc.charge(key, 300)               # client ne timeout ke baad retry kiya
print("4. first:", first)
print("   retry:", retry_same)
print("   final balance:", svc.balance, "(700, 400 nahi)")


# 5. EAFP vs LBYL
config = {"timeout": 5}
timeout = config["timeout"] if "timeout" in config else 30     # LBYL
try:                                                             # EAFP
    retries = config["retries"]
except KeyError:
    retries = 3
print("5.", timeout, retries, "| ya simply:", config.get("retries", 3))
