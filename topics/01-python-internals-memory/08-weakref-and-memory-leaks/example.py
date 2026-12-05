"""Weakref aur leak detection: python3 example.py"""

import gc
import tracemalloc
import weakref


class User:
    def __init__(self, name):
        self.name = name
        self.blob = bytearray(100_000)       # bhaari object


# 1. Leak: global cache jo kabhi khaali nahi hota
leaky_cache = {}

def load_user_leaky(name):
    user = User(name)
    leaky_cache[name] = user                # strong reference: hamesha zinda
    return user

# 2. Fix: WeakValueDictionary
safe_cache = weakref.WeakValueDictionary()

def load_user_safe(name):
    user = User(name)
    safe_cache[name] = user
    return user


tracemalloc.start()
snap1 = tracemalloc.take_snapshot()

for i in range(50):
    load_user_leaky(f"u{i}")                # return value use nahi ki
for i in range(50):
    load_user_safe(f"s{i}")

gc.collect()
snap2 = tracemalloc.take_snapshot()
print("Leaky cache entries:", len(leaky_cache))
print("Safe cache entries :", len(safe_cache), "(objects free ho gaye)")

print("\nSabse zyada memory badhane wali lines:")
for stat in snap2.compare_to(snap1, "lineno")[:2]:
    print(" ", str(stat)[-90:])
tracemalloc.stop()

# 3. weakref.ref basics
u = User("temp")
ref = weakref.ref(u)
print("\nref() object deta hai:", ref().name)
del u
print("Object jaane ke baad ref():", ref())

# 4. Observer pattern with WeakSet
class EventBus:
    def __init__(self):
        self.listeners = weakref.WeakSet()

    def publish(self, msg):
        return [f"{l.name} ko mila: {msg}" for l in self.listeners]

bus = EventBus()
listener = User("listener1")
bus.listeners.add(listener)
print(bus.publish("hello"))
del listener
print("Listener gaya, bus ne bhi bhula diya:", bus.publish("hello"))
