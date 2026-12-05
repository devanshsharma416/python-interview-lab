"""Class vs instance attributes: python3 example.py"""


class Team:
    members = []                    # TRAP: sab objects share karenge
    count = 0

    def __init__(self, name):
        self.name = name            # instance attribute
        Team.count += 1             # class attribute sahi tareeke se badla


a, b = Team("A"), Team("B")
a.members.append("Ravi")
print("Team B ke members (galti se):", b.members)    # ['Ravi']
print("Kitni teams:", Team.count)


class FixedTeam:
    def __init__(self, name):
        self.name = name
        self.members = []           # har team ki apni list

x, y = FixedTeam("X"), FixedTeam("Y")
x.members.append("Neha")
print("Fixed: X =", x.members, "| Y =", y.members)


# Shadowing
class Counter:
    count = 0

c1, c2 = Counter(), Counter()
c1.count += 1                       # c1 pe NAYA instance attribute bana
print("c1:", c1.count, "| c2:", c2.count, "| Class:", Counter.count)
print("c1 ka apna dict:", vars(c1), "| c2 ka:", vars(c2))

Counter.count = 100                 # class badla
print("Class badla -> c1:", c1.count, "(apna wala) | c2:", c2.count, "(class se)")

# Lookup order
print("Pehle instance, phir class:", "count" in vars(c1), "count" in vars(c2))
