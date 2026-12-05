# 03. Mutability & Copying

## Ek line mein
**Mutable** object ko jagah pe badal sakte ho, **immutable** ko nahi (badalne ki koshish = naya object).

| Mutable | Immutable |
|---|---|
| list, dict, set, bytearray, custom objects | int, float, bool, str, tuple, frozenset, bytes, None |

## Kyun matter karta hai
1. **Hashing:** sirf immutable (hashable) cheezein dict key / set element ban sakti hain.
2. **Shared references:** do naam ek mutable object pe → ek se badla, doosre mein dikha.
3. **Function defaults:** `def f(x=[])` → list ek baar bani, sab calls share (sabse famous bug).

## Copy ke 3 level
| Tareeka | Kya hota hai |
|---|---|
| `b = a` | Koi copy nahi, same object |
| **Shallow**: `a.copy()`, `list(a)`, `a[:]`, `copy.copy(a)` | Naya bahar ka container, **andar ke objects same** |
| **Deep**: `copy.deepcopy(a)` | Sab kuch naya, nested bhi |

Nested mutable data (list of lists, dict of lists) ho to shallow copy kaafi nahi.

## Tricky cases
- `[[0]*3]*3` → teeno rows same list. Use `[[0]*3 for _ in range(3)]`.
- Tuple immutable hai par andar list ho to list badal sakti hai; aisa tuple hashable nahi.
- `t[1] += [5]` (t tuple, t[1] list) → list badal jaati hai **aur** TypeError bhi aata hai.
- `+=` list pe in-place (`extend`), tuple/str pe naya object.

## Interview sawaal
1. **Shallow vs deep copy?** Shallow: andar ke references share. Deep: recursively naya.
2. **String immutable kyun?** Hashable (dict keys), thread-safe, interning possible.
3. **Mutable default argument bug ka fix?** `None` default, andar `if x is None: x = []`.

## Yaad rakh
> Shallow copy = naya file folder, andar wahi papers. Deep copy = papers ki bhi photocopy.
