# 06. Descriptors

## Ek line mein
Descriptor ek object hai jo **class attribute** ki tarah rakha jaata hai aur `__get__` / `__set__` / `__delete__` define karta hai. Isse **attribute access ka logic reusable** ban jaata hai.

## Simple explanation
`@property` ek attribute ke liye validation deta hai. Par agar 10 classes mein 30 fields ko "positive number" check chahiye? Har jagah property likhna boring.
Descriptor = **ek baar likho, kahin bhi lagao**:
```python
class Product:
    price = Positive()
    qty = Positive()
```

## Protocol
| Method | Kab |
|---|---|
| `__get__(self, obj, objtype)` | `instance.attr` padha |
| `__set__(self, obj, value)` | `instance.attr = v` |
| `__delete__(self, obj)` | `del instance.attr` |
| `__set_name__(self, owner, name)` | Class bante waqt, descriptor ko apna attribute naam batata hai (3.6+) |

## Data vs non-data descriptor
- **Data descriptor:** `__set__` ya `__delete__` hai → instance `__dict__` se **pehle** jeetega (jaise `property`)
- **Non-data descriptor:** sirf `__get__` → instance `__dict__` mein same naam ho to wo jeetega (jaise functions/methods, `cached_property` isi trick se cache karta hai)

## Python mein descriptors har jagah
- `property` → data descriptor
- **Functions** → non-data descriptor; isi se `obj.method` ek **bound method** banta hai (self auto-pass)
- `classmethod`, `staticmethod`, `functools.cached_property`
- ORMs (Django/SQLAlchemy fields) aur Pydantic jaisi libraries

## Value kahan store karein
Descriptor class-level hai (sab instances ka ek). Isliye value **instance ke `__dict__`** mein rakho (`obj.__dict__[name]`), descriptor ke andar nahi, warna sab objects share karenge.

## Interview sawaal
1. **Descriptor kya hai?** `__get__`/`__set__` wala class attribute jo attribute access customize kare.
2. **property andar se kya hai?** Data descriptor.
3. **Methods ko `self` kaise milta hai?** Functions descriptors hain; `__get__` bound method lautata hai.
4. **Data vs non-data?** `__set__` hai ya nahi; lookup priority alag.

## Yaad rakh
> Descriptor = reusable property. Ek baar likho, har field pe lagao.
