# 08. Production Backend Patterns

## 1. Caching
| Strategy | Kaise |
|---|---|
| **Cache-aside** (sabse common) | Read: cache dekho → miss pe DB → cache mein daalo (TTL). Write: DB update + cache **invalidate** |
| Write-through | Write cache + DB dono saath |
| Write-behind | Pehle cache, DB baad mein (async) |
- **TTL** zaroor; **invalidation** sabse mushkil part
- **Cache stampede:** popular key expire → hazaron requests DB pe. Fix: lock/single-flight, TTL jitter, early refresh
- Layers: in-process (`lru_cache`), Redis, CDN, HTTP cache headers

## 2. Rate limiting
| Algorithm | Idea |
|---|---|
| Fixed window | Har minute N requests (boundary pe burst) |
| Sliding window | Last 60 sec mein N |
| **Token bucket** | Bucket mein tokens refill rate se; request = 1 token. Burst allow, average control |
| Leaky bucket | Constant rate se process |
Distributed: Redis (`INCR` + `EXPIRE`, ya Lua script). Response: **429 Too Many Requests** + `Retry-After`.

## 3. Pagination
| Type | Pros | Cons |
|---|---|---|
| Offset/limit (`?page=5`) | Simple, page jump | Bade offset slow; data badle to duplicates/skip |
| **Cursor/keyset** (`?after=id_123`) | Fast (index), stable | Page number jump nahi |
`WHERE id > :last_id ORDER BY id LIMIT 20`

## 4. Connection pooling
Har request pe naya DB connection = slow (TCP + auth). **Pool** connections reuse karta hai. SQLAlchemy `pool_size`, `max_overflow`; `pgbouncer`. HTTP clients bhi (`httpx.Client` reuse karo, har call pe naya mat banao).

## 5. Circuit breaker
Downstream service baar-baar fail ho rahi → kuch der ke liye calls **band** (fail fast), phir thoda test (half-open). States: CLOSED → OPEN → HALF_OPEN.

## 6. Background jobs & queues
Email, reports, image processing → Celery/RQ/arq + Redis/RabbitMQ/Kafka. API turant 202 Accepted. Consumers **idempotent**, retries, dead-letter queue.

## 7. Aur zaroori cheezein
- **Health checks:** `/health` (liveness), `/ready` (readiness: DB connected?)
- **Graceful shutdown:** SIGTERM pe naye requests band, chal rahe complete
- **Timeouts everywhere**
- **Optimistic locking** (version column) concurrent updates ke liye
- **Outbox pattern:** DB write + event publish atomic
- **Observability:** logs, metrics, traces

## Interview sawaal
1. **Cache invalidation kaise?** Write pe delete key, TTL, versioned keys; stampede protection.
2. **Rate limiter design karo.** Token bucket, Redis mein per-user key.
3. **Offset vs cursor pagination?** Cursor bade data pe fast aur consistent.
4. **Circuit breaker kyun?** Cascading failures rokna, fail fast.

## Yaad rakh
> Cache se speed, rate limit se suraksha, pagination se control, pool se efficiency, circuit breaker se resilience.
