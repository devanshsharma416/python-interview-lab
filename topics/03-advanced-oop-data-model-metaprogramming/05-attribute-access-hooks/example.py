"""Attribute access hooks: python3 example.py"""


# 1. __getattr__: missing attributes ke liye (proxy)
class LoggingProxy:
    def __init__(self, wrapped):
        self._wrapped = wrapped
        self.calls = []

    def __getattr__(self, name):                   # sirf jab proxy pe nahi mila
        self.calls.append(name)
        return getattr(self._wrapped, name)

lst = LoggingProxy([3, 1, 2])
lst.append(0)
lst.sort()
print("1. Proxy forward:", lst._wrapped, "| calls logged:", lst.calls)


# 2. Dynamic API: client.users.list -> "GET /users/list"
class APIClient:
    def __init__(self, path=""):
        self._path = path

    def __getattr__(self, name):
        return APIClient(f"{self._path}/{name}")

    def __call__(self):
        return f"GET {self._path}"

print("2. Dynamic:", APIClient().users.active.list())


# 3. __setattr__: validation + change tracking
class Model:
    def __init__(self, **data):
        super().__setattr__("_dirty", set())       # recursion se bachne ke liye super()
        for k, v in data.items():
            setattr(self, k, v)
        self._dirty.clear()

    def __setattr__(self, name, value):
        if name == "age" and value < 0:
            raise ValueError("age negative nahi")
        self._dirty.add(name)
        super().__setattr__(name, value)

user = Model(name="Ravi", age=30)
user.age = 31
print("3. Changed fields:", user._dirty)
try:
    user.age = -1
except ValueError as e:
    print("   validation:", e)


# 4. Read-only object
class Frozen:
    def __init__(self, x):
        object.__setattr__(self, "x", x)

    def __setattr__(self, name, value):
        raise AttributeError(f"{name} read-only hai")

    def __delattr__(self, name):
        raise AttributeError("delete nahi kar sakte")

f = Frozen(5)
try:
    f.x = 10
except AttributeError as e:
    print("4.", e)


# 5. __getattribute__: har access (dhyaan se)
class Traced:
    def __init__(self):
        self.a = 1

    def __getattribute__(self, name):
        if not name.startswith("__"):
            print(f"   access: {name}")
        return super().__getattribute__(name)      # self.name likha to infinite recursion

    def __getattr__(self, name):
        return f"default-for-{name}"

t = Traced()
print("5.", t.a, "|", t.missing)
