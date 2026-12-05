"""Threading basics: python3 example.py"""

import threading
import time

results = {}


def fetch(url, delay):
    name = threading.current_thread().name
    time.sleep(delay)                                  # network wait
    results[url] = f"{name} ne {delay}s mein laaya"


urls = {"google": 0.3, "github": 0.2, "python": 0.1}
threads = [threading.Thread(target=fetch, args=(u, d), name=f"T-{u}") for u, d in urls.items()]

start = time.perf_counter()
for t in threads:
    t.start()
print("Active threads:", threading.active_count())
for t in threads:
    t.join()
print(f"Teeno {time.perf_counter() - start:.2f}s mein (sequential mein 0.6s lagta)")
for url, msg in results.items():
    print(" ", url, "->", msg)


# Daemon thread: background heartbeat
def heartbeat():
    while True:
        time.sleep(0.1)

threading.Thread(target=heartbeat, daemon=True).start()
print("Daemon chalu hai; program iska wait nahi karega")


# Thread-local storage: har thread ka apna data
local = threading.local()

def handle_request(user):
    local.user = user                                  # sirf is thread ka
    time.sleep(0.05)
    print(f"  {threading.current_thread().name}: local.user = {local.user}")

ts = [threading.Thread(target=handle_request, args=(u,)) for u in ("ravi", "neha")]
[t.start() for t in ts]
[t.join() for t in ts]


# Thread ke andar exception main ko pata nahi chalta
def crashes():
    raise ValueError("thread ke andar error")

threading.excepthook = lambda args: print("  excepthook ne pakda:", args.exc_value)
t = threading.Thread(target=crashes)
t.start()
t.join()
print("Main program chalta raha")
