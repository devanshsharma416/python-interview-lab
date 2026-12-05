# 05. concurrent.futures

## Ek line mein
Threads aur processes dono ke liye **ek hi simple API**: pool banao, kaam submit karo, result lo.

## Do executors
- `ThreadPoolExecutor(max_workers=n)` → I/O-bound
- `ProcessPoolExecutor(max_workers=n)` → CPU-bound
API same hai, sirf class badlo.

## Main methods
| Method | Kya karta hai |
|---|---|
| `ex.map(fn, items)` | Sab pe fn, results **input order** mein |
| `ex.submit(fn, *args)` | Ek task, **Future** lautata hai |
| `future.result(timeout=)` | Result ka wait; exception tha to yahan raise |
| `as_completed(futures)` | Jo pehle khatam, wo pehle |
| `wait(futures, return_when=FIRST_COMPLETED)` | Control ke saath wait |
| `future.cancel()`, `.done()`, `.exception()` | Status |

## Future kya hai
Ek "parchi": "result baad mein milega". `result()` tab tak rukta hai jab tak kaam khatam na ho.

## Best practices
- `with` block use karo: end pe saare tasks ka wait + shutdown.
- Exceptions chhupte nahi: `result()` pe aa jaate hain, handle karo.
- I/O ke liye workers zyada rakh sakte ho (20-50), CPU ke liye ≈ cores.

## Interview sawaal
1. **map vs submit?** map simple aur ordered; submit per-task control (as_completed, alag args).
2. **Worker thread mein exception ka kya hota hai?** Future mein store; `result()` pe raise.
3. **ThreadPool vs ProcessPool kab?** I/O vs CPU.

## Yaad rakh
> Executor = manager. Kaam do (submit), parchi lo (future), baad mein result maango.
