"""Runtime validation: python3 example.py  (Pydantic part ke liye: pip install pydantic)"""

import re
from dataclasses import dataclass

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", re.I)


# 1. dataclass + __post_init__ (no library)
@dataclass(frozen=True)
class CreateUser:
    name: str
    age: int
    email: str

    def __post_init__(self):
        errors = []
        if len(self.name.strip()) < 2:
            errors.append("name: kam se kam 2 characters")
        if not isinstance(self.age, int) or self.age < 18:
            errors.append("age: 18+ integer")
        if not EMAIL_RE.match(self.email):
            errors.append("email: invalid")
        if errors:
            raise ValueError("; ".join(errors))

print("1.", CreateUser("Ravi", 25, "ravi@x.com"))
try:
    CreateUser("R", 15, "bad-email")
except ValueError as e:
    print("   errors:", e)


# 2. Boundary pe parse function (raw dict -> typed object)
def parse_user(raw: dict) -> CreateUser:
    try:
        return CreateUser(
            name=str(raw["name"]).strip().title(),
            age=int(raw["age"]),                 # coercion "25" -> 25
            email=str(raw["email"]).lower(),
        )
    except KeyError as e:
        raise ValueError(f"missing field: {e.args[0]}") from None

print("2.", parse_user({"name": " neha ", "age": "30", "email": "NEHA@X.COM"}))
try:
    parse_user({"name": "x"})
except ValueError as e:
    print("   ", e)


# 3. Pydantic (agar installed ho)
try:
    from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator
except ImportError:
    print("3. pydantic installed nahi hai -> `pip install pydantic` karke dobara chalao")
else:
    class Address(BaseModel):
        city: str
        pincode: str = Field(pattern=r"^\d{6}$")

    class UserIn(BaseModel):
        model_config = ConfigDict(extra="forbid")
        name: str = Field(min_length=2)
        age: int = Field(ge=18)
        email: str
        tags: list[str] = []
        address: Address

        @field_validator("name")
        @classmethod
        def clean_name(cls, v: str) -> str:
            return v.strip().title()

    u = UserIn.model_validate({
        "name": " ravi ", "age": "25", "email": "r@x.com",
        "address": {"city": "Jaipur", "pincode": "302001"},
    })
    print("3. pydantic:", u.model_dump())
    print("   json:", u.model_dump_json())
    try:
        UserIn.model_validate({"name": "r", "age": 10, "email": "x", "address": {"city": "A", "pincode": "12"}, "extra": 1})
    except ValidationError as e:
        print(f"   {e.error_count()} errors:", [".".join(map(str, err["loc"])) for err in e.errors()])
