# 02. Fixtures & Parametrize

## Fixtures: setup/teardown reuse
Fixture = function jo test ko **ready-made cheez** deta hai (DB connection, client, sample user). Test bas parameter mein naam likhta hai, pytest khud inject karta hai (dependency injection).

```python
import pytest

@pytest.fixture
def db():
    conn = make_test_db()       # setup
    yield conn                  # test ko do
    conn.close()                # teardown (test fail ho tab bhi)

def test_insert(db):
    db.insert("x")
    assert db.count() == 1
```

### Scopes
| Scope | Kitni baar banta |
|---|---|
| `function` (default) | Har test ke liye naya |
| `class` | Har test class ke liye ek |
| `module` | Har file ke liye ek |
| `session` | Poore test run mein ek (jaise Docker DB) |

- `conftest.py`: shared fixtures, import nahi karna padta
- `autouse=True`: bina maange har test pe lagta hai
- Fixtures doosre fixtures use kar sakte hain
- Built-in: `tmp_path`, `monkeypatch`, `capsys`, `caplog`
- **Factory fixture:** fixture jo function lautaye (`make_user(name=...)`)

## Parametrize: ek test, kai inputs
```python
@pytest.mark.parametrize("price, pct, expected", [
    (100, 10, 90),
    (100, 0, 100),
    (0, 50, 0),
])
def test_discount(price, pct, expected):
    assert apply_discount(price, pct) == expected
```
Har row alag test ki tarah report hota hai. `ids=[...]` se naam do.

## Markers
`@pytest.mark.slow`, `@pytest.mark.skip(reason=...)`, `@pytest.mark.skipif(sys.platform == "win32", ...)`, `@pytest.mark.xfail`. Async tests: `pytest-asyncio` (`@pytest.mark.asyncio`).

## Interview sawaal
1. **Fixture kya hai?** Reusable setup/teardown, DI se inject.
2. **Fixture scope kab session?** Mehenga setup (DB container) jo tests ke beech share ho sake.
3. **`yield` fixture mein kyun?** Yield ke baad wala code = teardown.

## Yaad rakh
> Fixture = test ki taiyaari. Parametrize = ek recipe, kai ingredients.
