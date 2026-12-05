# 07. MRO (Method Resolution Order) & super()

## Ek line mein
Multiple inheritance mein jab method dhoondhna ho, Python **kis order mein classes check karega**, wo MRO hai.

## Simple explanation: Diamond problem
```
      A
     / \
    B   C
     \ /
      D
```
`D(B, C)`. Agar B aur C dono `hello()` override karte hain, to `D().hello()` kiska chalega? Aur A kitni baar chalega?
Python **C3 linearization** algorithm se ek fixed order banata hai:

```
D → B → C → A → object
```

## C3 ke rules (simple)
1. **Child hamesha parent se pehle.**
2. **Parents usi order mein jo class definition mein likha** (`D(B, C)` → B pehle, C baad mein).
3. **Har class sirf ek baar**, aur common parent (A) sabke baad.

Order consistent na ban sake to Python class banne hi nahi deta: `TypeError: Cannot create a consistent method resolution order`.

## MRO kaise dekhein
```python
D.__mro__      # tuple
D.mro()        # list
```

## super() ka asli matlab (sabse bada interview trap)
`super()` **parent ko nahi**, MRO mein **agli class** ko call karta hai.
D ke MRO mein B ke baad C hai, to **B ke andar `super()` C ko call karega**, A ko nahi, jabki B ka parent A hai!

Isi se **cooperative multiple inheritance** chalti hai: har class `super()` call kare to chain mein sab ek-ek baar chalte hain.

## `super()` vs `Parent.method(self)`
- `Parent.__init__(self)` hardcode → diamond mein A do baar chal sakta hai.
- `super().__init__()` → MRO follow, A ek hi baar.

## Interview sawaal
1. **MRO kya hai?** Multiple inheritance mein method lookup order; Python C3 linearization use karta hai.
2. **Diamond problem Python kaise solve karta hai?** C3 se: common base ek hi baar, aakhir mein.
3. **`super()` hamesha parent call karta hai?** Nahi, MRO ki agli class.

## Yaad rakh
> MRO = line. Bachcha pehle, phir parents left-to-right, dadaji aakhir mein, sirf ek baar.
