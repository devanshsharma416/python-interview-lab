# 1. Python Internals & Memory Management

| # | Concept | Ek line mein |
|---|---|---|
| 01 | [How Python Runs](01-how-python-runs/) | `.py` → bytecode → PVM |
| 02 | [Everything is an Object](02-everything-is-an-object/) | Variable = naam, object = asli cheez |
| 03 | [Mutability & Copying](03-mutability-and-copying/) | Mutable vs immutable, shallow vs deep copy |
| 04 | [Reference Counting](04-reference-counting/) | Kitne naam point kar rahe, 0 hua to free |
| 05 | [Garbage Collector](05-garbage-collector/) | Reference cycles saaf karne wala, 3 generations |
| 06 | [Memory Allocation & Interning](06-memory-allocation-interning/) | pymalloc, small int cache, string interning, over-allocation |
| 07 | [GIL](07-gil/) | Ek waqt ek thread bytecode chalata hai |
| 08 | [Weakref & Memory Leaks](08-weakref-and-memory-leaks/) | Leaks kaise hote hain, kaise pakdein |

## 2 minute revision
- **CPython** = default Python (C mein likha). Source → **bytecode** (`.pyc` in `__pycache__`) → **PVM** (stack-based interpreter loop).
- Har object ke paas: **identity** (`id`), **type**, **value**, aur **reference count**.
- Variable koi box nahi, **label** hai. `b = a` copy nahi, doosra label.
- **Memory free kaise:** reference count 0 → turant free. Cycles ke liye **generational GC** (gen 0, 1, 2).
- **pymalloc:** 512 bytes tak ke objects ke liye fast allocator (arenas → pools → blocks).
- **Caching:** ints -5 se 256, kuch strings interned. `is` pe bharosa mat karo, `==` use karo.
- **list over-allocation:** append amortized O(1).
- **GIL:** reference counting ko thread-safe rakhta hai; CPU-bound threads parallel nahi chalte. 3.13+ mein optional free-threaded build.
- **Leaks:** global caches, unbounded `lru_cache`, closures/callbacks; dhundhne ke liye `tracemalloc`, fix ke liye `weakref`.
