"""Performance tips (measured): python3 example.py"""

import bisect
import heapq
import timeit
from collections import Counter, defaultdict, deque
from functools import lru_cache


def bench(label, stmt, number=200, **ns):
    t = timeit.timeit(stmt, number=number, globals=ns)
    print(f"   {label:<32} {t * 1000:8.2f} ms")
    return t

data = list(range(20_000))
data_set = set(data)
words = ["apple", "bat", "apple", "cat", "bat", "apple"] * 2_000

print("1. Membership:")
bench("x in list", "19_999 in data", data=data)
bench("x in set", "19_999 in data_set", data_set=data_set)

print("2. Queue pop from front (10k items):")
bench("list.pop(0)", "q = list(range(10_000))\nwhile q: q.pop(0)", number=5)
bench("deque.popleft()", "q = deque(range(10_000))\nwhile q: q.popleft()", number=5, deque=deque)

print("3. Counting:")
bench("manual dict", "d = {}\nfor w in words: d[w] = d.get(w, 0) + 1", number=50, words=words)
bench("Counter", "Counter(words)", number=50, Counter=Counter, words=words)

print("4. Loop vs comprehension vs built-in:")
bench("for loop + append", "r = []\nfor x in data: r.append(x * 2)", number=50, data=data)
bench("list comprehension", "[x * 2 for x in data]", number=50, data=data)
bench("manual sum loop", "t = 0\nfor x in data: t += x", number=50, data=data)
bench("sum() built-in", "sum(data)", number=50, data=data)

print("5. Top-5 from 20k:")
bench("sorted()[-5:]", "sorted(data, reverse=True)[:5]", number=50, data=data)
bench("heapq.nlargest", "heapq.nlargest(5, data)", number=50, heapq=heapq, data=data)

print("6. Sorted search:")
bench("linear index", "data.index(15_000)", number=200, data=data)
bench("bisect", "bisect.bisect_left(data, 15_000)", number=200, bisect=bisect, data=data)

print("7. Caching:")
def slow_fib(n): return n if n < 2 else slow_fib(n - 1) + slow_fib(n - 2)
@lru_cache(maxsize=None)
def fast_fib(n): return n if n < 2 else fast_fib(n - 1) + fast_fib(n - 2)
bench("fib(22) no cache", "slow_fib(22)", number=3, slow_fib=slow_fib)
bench("fib(22) lru_cache", "fast_fib.cache_clear(); fast_fib(22)", number=3, fast_fib=fast_fib)

print("8. N+1 query simulation:")
USERS = {i: f"user{i}" for i in range(100)}
query_count = 0
def get_user(uid):
    global query_count
    query_count += 1
    return USERS[uid]
def get_users(uids):
    global query_count
    query_count += 1
    return {u: USERS[u] for u in uids}

orders = [{"id": i, "user_id": i % 100} for i in range(500)]
query_count = 0
_ = [get_user(o["user_id"]) for o in orders]
n_plus_1 = query_count
query_count = 0
lookup = get_users({o["user_id"] for o in orders})
_ = [lookup[o["user_id"]] for o in orders]
print(f"   N+1: {n_plus_1} queries | batched: {query_count} query")
