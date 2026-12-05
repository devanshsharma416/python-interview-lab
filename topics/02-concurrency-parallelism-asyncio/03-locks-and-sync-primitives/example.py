"""Lock, Semaphore, Event, Queue, deadlock: python3 example.py"""

import queue
import threading
import time


# 1. Race condition vs Lock
class Account:
    def __init__(self):
        self.balance = 0
        self.lock = threading.Lock()

    def deposit_unsafe(self):
        current = self.balance
        time.sleep(0)                     # yahan switch ho jaata hai
        self.balance = current + 1

    def deposit_safe(self):
        with self.lock:                   # read-modify-write ab atomic
            current = self.balance
            time.sleep(0)
            self.balance = current + 1


def run(fn, n_threads=4, n=500):
    ts = [threading.Thread(target=lambda: [fn() for _ in range(n)]) for _ in range(n_threads)]
    [t.start() for t in ts]
    [t.join() for t in ts]

a = Account(); run(a.deposit_unsafe)
b = Account(); run(b.deposit_safe)
print(f"Unsafe: {a.balance} | Safe: {b.balance} (2000 hona chahiye)")


# 2. Semaphore: max 2 ek saath
pool = threading.Semaphore(2)
active, max_active = 0, 0
counter_lock = threading.Lock()

def use_db():
    global active, max_active
    with pool:
        with counter_lock:
            active += 1
            max_active = max(max_active, active)
        time.sleep(0.05)
        with counter_lock:
            active -= 1

ts = [threading.Thread(target=use_db) for _ in range(6)]
[t.start() for t in ts]; [t.join() for t in ts]
print("Semaphore(2): max ek saath =", max_active)


# 3. Event: signal
ready = threading.Event()
log = []

def worker():
    ready.wait()                          # signal ka intezaar
    log.append("worker shuru")

t = threading.Thread(target=worker); t.start()
time.sleep(0.05)
log.append("config loaded")
ready.set()
t.join()
print("Event order:", log)


# 4. Queue: producer-consumer
q = queue.Queue(maxsize=3)
processed = []

def producer():
    for i in range(5):
        q.put(f"job-{i}")
    q.put(None)                           # sentinel = band karo

def consumer():
    while (job := q.get()) is not None:
        processed.append(job)
        q.task_done()

p, c = threading.Thread(target=producer), threading.Thread(target=consumer)
p.start(); c.start(); p.join(); c.join()
print("Queue se processed:", processed)


# 5. Deadlock (timeout ke saath, taaki program atke nahi)
lock_a, lock_b = threading.Lock(), threading.Lock()
outcome = []

def task1():
    with lock_a:
        time.sleep(0.05)
        outcome.append("t1 got B" if lock_b.acquire(timeout=0.2) else "t1 B ka wait karte thak gaya")

def task2():
    with lock_b:
        time.sleep(0.05)
        outcome.append("t2 got A" if lock_a.acquire(timeout=0.2) else "t2 A ka wait karte thak gaya")

t1, t2 = threading.Thread(target=task1), threading.Thread(target=task2)
t1.start(); t2.start(); t1.join(); t2.join()
print("Deadlock situation:", outcome, "-> fix: dono A phir B ke order mein lein")
