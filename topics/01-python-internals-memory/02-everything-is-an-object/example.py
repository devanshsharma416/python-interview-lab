"""Names vs objects: python3 example.py"""

a = [1, 2, 3]
b = a                                      # naya label, same object
print("a is b:", a is b, "| id same:", id(a) == id(b))
b.append(4)
print("a bhi badla:", a)

x = 10
y = x
y = y + 1                                  # naya object bana, y ab us pe
print("x:", x, "y:", y, "| same?", x is y)

# Har cheez object hai
for thing in (5, "hi", len, print, int, [].append):
    print(f"  {str(thing)[:30]:<32} type = {type(thing).__name__}")
print("type(int) is type:", type(int) is type)

# Function bhi object: attribute laga sakte ho, list mein rakh sakte ho
def greet():
    return "hello"
greet.author = "ravi"
handlers = [greet, str.upper]
print("Function attribute:", greet.author, "| list se call:", handlers[0]())


# Pass by object reference
def modify(lst):
    lst.append("added")                    # same object badla

def reassign(lst):
    lst = ["naya"]                         # sirf local label badla

data = []
modify(data)
reassign(data)
print("Function ke baad data:", data)

# == vs is
p, q = [1, 2], [1, 2]
print("p == q:", p == q, "| p is q:", p is q)
