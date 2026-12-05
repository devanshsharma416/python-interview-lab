# 07. Error Handling, Retries & Idempotency

## Error handling best practices
- **Specific exceptions pakdo**, `except Exception:` sirf top-level pe (log + 500)
- Kabhi `except: pass` mat karo (bugs chhup jaate hain)
- **Custom exception hierarchy:** `AppError → NotFound, ValidationError, PaymentFailed` → API layer inhe HTTP codes mein map kare
- `raise NewError(...) from e` → original cause bacha rahe (exception chaining)
- **EAFP** (try karo, fail pe handle) Pythonic hai vs LBYL (pehle check)
- `finally` / context managers se cleanup
- `else` block: try mein exception nahi aaya tab
- 3.11: `ExceptionGroup`, `except*`, `e.add_note("context")`

## Retries
Network fail hota hai. Par **har error retry nahi karna**.
| Retry karo | Retry mat karo |
|---|---|
| Timeout, connection reset, 503, 429 | 400 bad request, 401/403, validation error, 404 |

**Exponential backoff + jitter:** `delay = base * 2^attempt + random`. Jitter isliye ki saare clients ek saath retry na karein (thundering herd).
- Max attempts / max total time
- Har call pe **timeout** zaroor (bina timeout = hamesha ke liye latak sakta hai)
- Library: `tenacity`, `backoff`; HTTP: `httpx`/`urllib3` Retry

## Idempotency
Operation **kitni bhi baar karo, result ek hi**.
- GET, PUT, DELETE naturally idempotent; **POST nahi**
- Problem: payment request bheji, timeout hua, retry kiya → **double charge**?
- Solution: client **Idempotency-Key** (UUID) bheje; server pehli baar result save kare, same key pe saved result lautaye
- DB level: unique constraints, `INSERT ... ON CONFLICT DO NOTHING`, upserts
- Message queues (at-least-once delivery) mein consumers idempotent hone chahiye

## Interview sawaal
1. **Retry strategy?** Transient errors only, exponential backoff + jitter, max attempts, timeout.
2. **Idempotency kya hai aur kaise implement?** Same request baar-baar → same effect; idempotency key + stored response / unique constraint.
3. **Exception chaining?** `raise X from e`, `__cause__`.

## Yaad rakh
> Fail hona pakka hai. Smart retry + idempotency = double kaam nahi, double paisa nahi.
