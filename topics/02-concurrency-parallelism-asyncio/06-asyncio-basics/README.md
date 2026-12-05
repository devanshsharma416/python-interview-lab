# 06. AsyncIO Basics

## Ek line mein
**Ek hi thread** mein hazaaron I/O tasks ko chalane ka tareeka: jab ek task wait kar raha ho, **event loop** doosre ko chala deta hai.

## Simple explanation
Restaurant mein ek waiter (event loop). Table 1 ka order kitchen mein diya (I/O start), wahan khada nahi rehta, table 2 pe chala jaata hai. Kitchen ready → table 1 pe wapas.
Threads = har table ka alag waiter (mehenga). Async = ek smart waiter.

## Key terms
| Term | Matlab |
|---|---|
| **Coroutine** | `async def` function. Call karne se chalta nahi, coroutine object milta hai |
| **`await`** | "Yahan result ka wait karo, tab tak loop doosre kaam kare" |
| **Event loop** | Scheduler jo tasks chalata/switch karta hai |
| **Task** | Loop pe schedule kiya hua coroutine (background mein chal raha) |
| **`asyncio.run(main())`** | Loop banao, main chalao, band karo (program ka entry point) |
| **`asyncio.gather(a, b, c)`** | Sab ek saath, results input order mein |

## Golden rules
1. `await` sirf `async def` ke andar.
2. Coroutine ko `await` karna bhoole to wo **chalega hi nahi** (warning: "coroutine was never awaited").
3. **Blocking code mat likho:** `time.sleep`, `requests.get`, heavy CPU loop → poora loop ruk jaata hai. Use `await asyncio.sleep`, async libraries (httpx, aiohttp, asyncpg), ya `asyncio.to_thread`.
4. Async **cooperative** hai: task khud `await` pe control chhodta hai; threads mein OS zabardasti switch karta hai.

## Async vs threads
| asyncio | threading |
|---|---|
| Ek thread, hazaaron tasks | Har task ek thread |
| Switch sirf `await` pe (predictable, race kam) | Kahin bhi switch |
| Libraries async honi chahiye | Koi bhi library |
| Web servers (FastAPI), scrapers, chat | Purane sync code ko concurrent banana |

## Interview sawaal
1. **Coroutine kya hai?** `async def` function jo pause/resume ho sake.
2. **asyncio multithreaded hai?** Nahi, single thread + event loop.
3. **Async function mein `time.sleep(1)` likha to?** Poora event loop 1 sec ruk gaya; baaki tasks bhi.

## Yaad rakh
> async = ek smart waiter. `await` = "main abhi aata hoon, tab tak doosri table dekh leta hoon".
