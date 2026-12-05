"""I/O-bound vs CPU-bound, teeno tareeke compare: python3 example.py"""

import asyncio
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


def fake_download(i):                    # I/O-bound
    time.sleep(0.2)
    return i


async def fake_download_async(i):
    await asyncio.sleep(0.2)
    return i


def crunch(n):                            # CPU-bound
    return sum(i * i for i in range(n))


def timed(label, fn):
    start = time.perf_counter()
    fn()
    print(f"  {label:<28} {time.perf_counter() - start:.2f}s")


async def all_async():
    await asyncio.gather(*(fake_download_async(i) for i in range(10)))


def main():
    print("I/O-bound: 10 downloads x 0.2s")
    timed("sequential", lambda: [fake_download(i) for i in range(10)])
    with ThreadPoolExecutor(10) as ex:
        timed("threads", lambda: list(ex.map(fake_download, range(10))))
    timed("asyncio", lambda: asyncio.run(all_async()))

    print("CPU-bound: 4 x heavy calculation")
    work = [3_000_000] * 4
    timed("sequential", lambda: [crunch(n) for n in work])
    with ThreadPoolExecutor(4) as ex:
        timed("threads (GIL)", lambda: list(ex.map(crunch, work)))
    with ProcessPoolExecutor(4) as ex:
        timed("processes", lambda: list(ex.map(crunch, work)))


if __name__ == "__main__":
    main()
