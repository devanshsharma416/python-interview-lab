"""Generators: python3 example.py"""

import io
import sys


# 1. Basic generator
def countdown(n):
    print("   (shuru hua)")
    while n > 0:
        yield n
        n -= 1
    print("   (khatam)")

gen = countdown(3)
print("1. object:", type(gen).__name__)
print("  ", next(gen), next(gen), list(gen))


# 2. Memory
big_list = [i for i in range(1_000_000)]
big_gen = (i for i in range(1_000_000))
print(f"2. list {sys.getsizeof(big_list):,} bytes vs generator {sys.getsizeof(big_gen)} bytes")


# 3. Infinite generator
def id_generator(prefix):
    n = 1
    while True:
        yield f"{prefix}-{n:04d}"
        n += 1

ids = id_generator("ORD")
print("3.", [next(ids) for _ in range(3)])


# 4. Pipeline: badi log file ko lazily process karo
log_file = io.StringIO("""INFO user login
ERROR db timeout
INFO page view
ERROR payment failed
WARN slow query
""")

def read_lines(f):
    for line in f:                       # file khud lazy hai
        yield line.strip()

def only_errors(lines):
    return (l for l in lines if l.startswith("ERROR"))

def extract_message(lines):
    for l in lines:
        yield l.split(" ", 1)[1]

pipeline = extract_message(only_errors(read_lines(log_file)))
print("4. errors:", list(pipeline))


# 5. yield from: nested structure flatten
def flatten(items):
    for item in items:
        if isinstance(item, (list, tuple)):
            yield from flatten(item)
        else:
            yield item

print("5.", list(flatten([1, [2, (3, [4])], 5])))


# 6. send(): running average coroutine
def averager():
    total, count, avg = 0, 0, None
    while True:
        value = yield avg
        total += value
        count += 1
        avg = total / count

avg = averager()
next(avg)                                # prime
print("6. averages:", avg.send(10), avg.send(20), avg.send(60))


# 7. Generator ka return value
def worker():
    yield "step1"
    yield "step2"
    return "summary"

def run():
    result = yield from worker()        # yield from return value bhi pakadta hai
    yield f"got: {result}"

print("7.", list(run()))
