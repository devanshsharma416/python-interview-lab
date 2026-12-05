# 2. Concurrency, Parallelism & AsyncIO

| # | Concept | Ek line mein |
|---|---|---|
| 01 | [Concurrency vs Parallelism](01-concurrency-vs-parallelism/) | Kaam bari-bari (concurrent) vs sach mein ek saath (parallel) |
| 02 | [Threading](02-threading/) | Ek process, kai threads, shared memory; I/O ke liye |
| 03 | [Locks & Sync Primitives](03-locks-and-sync-primitives/) | Lock, RLock, Semaphore, Event, Queue; race & deadlock |
| 04 | [Multiprocessing](04-multiprocessing/) | Alag processes, alag GIL; CPU ke liye |
| 05 | [concurrent.futures](05-concurrent-futures/) | Thread/Process pool ka simple API |
| 06 | [AsyncIO Basics](06-asyncio-basics/) | Event loop, coroutine, await, gather |
| 07 | [AsyncIO Advanced](07-asyncio-advanced/) | Tasks, TaskGroup, timeout, Semaphore, Queue, to_thread |

## 2 minute revision
- **Concurrency** = kai kaam ek saath *handle* (switch karke). **Parallelism** = kai kaam ek saath *chal rahe* (multiple cores).
- **I/O-bound** → threading ya asyncio. **CPU-bound** → multiprocessing.
- **GIL:** threads CPU-bound mein parallel nahi; I/O pe GIL release.
- **Race condition:** shared data pe read-modify-write → `Lock`. **Deadlock:** do threads ek doosre ke lock ka wait → locks hamesha same order mein lo, timeout rakho.
- **Thread-safe communication:** `queue.Queue` (producer-consumer).
- **multiprocessing:** `if __name__ == "__main__":` guard zaroori; data pickle hoke jaata hai (overhead).
- **concurrent.futures:** `ThreadPoolExecutor` / `ProcessPoolExecutor`, `map`, `submit`, `as_completed`.
- **asyncio:** single thread, cooperative; `async def` = coroutine, `await` = "yahan ruk, doosron ko chalne do". `asyncio.run`, `gather`, `create_task`, `TaskGroup` (3.11), `wait_for`/`timeout`, `Semaphore`, `to_thread`.
- **Async mein blocking call (`time.sleep`, `requests`) = poora loop ruk jaata hai.**
