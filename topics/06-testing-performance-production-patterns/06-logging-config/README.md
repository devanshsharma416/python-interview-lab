# 06. Logging & Configuration

## print vs logging
| print | logging |
|---|---|
| Sirf stdout | Kahin bhi bhejo (file, stdout, ELK, Datadog) |
| Levels nahi | DEBUG / INFO / WARNING / ERROR / CRITICAL |
| Production mein band karna mushkil | Level se control |
| Context nahi | Time, module, line, request id |

## Basics
```python
import logging
logger = logging.getLogger(__name__)      # har module ka apna logger

logger.info("order placed", extra={"order_id": 42})
try: ...
except Exception:
    logger.exception("payment failed")    # ERROR + traceback
```
- Config **ek baar** app start pe (`logging.basicConfig` / `dictConfig`), libraries mein config mat karo
- Logger hierarchy: `app.api` ka parent `app`; messages upar propagate hote hain
- Lazy formatting: `logger.debug("user %s", uid)` (f-string har baar ban jaata hai, level off ho tab bhi)

## Levels kab
| Level | Kab |
|---|---|
| DEBUG | Developer details, production mein off |
| INFO | Normal events: started, order placed |
| WARNING | Kuch ajeeb par chal raha (retry, deprecated) |
| ERROR | Operation fail |
| CRITICAL | System down |

## Production logging
- **Structured (JSON) logs**: machine search kar sake (`{"level":"INFO","msg":"...","order_id":42}`)
- **Correlation / request ID** har log mein (contextvars se)
- **Secrets/PII kabhi log mat karo** (passwords, tokens, card numbers); mask karo
- Log rotation (`RotatingFileHandler`) ya stdout pe likho aur platform (Docker/K8s) collect kare
- Logs + **metrics** (Prometheus) + **traces** (OpenTelemetry) = observability

## Configuration (12-factor app)
- Config **environment variables** se, code mein hardcode nahi
- Ek central `Settings` object (pydantic-settings ya dataclass + `os.environ`)
- Startup pe validate: required missing ho to turant fail
- `.env` sirf local; secrets vault/secret manager mein; `.env` git mein nahi

## Interview sawaal
1. **print ki jagah logging kyun?** Levels, handlers, format, production control.
2. **`logger.exception` vs `logger.error`?** exception traceback bhi jodta hai (except block mein).
3. **Request ID har log mein kaise?** contextvars + logging Filter / middleware.
4. **Config kaise manage karte ho?** Env vars + typed settings + startup validation.

## Yaad rakh
> Logs = production ki CCTV. Structured, levelled, aur bina secrets ke.
