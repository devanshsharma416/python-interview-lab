"""Advanced typing: python3 example.py"""

import functools
import time
from collections.abc import Callable
from enum import Enum
from typing import (Annotated, ClassVar, Final, Literal, NewType, NotRequired,
                    ParamSpec, TypedDict, TypeGuard, TypeVar, assert_never, overload)


# 1. TypedDict
class UserPayload(TypedDict):
    id: int
    name: str
    email: NotRequired[str]

def make_payload(uid: int, name: str) -> UserPayload:
    return {"id": uid, "name": name}

p = make_payload(1, "ravi")
print("1. TypedDict runtime pe dict hi hai:", p, type(p).__name__)


# 2. Literal + assert_never (exhaustive)
Status = Literal["pending", "paid", "failed"]

def status_message(s: Status) -> str:
    if s == "pending":
        return "wait karo"
    elif s == "paid":
        return "dhanyavaad"
    elif s == "failed":
        return "dobara try karo"
    else:
        assert_never(s)                   # naya status add karo to mypy yahan chillayega

print("2.", status_message("paid"))


# 3. Enum
class Role(Enum):
    ADMIN = "admin"
    VIEWER = "viewer"

print("3.", Role("admin"), Role.ADMIN.value, [r.name for r in Role])


# 4. NewType
UserId = NewType("UserId", int)
OrderId = NewType("OrderId", int)

def get_user(uid: UserId) -> str:
    return f"user#{uid}"

print("4.", get_user(UserId(7)), "| runtime type:", type(UserId(7)).__name__)
# get_user(OrderId(7))  -> mypy error: OrderId expected UserId


# 5. overload
@overload
def parse(data: str) -> list[str]: ...
@overload
def parse(data: bytes) -> list[bytes]: ...
def parse(data):
    return data.split(b"," if isinstance(data, bytes) else ",")

print("5.", parse("a,b"), parse(b"x,y"))


# 6. ParamSpec: signature bachane wala decorator
P = ParamSpec("P")
R = TypeVar("R")

def timed(func: Callable[P, R]) -> Callable[P, R]:
    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"   {func.__name__}: {(time.perf_counter() - start) * 1e6:.0f} µs")
    return wrapper

@timed
def transfer(src: str, dst: str, amount: float) -> bool:
    return amount > 0

print("6.", transfer("A", "B", amount=100))


# 7. TypeGuard
def is_str_list(values: list[object]) -> TypeGuard[list[str]]:
    return all(isinstance(v, str) for v in values)

data: list[object] = ["a", "b"]
if is_str_list(data):
    print("7.", ", ".join(data).upper())      # checker jaanta hai list[str]


# 8. Final, ClassVar, Annotated
MAX_RETRIES: Final = 3

class Config:
    instances: ClassVar[int] = 0
    port: Annotated[int, "1-65535"] = 8000

print("8.", MAX_RETRIES, Config.__annotations__)
