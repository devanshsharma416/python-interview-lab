"""Multiprocessing: python3 example.py"""

import os
import time
from multiprocessing import Pool, Process, Queue, cpu_count


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def count_primes(rng):
    start, end = rng
    return sum(is_prime(n) for n in range(start, end))


def worker(q, name):
    q.put(f"{name} ran in process {os.getpid()}")


def main():
    print("CPU cores:", cpu_count(), "| main process id:", os.getpid())

    # 1. Process + Queue
    q = Queue()
    ps = [Process(target=worker, args=(q, f"P{i}")) for i in range(3)]
    [p.start() for p in ps]
    [p.join() for p in ps]
    while not q.empty():
        print(" ", q.get())

    # 2. Pool.map: kaam ko tukdon mein baanto
    chunks = [(i, i + 250_000) for i in range(0, 1_000_000, 250_000)]

    start = time.perf_counter()
    total = sum(count_primes(c) for c in chunks)
    print(f"Sequential: {total} primes, {time.perf_counter() - start:.2f}s")

    start = time.perf_counter()
    with Pool(4) as pool:
        total = sum(pool.map(count_primes, chunks))
    print(f"Pool(4)   : {total} primes, {time.perf_counter() - start:.2f}s")

    # 3. Lambda pickle nahi hota (spawn mein)
    try:
        with Pool(2) as pool:
            pool.map(lambda x: x * 2, [1, 2])
    except Exception as e:
        print("Lambda fail:", type(e).__name__)


if __name__ == "__main__":       # is guard ke bina macOS pe infinite spawn
    main()
