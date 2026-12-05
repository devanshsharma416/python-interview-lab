"""Reference counting: python3 example.py"""

import sys
import weakref


class Resource:
    def __init__(self, name):
        self.name = name

    def __del__(self):                       # object free hone pe chalta hai
        print(f"  [{self.name}] memory se gaya")


r = Resource("R1")
print("Start refcount:", sys.getrefcount(r) - 1)   # -1: getrefcount ka apna temp reference

alias = r
holder = [r]
print("alias + list ke baad:", sys.getrefcount(r) - 1)

del alias
holder.clear()
print("del + clear ke baad:", sys.getrefcount(r) - 1)

print("Ab aakhri naam hata rahe hain:")
del r                                       # count 0 -> turant __del__
print("del r ke turant baad ye line chali")


def use_temp():
    temp = Resource("R2")                   # function ke andar local
    return "function khatam"

print("Function call:")
print(" ", use_temp())                      # return hote hi R2 free


# Count 0 hone tak object zinda rehta hai
r3 = Resource("R3")
watch = weakref.ref(r3)                      # weakref count nahi badhata
another = r3
del r3
print("r3 naam gaya, par object zinda?", watch() is not None)
del another
print("aakhri naam bhi gaya, object zinda?", watch() is not None)
