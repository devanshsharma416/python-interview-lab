# 05. Runtime Validation & Pydantic

## Ek line mein
Type hints runtime pe check nahi hote, par **bahar se aane wala data** (API request, JSON, env vars, CSV) galat ho sakta hai. Use **runtime pe validate** karna padta hai.

## Rule: "Validate at the boundary"
Data system mein **ghuste waqt** ek baar validate + convert karo. Andar ka code trusted, typed objects ke saath kaam kare.
```
HTTP JSON  ──►  [Validation layer: Pydantic]  ──►  Clean typed objects  ──►  Business logic
```

## Option 1: dataclass + `__post_init__`
Chhote cases ke liye, bina library. Manual checks likhne padte hain.

## Option 2: Pydantic (industry standard, FastAPI isi pe)
```python
from pydantic import BaseModel, Field, EmailStr, field_validator

class CreateUser(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=18)
    email: str

    @field_validator("name")
    @classmethod
    def strip_name(cls, v): return v.strip().title()

user = CreateUser.model_validate({"name": " ravi ", "age": "25", "email": "r@x.com"})
user.model_dump()          # dict
user.model_dump_json()     # JSON string
```
- **Coercion:** `"25"` → `25` (strict mode mein nahi)
- **Saari errors ek saath** `ValidationError` mein
- `model_config = ConfigDict(frozen=True, extra="forbid")`
- `pydantic-settings` se env vars / `.env` load
- v2 core Rust mein: bahut tez

## Pydantic vs dataclass
| | dataclass | Pydantic |
|---|---|---|
| Validation | Manual | Automatic types + constraints |
| Coercion | Nahi | Haan |
| JSON serialize | Manual | Built-in |
| Speed | Tez (no checks) | Thoda overhead |
| Use | Internal domain objects | API boundary, config |

## Interview sawaal
1. **Pydantic kya karta hai?** Type hints se runtime validation + parsing + serialization.
2. **Validation kahan karein?** System boundary pe (API, file, env), ek baar.
3. **v1 vs v2?** v2: Rust core, `model_validate`/`model_dump`, `field_validator`.

## Yaad rakh
> Bahar ka data = ajnabi. Darwaze pe ID check (validation), andar aane ke baad bharosa.

Note: `example.py` Pydantic na ho to bhi chalega (dataclass wala part). Pydantic part ke liye: `pip install pydantic`.
