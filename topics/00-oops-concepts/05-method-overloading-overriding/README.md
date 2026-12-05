# 05. Method Overloading vs Overriding

## Ek line mein
- **Overloading:** same class mein same naam ke methods, alag parameters ke saath. **Python mein asli overloading nahi hota.**
- **Overriding:** child class parent ke method ko **same naam se dobara likhti hai**. Python mein poori tarah supported.

## Overloading Python mein kyun nahi?
Java mein `add(int a, int b)` aur `add(int a, int b, int c)` dono reh sakte hain.
Python mein class ke andar naam ek dictionary key ki tarah hai, to **doosra `def add` pehle wale ko overwrite** kar deta hai. Sirf aakhri bachta hai.

## To Python mein overloading jaisa kaam kaise karein?
1. **Default arguments:** `def add(a, b=0, c=0)`
2. **`*args` / `**kwargs`:** kitne bhi arguments
3. **Type ke hisaab se alag logic:** `functools.singledispatchmethod` (type dekh ke sahi function chunta hai)
4. **`typing.overload`:** sirf type checker ke liye alag signatures batata hai; runtime pe ek hi function chalta hai.

## Overriding
- Child mein same naam ka method → child wala chalega.
- Parent ka version bhi chahiye: `super().method()`.
- Overriding = **runtime polymorphism**.

## Overloading vs Overriding

| | Overloading | Overriding |
|---|---|---|
| Kahan | Same class | Parent-child |
| Parameters | Alag | Same (ideally) |
| Python support | Asli nahi (workarounds) | Haan |
| Polymorphism type | Compile-time | Runtime |

## Interview sawaal
1. **Python method overloading support karta hai?** Nahi. Aakhri definition jeetti hai. Default args, `*args`, ya `singledispatchmethod` se same effect.
2. **Operator overloading hota hai?** Haan, dunder methods (`__add__`, `__eq__`) se.
3. **Overridden method mein parent ka logic kaise chalao?** `super().method_name()`.

## Yaad rakh
> Overloading = Python mein "ek naam, ek function". Overriding = beta baap ka kaam apne tareeke se karta hai.
