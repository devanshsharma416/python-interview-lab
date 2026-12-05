"""Backend patterns: python3 example.py"""

import queue
import threading
import time
from collections.abc import Callable
from dataclasses import dataclass, field


# 1. Cache-aside with TTL
class TTLCache:
    def __init__(self, ttl: float) -> None:
        self.ttl = ttl
        self._data: dict[str, tuple[float, object]] = {}

    def get(self, key: str):
        item = self._data.get(key)
        if item is None or item[0] < time.monotonic():
            self._data.pop(key, None)
            return None
        return item[1]

    def set(self, key: str, value) -> None:
        self._data[key] = (time.monotonic() + self.ttl, value)

    def delete(self, key: str) -> None:
        self._data.pop(key, None)

DB = {"user:1": {"name": "Ravi"}}
db_hits = 0
cache = TTLCache(ttl=0.2)

def get_user(key: str):
    global db_hits
    if (cached := cache.get(key)) is not None:
        return cached, "cache"
    db_hits += 1
    value = DB[key]
    cache.set(key, value)
    return value, "db"

def update_user(key: str, value: dict) -> None:
    DB[key] = value
    cache.delete(key)                          # invalidate

print("1. cache-aside:", [get_user("user:1")[1] for _ in range(3)])
update_user("user:1", {"name": "Ravi K"})
print("   update ke baad:", get_user("user:1"))
time.sleep(0.25)
print("   TTL expire ke baad:", get_user("user:1")[1], "| total db hits:", db_hits)


# 2. Token bucket rate limiter
class TokenBucket:
    def __init__(self, capacity: int, refill_per_sec: float) -> None:
        self.capacity = capacity
        self.tokens = float(capacity)
        self.rate = refill_per_sec
        self.last = time.monotonic()
        self.lock = threading.Lock()

    def allow(self) -> bool:
        with self.lock:
            now = time.monotonic()
            self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
            self.last = now
            if self.tokens >= 1:
                self.tokens -= 1
                return True
            return False

limiter = TokenBucket(capacity=3, refill_per_sec=10)
burst = ["200" if limiter.allow() else "429" for _ in range(5)]
time.sleep(0.2)                                 # ~2 tokens refill
later = ["200" if limiter.allow() else "429" for _ in range(3)]
print("2. token bucket burst:", burst, "| 200ms baad:", later)


# 3. Offset vs cursor pagination
ROWS = [{"id": i, "title": f"post {i}"} for i in range(1, 26)]

def offset_page(page: int, size: int):
    start = (page - 1) * size
    return ROWS[start:start + size]

def cursor_page(after_id: int | None, size: int):
    items = [r for r in ROWS if after_id is None or r["id"] > after_id][:size]   # SQL: WHERE id > :after ORDER BY id LIMIT :size
    next_cursor = items[-1]["id"] if len(items) == size else None
    return items, next_cursor

print("3. offset page 2:", [r["id"] for r in offset_page(2, 10)])
cursor, pages = None, []
while True:
    items, cursor = cursor_page(cursor, 10)
    pages.append([r["id"] for r in items])
    if cursor is None:
        break
print("   cursor pages:", [f"{p[0]}-{p[-1]}" for p in pages])


# 4. Connection pool
class FakeConnection:
    created = 0
    def __init__(self) -> None:
        FakeConnection.created += 1
        self.id = FakeConnection.created
    def query(self, sql: str) -> str:
        time.sleep(0.01)
        return f"conn{self.id}: {sql}"

class ConnectionPool:
    def __init__(self, size: int) -> None:
        self._pool: queue.Queue[FakeConnection] = queue.Queue()
        for _ in range(size):
            self._pool.put(FakeConnection())

    def run(self, sql: str, timeout: float = 1.0) -> str:
        conn = self._pool.get(timeout=timeout)   # khaali ho to wait
        try:
            return conn.query(sql)
        finally:
            self._pool.put(conn)                 # wapas pool mein

pool = ConnectionPool(size=3)
results: list[str] = []
threads = [threading.Thread(target=lambda i=i: results.append(pool.run(f"SELECT {i}"))) for i in range(10)]
for t in threads: t.start()
for t in threads: t.join()
print(f"4. pool: {len(results)} queries, sirf {FakeConnection.created} connections bane")


# 5. Circuit breaker
@dataclass
class CircuitBreaker:
    failure_threshold: int = 3
    reset_timeout: float = 0.2
    state: str = "CLOSED"
    failures: int = 0
    opened_at: float = 0.0
    log: list[str] = field(default_factory=list)

    def call(self, func: Callable[[], str]) -> str:
        if self.state == "OPEN":
            if time.monotonic() - self.opened_at < self.reset_timeout:
                self.log.append("fail-fast")
                raise RuntimeError("circuit open")
            self.state = "HALF_OPEN"
        try:
            result = func()
        except Exception:
            self.failures += 1
            if self.state == "HALF_OPEN" or self.failures >= self.failure_threshold:
                self.state, self.opened_at = "OPEN", time.monotonic()
            self.log.append(f"fail->{self.state}")
            raise
        self.state, self.failures = "CLOSED", 0
        self.log.append("ok")
        return result

service_up = False
def payment_service() -> str:
    if not service_up:
        raise ConnectionError("down")
    return "paid"

cb = CircuitBreaker()
for _ in range(5):
    try:
        cb.call(payment_service)
    except Exception:
        pass
time.sleep(0.25)
service_up = True
cb.call(payment_service)
print("5. circuit breaker:", cb.log, "| final:", cb.state)


# 6. Background job queue (worker thread)
jobs: queue.Queue = queue.Queue()
done: list[str] = []

def worker() -> None:
    while (job := jobs.get()) is not None:
        done.append(f"email sent to {job}")
        jobs.task_done()

w = threading.Thread(target=worker)
w.start()
for user in ("ravi", "neha", "amit"):
    jobs.put(user)                               # API turant 202 lautata
jobs.join()
jobs.put(None)                                   # shutdown signal
w.join()
print("6. background jobs:", done)
