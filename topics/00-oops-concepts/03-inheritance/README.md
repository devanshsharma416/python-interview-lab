# 03. Inheritance

## Ek line mein
Nayi class (child) purani class (parent) ki **attributes aur methods le leti hai**, aur apni nayi cheezein jod sakti hai.

## Simple explanation
"Vehicle" mein `start()` hai. "Car" aur "Bike" dono vehicle hain, to dobara `start()` likhne ki zarurat nahi.
`class Car(Vehicle)` likha aur `start()` mil gaya. Ye **"is-a"** rishta hai: Car *is a* Vehicle.

## Types of inheritance

| Type | Shape | Example |
|---|---|---|
| Single | A → B | `class Dog(Animal)` |
| Multilevel | A → B → C | `Animal → Dog → Puppy` |
| Hierarchical | A → B, A → C | `Animal → Dog`, `Animal → Cat` |
| Multiple | A, B → C | `class FlyingCar(Car, Plane)` |
| Hybrid | Upar ke mix (diamond) | `A → B, C → D` |

## Important points
- `super().__init__(...)` se parent ka constructor chalao, warna parent ke attributes set nahi honge.
- Child parent ka method **override** kar sakta hai (same naam se naya version).
- `isinstance(obj, Parent)` child object ke liye bhi True.
- `issubclass(Child, Parent)` class level check.
- Har class aakhir mein `object` se inherit karti hai.
- Multiple inheritance mein order **MRO** decide karta hai (07 folder).

## Kab use karein, kab nahi
- Use: sach mein "is-a" rishta ho, aur common behaviour share karna ho.
- Mat karo: sirf code reuse ke liye. Wahan **composition** ("has-a") better hai (Advanced OOP folder).

## Interview sawaal
1. **Inheritance ke types?** Single, multilevel, hierarchical, multiple, hybrid.
2. **Python multiple inheritance support karta hai?** Haan; method lookup MRO (C3) se hota hai.
3. **`super()` kyun use karein, `Parent.__init__(self)` kyun nahi?** `super()` MRO follow karta hai, multiple inheritance mein har class ek hi baar chalti hai; hardcoded naam se diamond mein double call ho sakti hai.

## Yaad rakh
> Inheritance = "is-a". Child sab le leta hai, chahe to badal bhi sakta hai.
