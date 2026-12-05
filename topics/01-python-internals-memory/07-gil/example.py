"""GIL ka asar: python3 example.py  (~2 sec)"""

import sys
import threading
import time
from concurrent.futures import ProcessPoolExecutor


def cpu_work(n=3_000_000):
    total = 0
    for i in range(n):
        total += i
    return total


def io_work():
    time.sleep(0.3)                           # I/O ka nakal: GIL release hota hai


def run_threads(target, count=4):
    threads = [threading.Thread(target=target) for _ in range(count)]
    start = time.perf_counter()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return time.perf_counter() - start


def main():
    start = time.perf_counter()
    for _ in range(4):
        cpu_work()
    print(f"CPU work, sequential      : {time.perf_counter() - start:.2f}s")
    print(f"CPU work, 4 threads       : {run_threads(cpu_work):.2f}s   <- GIL: fayda nahi")

    start = time.perf_counter()
    with ProcessPoolExecutor(4) as pool:
        list(pool.map(cpu_work, [3_000_000] * 4))
    print(f"CPU work, 4 processes     : {time.perf_counter() - start:.2f}s   <- asli parallel")

    print(f"I/O work (4 x 0.3s), threads: {run_threads(io_work):.2f}s   <- I/O mein fayda")

    gil = getattr(sys, "_is_gil_enabled", lambda: True)()
    print("\nIs Python mein GIL enabled?", gil)

    # GIL hai phir bhi race condition
    counter = 0

    def unsafe():
        nonlocal counter
        for _ in range(2_000):
            current = counter                 # read
            time.sleep(0)                     # yahan thread switch (real code mein ye kahin bhi ho sakta hai)
            counter = current + 1             # write: doosre thread ka update mit gaya

    run_threads(unsafe)
    print("Unsafe counter (8000 hona chahiye):", counter, "<- GIL ke bawajood race condition")


if __name__ == "__main__":
    main()
