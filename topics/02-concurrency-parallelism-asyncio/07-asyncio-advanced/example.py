"""AsyncIO advanced patterns: python3 example.py"""

import asyncio
import random
import time


async def fetch(url, fail=False):
    await asyncio.sleep(random.uniform(0.05, 0.15))
    if fail:
        raise ConnectionError(f"{url} down")
    return f"<{url}>"


async def demo_taskgroup():
    print("1. TaskGroup (ek fail -> baaki cancel):")
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(fetch("a.com"))
            tg.create_task(fetch("b.com", fail=True))
            tg.create_task(asyncio.sleep(5))           # ye cancel ho jaayega
    except* ConnectionError as eg:
        print("   pakda:", [str(e) for e in eg.exceptions])

    print("2. gather(return_exceptions=True):")
    results = await asyncio.gather(fetch("x.com"), fetch("y.com", fail=True), return_exceptions=True)
    print("  ", results)


async def demo_timeout_cancel():
    print("3. Timeout:")
    try:
        async with asyncio.timeout(0.1):
            await asyncio.sleep(1)
    except TimeoutError:
        print("   0.1s mein nahi hua -> TimeoutError")

    print("4. Cancellation + cleanup:")
    async def long_job():
        try:
            await asyncio.sleep(10)
        finally:
            print("   cleanup chala (connection band)")

    task = asyncio.create_task(long_job())
    await asyncio.sleep(0.05)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("   task cancelled")


async def demo_semaphore():
    print("5. Semaphore(3): 10 requests, max 3 ek saath")
    sem = asyncio.Semaphore(3)
    running = 0
    peak = 0

    async def limited(i):
        nonlocal running, peak
        async with sem:
            running += 1
            peak = max(peak, running)
            await asyncio.sleep(0.05)
            running -= 1

    await asyncio.gather(*(limited(i) for i in range(10)))
    print("   peak concurrency:", peak)


async def demo_queue():
    print("6. asyncio.Queue with 2 workers:")
    q = asyncio.Queue()
    done = []

    async def worker(name):
        while True:
            job = await q.get()
            await asyncio.sleep(0.02)
            done.append(f"{name}:{job}")
            q.task_done()

    workers = [asyncio.create_task(worker(f"w{i}")) for i in range(2)]
    for j in range(5):
        await q.put(j)
    await q.join()                    # sab jobs khatam
    for w in workers:
        w.cancel()
    print("  ", done)


async def demo_to_thread_and_async_gen():
    print("7. Blocking function ko to_thread mein:")
    start = time.perf_counter()
    await asyncio.gather(asyncio.to_thread(time.sleep, 0.2), asyncio.to_thread(time.sleep, 0.2))
    print(f"   2 x time.sleep(0.2) = {time.perf_counter() - start:.2f}s (loop block nahi hua)")

    print("8. Async generator + async for:")
    async def ticker(n):
        for i in range(n):
            await asyncio.sleep(0.01)
            yield i

    print("  ", [i async for i in ticker(4)])


async def main():
    await demo_taskgroup()
    await demo_timeout_cancel()
    await demo_semaphore()
    await demo_queue()
    await demo_to_thread_and_async_gen()


asyncio.run(main())
