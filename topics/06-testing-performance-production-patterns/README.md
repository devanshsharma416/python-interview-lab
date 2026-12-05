# 6. Testing, Performance & Production Backend Patterns

| # | Concept | Ek line mein |
|---|---|---|
| 01 | [Testing Basics & pytest](01-pytest-basics/) | Test pyramid, pytest kaise kaam karta hai |
| 02 | [Fixtures & Parametrize](02-fixtures-parametrize/) | Setup reuse + ek test, kai inputs |
| 03 | [Mocking](03-mocking/) | Bahar ki cheezon (API, DB, time) ko nakli banana |
| 04 | [Profiling & Benchmarking](04-profiling-benchmarking/) | Andaaza nahi, measure karo |
| 05 | [Performance Tips](05-performance-tips/) | Sahi data structure, built-ins, caching, batching |
| 06 | [Logging & Config](06-logging-config/) | Structured logs, levels, env-based settings |
| 07 | [Errors, Retries & Idempotency](07-error-handling-retries-idempotency/) | Fail hona normal hai; safe retry karo |
| 08 | [Backend Patterns](08-backend-patterns/) | Caching, rate limiting, pagination, pooling, circuit breaker |

> Note: Is folder mein test cases ka **concept** samjhaya hai (README mein chhote snippets), par `example.py` files plain Python se chalti hain, pytest ki zaroorat nahi.

## 2 minute revision
- **Test pyramid:** bahut saare unit, kuch integration, thode e2e. AAA: Arrange-Act-Assert.
- **pytest:** plain `assert`, fixtures (`yield` = teardown, scopes), `parametrize`, `raises`, `tmp_path`, `monkeypatch`, `conftest.py`.
- **Mock** boundaries (HTTP, DB, time, random), apna logic nahi. `patch` wahan karo **jahan use hota hai**. `autospec=True`.
- **Measure first:** `timeit`, `cProfile`, `tracemalloc`. Big-O > micro-optimizations.
- **Perf:** set/dict lookup O(1), `"".join`, built-ins, generators, `lru_cache`, batching, I/O pe async/threads, CPU pe multiprocessing.
- **Logging:** `getLogger(__name__)`, levels, `logger.exception`, structured JSON, request id; secrets log mat karo. Config env vars se (12-factor).
- **Retries:** sirf transient errors, exponential backoff + jitter, max attempts, timeouts; **idempotency key** taaki retry pe double charge na ho.
- **Backend:** cache-aside + TTL, token bucket rate limit, cursor pagination, connection pooling, circuit breaker, background jobs.
