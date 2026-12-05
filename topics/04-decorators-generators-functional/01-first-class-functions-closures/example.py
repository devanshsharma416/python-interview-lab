"""First-class functions & closures: python3 example.py"""

import operator

# 1. Function as value
def shout(s):
    return s.upper() + "!"

speak = shout
ops = {"+": operator.add, "-": operator.sub, "*": operator.mul}
print("1.", speak("hi"), "| dict se:", ops["*"](6, 7))
print("   higher-order:", sorted(["bb", "a", "ccc"], key=len), list(map(shout, ["x", "y"])))


# 2. Closure factory
def make_multiplier(n):
    def multiply(x):
        return x * n
    return multiply

double, triple = make_multiplier(2), make_multiplier(3)
print("2.", double(5), triple(5), "| closure cell:", triple.__closure__[0].cell_contents)


# 3. nonlocal: state bina class ke
def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter

c = make_counter()
c(); c()
print("3. counter:", c())


# 4. Closure se config (jaise logger with prefix)
def make_logger(prefix):
    def log(msg):
        return f"[{prefix}] {msg}"
    return log

db_log = make_logger("DB")
print("4.", db_log("connected"))


# 5. LEGB aur UnboundLocalError
x = "global"
def outer():
    x = "enclosing"
    def inner():
        return x                      # E se mila
    return inner()
print("5.", outer())

def broken():
    try:
        print(x)                      # x local maana gaya kyunki neeche assign hai
        x = 1
    except UnboundLocalError as e:
        return f"UnboundLocalError: {e}"
print("  ", broken())


# 6. Late binding
late = [lambda: i for i in range(3)]
fixed = [lambda i=i: i for i in range(3)]
print("6. late:", [f() for f in late], "| fixed:", [f() for f in fixed])
