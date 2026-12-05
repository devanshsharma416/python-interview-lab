# 08. Weakref & Memory Leaks

## Ek line mein
Python mein bhi memory leak hota hai jab **koi bhoola hua reference** object ko zinda rakhe. `weakref` aisa reference deta hai jo object ko zinda **nahi** rakhta.

## Python mein leaks ke common reasons
1. **Global list/dict jo badhti rahe** (cache bina limit ke)
2. **`@lru_cache(maxsize=None)`** methods pe → `self` bhi cache mein, objects kabhi free nahi
3. **Callbacks/listeners** register kiye par hataye nahi
4. **Closures** jo badi cheez pakde rahein
5. **Reference cycles** with `__del__` (purane versions) ya C extensions
6. Exception traceback rakh liya (andar saare local variables pakde hote hain)

## weakref
- `weakref.ref(obj)` → `ref()` se object milta hai, object chala gaya to `None`.
- `WeakValueDictionary` / `WeakKeyDictionary` → entries apne aap hat jaati hain jab object free ho.
- `WeakSet` → observers/listeners ke liye.
- `weakref.finalize(obj, callback)` → object jaane pe cleanup.
- Har object weakref support nahi karta (int, list, tuple jaise built-ins nahi; apni classes haan).

## Leak kaise pakdein
- **`tracemalloc`** (built-in): snapshots lo, compare karo, kaunsi line memory kha rahi hai
- `gc.get_objects()`, `objgraph`, `pympler`, `memray` (third-party)
- Production mein: process memory graph lagataar upar jaaye = leak

## Interview sawaal
1. **Python mein memory leak ho sakta hai?** Haan: unbounded caches, globals, callbacks, cycles in C extensions.
2. **weakref kab use karein?** Caches, observer pattern, parent-child back-references (child → parent weak).
3. **Leak kaise dhundhoge?** `tracemalloc` snapshot compare, memory profiling tools.

## Yaad rakh
> Weakref = "main dekh raha hoon, par pakad ke nahi rakha".
