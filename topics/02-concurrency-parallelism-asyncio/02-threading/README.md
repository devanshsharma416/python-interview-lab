# 02. Threading

## Ek line mein
Ek process ke andar kai **threads** (halke workers) jo **same memory share** karte hain. I/O-bound kaam ke liye best.

## Basics
```python
t = threading.Thread(target=func, args=(1,))
t.start()     # chalu
t.join()      # khatam hone ka wait
```
- **Daemon thread** (`daemon=True`): main program khatam to ye bhi bina wait ke band. Background kaam (heartbeat) ke liye.
- `threading.current_thread().name`, `threading.active_count()`
- Thread se result wapas lena seedha nahi hota → shared list/Queue, ya `ThreadPoolExecutor` (future.result()).
- **Thread-local data:** `threading.local()` → har thread ka apna copy (jaise per-request DB connection).

## Threads vs processes
| Threads | Processes |
|---|---|
| Shared memory (aasaan, par race ka khatra) | Alag memory (safe, par data copy/pickle) |
| Halke, jaldi bante | Bhaari |
| GIL: CPU parallel nahi | Har process ka GIL, CPU parallel |
| I/O-bound | CPU-bound |

## Khatre
- **Race condition:** do threads ek variable ek saath badlein → `Lock` (03 folder).
- Exceptions thread ke andar chupchaap mar jaate hain (main thread ko pata nahi). Executor use karo to `future.result()` exception raise karta hai.
- Bahut saare threads (hazaaron) = memory + switching overhead → asyncio better.

## Interview sawaal
1. **Thread vs process?** Shared vs alag memory; GIL ki wajah se threads I/O ke liye, processes CPU ke liye.
2. **Daemon thread?** Background thread jiska main program wait nahi karta.
3. **Thread se return value kaise?** Queue/shared structure, ya `ThreadPoolExecutor` futures.

## Yaad rakh
> Threads = ek ghar mein kai log, ek hi fridge. Fridge pe lock lagana padta hai.
