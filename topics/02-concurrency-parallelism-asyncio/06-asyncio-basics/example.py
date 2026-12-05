"""AsyncIO basics: python3 example.py"""

import asyncio
import time


async def fetch(name, delay):
    print(f"  {name}: shuru")
    await asyncio.sleep(delay)                # wait ke dauraan loop doosre tasks chalata hai
    print(f"  {name}: khatam ({delay}s)")
    return f"{name}-data"


async def blocking_bad(name):
    time.sleep(0.3)                            # GALAT: poora loop ruk jaata hai
    return name


async def main():
    coro = fetch("x", 0)
    print("Coroutine call karne se chala nahi, object mila:", type(coro).__name__)
    await coro

    print("\n1. Ek ke baad ek (await, await):")
    start = time.perf_counter()
    await fetch("A", 0.3)
    await fetch("B", 0.3)
    print(f"  total {time.perf_counter() - start:.2f}s")

    print("\n2. gather se ek saath:")
    start = time.perf_counter()
    results = await asyncio.gather(fetch("A", 0.3), fetch("B", 0.2), fetch("C", 0.1))
    print(f"  results (input order): {results} | total {time.perf_counter() - start:.2f}s")

    print("\n3. Blocking call ka nuksaan:")
    start = time.perf_counter()
    await asyncio.gather(blocking_bad("p"), blocking_bad("q"), blocking_bad("r"))
    print(f"  time.sleep wale 3 tasks: {time.perf_counter() - start:.2f}s (ek saath nahi chale)")

    print("\n4. create_task: background mein shuru, baad mein await")
    task = asyncio.create_task(fetch("background", 0.2))
    print("  task bana diya, main kuch aur kar raha hoon...")
    await asyncio.sleep(0.05)
    print("  result:", await task)


asyncio.run(main())
