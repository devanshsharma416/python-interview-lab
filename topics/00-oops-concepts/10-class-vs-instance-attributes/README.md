# 10. Class vs Instance Attributes

## Ek line mein
- **Class attribute:** class pe define, **sab objects share** karte hain.
- **Instance attribute:** `self.x`, **har object ka apna**.

## Lookup ka order
`obj.x` likha to Python:
1. Pehle object ke apne `__dict__` mein dhoondhta hai
2. Nahi mila to class mein
3. Phir parent classes mein (MRO order)

## Do bade traps
**Trap 1: Mutable class attribute**
```python
class Team:
    members = []          # sab teams ki EK hi list!
```
`team_a.members.append("x")` → team_b mein bhi dikhega. **Fix:** `__init__` mein `self.members = []`.

**Trap 2: Shadowing**
```python
obj.count += 1
```
Ye class attribute nahi badalta. Object pe **naya instance attribute** ban jaata hai jo class wale ko chhupa deta hai. Class wala badalna hai to `ClassName.count += 1`.

## Kab class attribute use karein
- Constants (`wheels = 4`, `TAX_RATE = 0.18`)
- Sab objects ka shared counter (`ClassName.count`)
- Default values (immutable ho to safe)

## Interview sawaal
1. **Class aur instance attribute mein fark?** Shared vs per-object. Lookup pehle instance, phir class.
2. **Class attribute mein list rakhi, kya problem?** Sab objects ek hi list share karenge.
3. **`obj.count += 1` class attribute badalta hai?** Nahi, naya instance attribute banta hai.

## Yaad rakh
> Class attribute = ghar ka common fridge. Instance attribute = har bande ka apna tiffin.
