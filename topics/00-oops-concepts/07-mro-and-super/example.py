"""MRO aur super(): python3 example.py"""


class A:
    def __init__(self):
        print("  A init")
        super().__init__()

    def hello(self):
        return "A"


class B(A):
    def __init__(self):
        print("  B init")
        super().__init__()

    def hello(self):
        return "B -> " + super().hello()


class C(A):
    def __init__(self):
        print("  C init")
        super().__init__()

    def hello(self):
        return "C -> " + super().hello()


class D(B, C):
    def __init__(self):
        print("  D init")
        super().__init__()

    def hello(self):
        return "D -> " + super().hello()


print("MRO:", " -> ".join(k.__name__ for k in D.__mro__))
print("D() banate waqt init order (A sirf EK baar):")
d = D()
print("hello():", d.hello())          # D -> B -> C -> A  (B ka super() C ko gaya!)


# Order badlo: D2(C, B)
class D2(C, B):
    pass

print("D2 MRO:", " -> ".join(k.__name__ for k in D2.__mro__))


# Galat order: Python mana kar deta hai
try:
    class Bad(A, B):                   # A ko B se pehle, par B khud A ka child hai
        pass
except TypeError as e:
    print("Error:", e)


# Hardcoded parent call ka nuksaan
class P:
    def __init__(self):
        print("  P init")

class Q(P):
    def __init__(self):
        P.__init__(self)

class R(P):
    def __init__(self):
        P.__init__(self)

class S(Q, R):
    def __init__(self):
        Q.__init__(self)
        R.__init__(self)

print("Hardcoded calls se P DO baar:")
S()
