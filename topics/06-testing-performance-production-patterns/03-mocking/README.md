# 03. Mocking

## Ek line mein
Mock = **nakli object** jo asli dependency (HTTP API, DB, email, time, random) ki jagah le leta hai, taaki test **fast, deterministic aur isolated** ho.

## Kya mock karein, kya nahi
- ✅ Mock: network calls, 3rd-party APIs, email/SMS, current time, random, file system (kabhi), slow cheezein
- ❌ Mock mat: apna business logic, simple data classes. Bahut zyada mocking = test implementation se chipak jaata hai (brittle)

## `unittest.mock` tools
| Tool | Kaam |
|---|---|
| `Mock()` / `MagicMock()` | Koi bhi attribute/method; MagicMock dunder bhi support |
| `m.return_value = x` | Call pe kya lautaye |
| `m.side_effect = Exc / [a, b] / func` | Exception phenko / har call pe alag value / custom logic |
| `m.assert_called_once_with(...)` | Check kaise bulaya gaya |
| `m.call_count`, `m.call_args_list` | Kitni baar, kin args se |
| `patch("module.name")` | Temporarily asli cheez replace (decorator / context manager) |
| `patch.object(obj, "attr")` | Object ka attribute patch |
| `create_autospec` / `autospec=True` | Mock asli signature follow kare (galat args pe error) |
| `AsyncMock` | async functions ke liye |

## Sabse common galti: kahan patch karein
**Jahan use ho raha hai wahan patch karo, jahan define hai wahan nahi.**
```python
# app/service.py
from app.client import fetch_user      # naam service mein copy ho gaya
# test: patch("app.service.fetch_user")  ✅
#       patch("app.client.fetch_user")   ❌ (service ke paas purana reference)
```

**Doosra trap:** poora `datetime` module patch kiya to uske andar `datetime.datetime(...)` bhi mock ban jaata hai. Fake values patch se **pehle** banao (ya `freezegun`/`time-machine` library use karo).

## pytest ka `monkeypatch`
`monkeypatch.setattr(module, "func", fake)`, `monkeypatch.setenv("KEY", "v")`: test ke baad auto-undo.

## Mock vs Stub vs Fake vs Spy
| | Matlab |
|---|---|
| **Stub** | Fixed answer deta hai |
| **Mock** | Answer + check karta hai kaise bulaya gaya |
| **Fake** | Working simple implementation (in-memory repo) |
| **Spy** | Asli call karta hai par record bhi |

## Interview sawaal
1. **Mock kab use karoge?** External/slow/non-deterministic dependencies.
2. **`patch` kahan lagate ho?** Lookup location pe.
3. **`side_effect` vs `return_value`?** Exception/sequence/function vs fixed value.
4. **Mocks ka nuksaan?** Over-mocking → tests pass, production fail. Fakes/integration tests se balance.

## Yaad rakh
> Bahar ki duniya ko mock karo, apne ghar (logic) ko nahi.
