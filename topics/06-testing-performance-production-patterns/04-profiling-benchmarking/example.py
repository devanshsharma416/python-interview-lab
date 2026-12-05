"""Profiling & benchmarking: python3 example.py"""

import cProfile
import io
import pstats
import time
import timeit
import tracemalloc


# 1. perf_counter: simple timing
start = time.perf_counter()
sum(i * i for i in range(500_000))
print(f"1. perf_counter: {(time.perf_counter() - start) * 1000:.1f} ms")


# 2. timeit: A vs B
setup = "data = list(range(10_000)); s = set(data)"
t_list = min(timeit.repeat("9_999 in data", setup=setup, number=2_000, repeat=3))
t_set = min(timeit.repeat("9_999 in s", setup=setup, number=2_000, repeat=3))
print(f"2. 'in' list: {t_list * 1000:.2f} ms | set: {t_set * 1000:.3f} ms -> set ~{t_list / t_set:.0f}x tez")

concat = timeit.timeit("s = ''\nfor i in range(1000): s += str(i)", number=500)
join = timeit.timeit("''.join(str(i) for i in range(1000))", number=500)
print(f"   += concat: {concat * 1000:.1f} ms | join: {join * 1000:.1f} ms")


# 3. cProfile: bottleneck dhundho
def load_users():
    return [{"id": i, "tags": [f"t{j}" for j in range(5)]} for i in range(3_000)]

def find_duplicates_slow(users):
    ids = [u["id"] for u in users]
    return [i for i in ids if ids.count(i) > 1]           # O(n^2) chhupa hua

def build_report():
    users = load_users()
    dups = find_duplicates_slow(users)
    return len(users), len(dups)

profiler = cProfile.Profile()
profiler.enable()
build_report()
profiler.disable()
out = io.StringIO()
pstats.Stats(profiler, stream=out).sort_stats("cumulative").print_stats(6)
print("3. cProfile (top by cumulative):")
for line in out.getvalue().splitlines():
    if "ncalls" in line or "example.py" in line or "count" in line:
        print("  ", line.strip()[:110])


# 4. Fix + measure again
def find_duplicates_fast(users):
    seen, dups = set(), set()
    for u in users:
        (dups if u["id"] in seen else seen).add(u["id"])
    return list(dups)

users = load_users()
slow = timeit.timeit(lambda: find_duplicates_slow(users), number=1)
fast = timeit.timeit(lambda: find_duplicates_fast(users), number=1)
print(f"4. slow {slow * 1000:.1f} ms -> fast {fast * 1000:.2f} ms")


# 5. tracemalloc: memory
tracemalloc.start()
big = [str(i) * 10 for i in range(100_000)]
current, peak = tracemalloc.get_traced_memory()
top = tracemalloc.take_snapshot().statistics("lineno")[0]
tracemalloc.stop()
print(f"5. memory current {current / 1e6:.1f} MB, peak {peak / 1e6:.1f} MB")
print("   sabse zyada allocation:", str(top).split("/")[-1])
