# 07. AsyncIO Advanced (Production patterns)

## 1. Tasks aur TaskGroup (3.11+)
- `asyncio.create_task(coro)` → background mein chalu. **Reference rakho**, warna GC task ko gayab kar sakta hai.
- **`async with asyncio.TaskGroup() as tg:`** → structured concurrency: ek task fail hua to baaki cancel, aur saari errors `ExceptionGroup` mein. `gather` se zyada safe.
- `gather(..., return_exceptions=True)` → exceptions ko result ki tarah lautao, sab tasks chalte rahein.

## 2. Timeouts
- `await asyncio.wait_for(coro, timeout=2)`
- `async with asyncio.timeout(2):` (3.11+), block-level timeout
- Timeout pe `TimeoutError` aata hai aur andar ka task **cancel** hota hai.

## 3. Cancellation
- `task.cancel()` → task ke andar `await` point pe `CancelledError` aata hai.
- Cleanup ke liye `try/finally`. `CancelledError` ko **dabao mat** (re-raise karo).

## 4. Concurrency limit: Semaphore
1000 URLs ek saath maare to server ban kar dega. `asyncio.Semaphore(10)` → max 10 ek saath.

## 5. asyncio.Queue: producer-consumer
Kuch workers, ek queue. `await q.put()`, `await q.get()`, `q.task_done()`, `await q.join()`.

## 6. Blocking/CPU code async app mein
- `await asyncio.to_thread(blocking_fn, args)` → thread pool mein chalao
- CPU-heavy: `loop.run_in_executor(ProcessPoolExecutor(), fn)`

## 7. Async iterators & context managers
- `async for item in stream:` (`__aiter__`/`__anext__`, ya async generator `async def ... yield`)
- `async with session:` (`__aenter__`/`__aexit__`), jaise DB connections

## Interview sawaal
1. **gather vs TaskGroup?** TaskGroup: ek fail → baaki cancel, structured; gather default mein baaki chalte rehte hain.
2. **1000 requests bhejni hain, server limit 20. Kaise?** `Semaphore(20)` ya 20 workers + Queue.
3. **Async app mein CPU-heavy function?** `run_in_executor` with ProcessPool, ya alag worker service.

## Yaad rakh
> Production async = TaskGroup + timeout + Semaphore + to_thread. Bina limit aur timeout ke async = khatra.
