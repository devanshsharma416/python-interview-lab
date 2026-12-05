# 04. Polymorphism

## Ek line mein
**Poly = anek, morph = roop.** Ek hi naam (method/operator) alag objects pe **alag tarah se kaam** kare.

## Simple explanation
Tum har jaanwar ko bolte ho `speak()`. Kutta "Bhow" bolta hai, billi "Meow".
Tumhara code ek hi hai: `for a in animals: a.speak()`. Kaun sa jaanwar hai, tumhe farak nahi padta.

## Python mein polymorphism ke tareeke
1. **Method overriding** (runtime polymorphism): child class parent ka method apne tareeke se likhti hai.
2. **Duck typing:** "Agar wo duck ki tarah chalta aur quack karta hai, to duck hai." Python type nahi dekhta, sirf ye dekhta hai ki method hai ya nahi. Inheritance zaroori nahi!
3. **Operator overloading:** `+` numbers ko jodta hai, strings ko concat, lists ko merge. Apni class ke liye `__add__` likh ke `+` ka matlab tum decide karo.
4. **Built-in functions:** `len()` string, list, dict sab pe chalta hai (andar `__len__` call hota hai).

## Fayde
- Naya type add karo, purana code badalna nahi padta (Open/Closed principle).
- `if type == "dog": ... elif type == "cat": ...` jaise lambe chains khatam.

## Interview sawaal
1. **Polymorphism ke types?** Compile-time (overloading; Python mein asli nahi) aur runtime (overriding). Python mein duck typing aur operator overloading bhi.
2. **Duck typing kya hai?** Object ka type nahi, uska behaviour (methods) matter karta hai.
3. **`len()` har cheez pe kaise chalta hai?** Har class `__len__` implement karti hai; `len(x)` andar `x.__len__()` bulata hai.

## Yaad rakh
> Ek remote, alag TV. Button same, kaam har TV apne tareeke se karta hai.
