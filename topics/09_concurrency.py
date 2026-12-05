"""09: Concurrency: GIL, threading, multiprocessing, asyncio, concurrent.futures.

Chala:  python3 topics/09_concurrency.py   (~2 sec lagta hai, timings print karta hai)

DECISION TABLE (interview ka core jawab):
  I/O-bound (API calls, DB, files, network)  -> threading ya asyncio
  CPU-bound (maths, image processing)        -> multiprocessing
  Hazaaron concurrent connections            -> asyncio
  Simple parallel map                        -> concurrent.futures (Thread/ProcessPoolExecutor)

GIL: CPython mein ek waqt pe ek hi thread Python bytecode chalata hai.
     I/O wait (sleep, network) ke dauraan GIL chhoot jaata hai, isliye threads I/O mein tez.
     CPU kaam mein threads se speed nahi milti, alag processes chahiye (har process ka apna GIL).
"""

import asyncio
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed


def io_task(n):
    time.sleep(0.2)             # network call ka nakal; GIL release hota hai
    return n * 2


def cpu_task(n):
    return sum(i * i for i in range(n))


def timed(label, fn):
    start = time.perf_counter()
    result = fn()
    print(f"  {label:<38} {time.perf_counter() - start:.2f}s")
    return result


def main():
    print("I/O-bound (5 tasks x 0.2s):")
    seq = timed("sequential", lambda: [io_task(i) for i in range(5)])
    with ThreadPoolExecutor(max_workers=5) as pool:
        thr = timed("ThreadPoolExecutor", lambda: list(pool.map(io_task, range(5))))
    assert seq == thr == [0, 2, 4, 6, 8]       # map order bachata hai

    print("CPU-bound (4 tasks):")
    work = [2_000_000] * 4
    timed("sequential", lambda: [cpu_task(n) for n in work])
    with ThreadPoolExecutor(max_workers=4) as pool:
        timed("threads (GIL ki wajah se fayda kam)", lambda: list(pool.map(cpu_task, work)))
    with ProcessPoolExecutor(max_workers=4) as pool:
        timed("processes (asli parallel)", lambda: list(pool.map(cpu_task, work)))

    # as_completed: jo pehle khatam ho, wo pehle
    with ThreadPoolExecutor() as pool:
        futures = {pool.submit(io_task, i): i for i in range(3)}
        results = sorted(f.result() for f in as_completed(futures))
    assert results == [0, 2, 4]

    # -----------------------------------------------------------
    # Race condition aur Lock
    # -----------------------------------------------------------
    counter = {"value": 0}
    lock = threading.Lock()

    def safe_increment():
        for _ in range(100_000):
            with lock:                          # read-modify-write ko atomic banao
                counter["value"] += 1

    threads = [threading.Thread(target=safe_increment) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()                                # sab khatam hone ka wait
    assert counter["value"] == 400_000

    # -----------------------------------------------------------
    # asyncio: single thread, event loop, cooperative multitasking
    # -----------------------------------------------------------
    async def fetch(name, delay):
        await asyncio.sleep(delay)              # await pe control event loop ko wapas
        return f"{name} done"

    async def run_all():
        # gather: sab ek saath chalao, results input order mein
        results = await asyncio.gather(fetch("a", 0.2), fetch("b", 0.2), fetch("c", 0.2))
        # timeout
        try:
            await asyncio.wait_for(fetch("slow", 1), timeout=0.05)
        except TimeoutError:
            results.append("slow timed out")
        # blocking function ko thread mein bhejo, event loop block mat karo
        results.append(await asyncio.to_thread(io_task, 21))
        return results

    print("asyncio:")
    out = timed("3 x 0.2s gather (+ timeout, to_thread)", lambda: asyncio.run(run_all()))
    assert out == ["a done", "b done", "c done", "slow timed out", 42]

    # Async mein galti: time.sleep() poore event loop ko rok deta hai. Hamesha await asyncio.sleep().

    # Producer-consumer: thread-safe queue
    import queue
    q = queue.Queue()
    consumed = []

    def consumer():
        while (item := q.get()) is not None:
            consumed.append(item)

    worker = threading.Thread(target=consumer)
    worker.start()
    for i in range(3):
        q.put(i)
    q.put(None)                                 # band karne ka signal (sentinel)
    worker.join()
    assert consumed == [0, 1, 2]

    print("09_concurrency: all checks passed")


if __name__ == "__main__":      # multiprocessing ke liye ye guard ZAROORI hai (macOS/Windows spawn)
    main()
