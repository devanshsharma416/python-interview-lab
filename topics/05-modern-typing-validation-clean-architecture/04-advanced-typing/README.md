# 04. Advanced Typing

| Tool | Kab use | Example |
|---|---|---|
| `TypedDict` | Dict ka fixed shape (JSON payloads) | `class UserDict(TypedDict): id: int; name: str` |
| `NotRequired` / `Required` | TypedDict mein optional keys | `email: NotRequired[str]` |
| `Literal` | Sirf kuch fixed values | `status: Literal["open", "closed"]` |
| `Enum` | Literal ka runtime wala bhai | `class Status(Enum)` |
| `Callable[[A, B], R]` | Function type | `handler: Callable[[str], None]` |
| `@overload` | Input type ke hisaab se alag return type | `parse(str) -> dict`, `parse(bytes) -> dict` |
| `NewType` | Same runtime type, alag naam (UserId vs OrderId mix na ho) | `UserId = NewType("UserId", int)` |
| `Final` | Constant, reassign na ho | `MAX: Final = 10` |
| `@final` | Class/method override na ho | |
| `ClassVar` | Class attribute (dataclass field nahi) | |
| `ParamSpec` | Decorator jo signature bachaye | `def deco(f: Callable[P, R]) -> Callable[P, R]` |
| `TypeGuard` / `TypeIs` (3.13) | Custom narrowing function | `def is_str_list(x) -> TypeGuard[list[str]]` |
| `Annotated` | Type + extra metadata (Pydantic/FastAPI use karte hain) | `Annotated[int, Field(gt=0)]` |
| `Never` / `NoReturn` | Function kabhi return nahi karta / exhaustive check | `assert_never(x)` |

## Exhaustiveness check
`match` / if-elif mein saare `Literal`/Enum cases handle kiye? Last mein `assert_never(x)` → naya case add hua aur handle nahi kiya to mypy error deta hai.

## Interview sawaal
1. **TypedDict vs dataclass?** TypedDict = runtime pe normal dict (JSON ke liye); dataclass = asli class object.
2. **NewType ka fayda?** `get_order(user_id)` jaise mix-ups pakadna, bina runtime cost.
3. **ParamSpec kyun?** Decorator lagane ke baad bhi function ke parameters ke types bache rahein.

## Yaad rakh
> Jitna precise type, utni jaldi bug pakda jaata hai.
