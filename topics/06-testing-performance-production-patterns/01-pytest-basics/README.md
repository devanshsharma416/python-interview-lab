# 01. Testing Basics & pytest

## Test kyun?
- Refactor karte waqt **confidence** ki kuch toota nahi
- Bugs production se pehle pakde jaate hain
- Tests = code ka **live documentation**

## Test pyramid
```
        /\        E2E (thode, slow, poora system)
       /  \
      /----\      Integration (DB, API ke saath)
     /      \
    /--------\    Unit (bahut saare, fast, ek function/class)
```

## Test types
| Type | Kya test | Speed |
|---|---|---|
| Unit | Ek function/class, dependencies fake | ms |
| Integration | Real DB/cache/queue ke saath | seconds |
| E2E / functional | HTTP request se response tak | slow |
| Contract | Service A aur B ka API agreement | |
| Regression | Purana bug wapas na aaye | |

## Achhe test ki pehchaan: AAA + FIRST
- **Arrange** (data tayyar) → **Act** (function chalao) → **Assert** (result check)
- **F**ast, **I**ndependent (order pe depend nahi), **R**epeatable, **S**elf-validating, **T**imely

## pytest kaise kaam karta hai
- Files: `test_*.py` ya `*_test.py`; functions: `test_*`; classes: `Test*` (bina `__init__`)
- Plain `assert` likho; pytest fail hone pe dono side ki values dikhata hai (assert rewriting)
- Exception check: `with pytest.raises(ValueError, match="negative"):`
- Float: `assert x == pytest.approx(0.3)`
- Commands: `pytest -v`, `pytest -k "login"`, `pytest -x` (pehle fail pe ruko), `pytest --lf` (last failed), `pytest -m slow`, `pytest --cov=app`

```python
# test_pricing.py  (sirf samajhne ke liye snippet)
from pricing import apply_discount
import pytest

def test_discount_applied():
    assert apply_discount(100, 10) == 90

def test_negative_price_rejected():
    with pytest.raises(ValueError, match="negative"):
        apply_discount(-1, 10)
```

## unittest vs pytest
| unittest | pytest |
|---|---|
| Built-in, class-based, `self.assertEqual` | Plain functions, `assert`, fixtures, plugins |
| `setUp/tearDown` | Fixtures (`yield`) |
pytest unittest wale tests bhi chala leta hai.

## TDD (Test Driven Development)
Red (failing test) → Green (minimum code) → Refactor.

## Coverage
`pytest --cov` batata hai kaunsi lines chali. 100% coverage ≠ bug-free; important paths (edge cases, errors) cover karo.

## Interview sawaal
1. **Unit vs integration test?** Isolated function vs real components ke saath.
2. **pytest unittest se better kyun?** Kam boilerplate, fixtures, parametrize, plugins, better failure output.
3. **Kya test karoge?** Happy path, edge cases (empty, zero, boundary), error paths.

## Yaad rakh
> Test = future wale tum ke liye safety net.
