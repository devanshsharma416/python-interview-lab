"""__new__ vs __init__, singleton: python3 example.py"""

import threading


class Tracer:
    def __new__(cls, *args):
        print(f"  __new__ chala, cls={cls.__name__}, args={args}")
        return super().__new__(cls)

    def __init__(self, value):
        print(f"  __init__ chala, value={value}")
        self.value = value

print("1. Order:")
Tracer(42)


# 2. Classic singleton (thread-safe)
class Config:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:          # double-checked locking
                    cls._instance = super().__new__(cls)
                    cls._instance.settings = {}
        return cls._instance

a, b = Config(), Config()
a.settings["debug"] = True
print("\n2. Singleton same object?", a is b, "| b.settings:", b.settings)


# 3. Metaclass singleton: __init__ bhi sirf ek baar
class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

class Database(metaclass=SingletonMeta):
    def __init__(self, url):
        print(f"  Database.__init__({url})")
        self.url = url

print("\n3. Metaclass singleton:")
d1, d2 = Database("pg://one"), Database("pg://two")
print("  same?", d1 is d2, "| url:", d2.url)


# 4. Immutable subclass
class Celsius(float):
    def __new__(cls, value):
        if value < -273.15:
            raise ValueError("absolute zero se neeche nahi")
        return super().__new__(cls, round(value, 1))

print("\n4. Celsius(36.66) =", Celsius(36.66), "| float bhi hai:", isinstance(Celsius(1), float))


# 5. Object caching (flyweight)
class Color:
    _cache = {}

    def __new__(cls, name):
        if name not in cls._cache:
            obj = super().__new__(cls)
            obj.name = name
            cls._cache[name] = obj
        return cls._cache[name]

print("5. Color('red') is Color('red'):", Color("red") is Color("red"))


# 6. __new__ doosri class lautaye to __init__ nahi chalta
class Weird:
    def __new__(cls):
        return "main string hoon"
    def __init__(self):
        print("ye kabhi nahi chalega")

print("6. Weird() ->", repr(Weird()))
