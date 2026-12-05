# 05. Performance Tips

## Priority order (sabse bada fayda pehle)
1. **Sahi algorithm / data structure** (O(n²) → O(n)): sabse bada jeet
2. **Kam kaam karo:** caching, early exit, lazy (generators), batching
3. **I/O optimize:** DB queries kam (N+1 fix), bulk insert, connection pooling, async/threads
4. **Built-ins aur C-backed libraries** (sum, sorted, `collections`, NumPy)
5. **Parallelism:** CPU-bound → multiprocessing; I/O-bound → asyncio/threads
6. Micro-optimizations (local variables, etc.) sabse last

## Data structure cheat sheet
| Kaam | Slow | Fast |
|---|---|---|
| Membership check | `x in list` O(n) | `x in set/dict` O(1) |
| Queue (dono side) | `list.pop(0)` O(n) | `collections.deque.popleft()` O(1) |
| Counting | manual dict | `Counter` |
| Group | if key not in d | `defaultdict(list)` |
| Top-k | sort poora | `heapq.nlargest(k, ...)` |
| Sorted insert/search | linear | `bisect` |
| String build | `s += x` loop | `"".join(parts)` |

## Python-specific tips
- **Comprehensions** loops se thode tez
- **Built-in functions** (`sum`, `max`, `any`, `map` with built-in) C mein chalte hain
- **Generators** memory bachate hain
- `__slots__` lakhs objects ke liye memory bachata hai
- `functools.lru_cache` repeated pure calls ke liye
- Attribute lookups hot loop mein local variable mein rakho (micro)
- String formatting: f-strings sabse tez
- Exceptions control flow ke liye mehenge nahi (EAFP ok), par hot loop mein bahut zyada exceptions avoid

## Backend specific
- **N+1 query problem:** 100 orders ke liye 100 alag user queries → `select_related`/`prefetch_related` (Django), `joinedload`/`selectinload` (SQLAlchemy)
- DB **indexes** on filter/join columns
- **Pagination** (sab rows ek saath mat lao)
- **Cache** hot reads (Redis)
- Heavy kaam **background jobs** (Celery/RQ/arq) mein
- Response **compression**, JSON library (`orjson`) tez

## Interview sawaal
1. **Python code slow hai, kya karoge?** Profile → algorithm/data structure → I/O → caching → parallelism.
2. **N+1 problem kya hai?** Loop mein har item ke liye alag query; eager loading se fix.
3. **list vs set membership?** O(n) vs O(1) average (hashing).

## Yaad rakh
> Sabse tez code = jo chalna hi nahi pada (cache/skip). Phir sahi data structure.
