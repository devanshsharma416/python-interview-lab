# 01. Classes & Objects

## Ek line mein
**Class** ek blueprint (naksha) hai, **object** us naksha se bana asli ghar.

## Simple explanation
Socho "Car" ek class hai. Usme likha hai ki har car ka `brand`, `color` hoga aur wo `start()` kar sakti hai.
Ab `Car("Tata", "red")` aur `Car("Honda", "blue")` do alag **objects** (instances) hain. Blueprint ek, objects anek.

- **Attributes:** object ka data (`brand`, `color`)
- **Methods:** object ka behaviour, class ke andar functions (`start()`)
- **`__init__`:** constructor jaisa, object bante hi chalta hai aur initial data set karta hai
- **`self`:** "ye wala object". Python khud pass karta hai: `car.start()` = `Car.start(car)`

## Important points
- Python mein **sab kuch object hai**: int, function, class bhi.
- `__init__` object *banata* nahi, sirf *set up* karta hai. Banata `__new__` hai (Advanced OOP folder dekh).
- `type(obj)` batata hai object kis class ka hai, `isinstance(obj, Class)` check karta hai.
- `vars(obj)` ya `obj.__dict__` object ke saare attributes dikhata hai.
- `__str__` / `__repr__` se object print karne pe achha dikhta hai.

## Common galtiyan
- `self` likhna bhool jaana → `TypeError: takes 0 positional arguments but 1 was given`
- Class ke andar attribute bina `self.` ke likhna → wo local variable ban jaata hai.

## Interview sawaal
1. **Class aur object mein fark?** Class blueprint hai, object uska instance (memory mein asli data ke saath).
2. **`self` keyword hai?** Nahi, sirf convention. Pehla parameter current object hota hai, naam kuch bhi rakh sakte ho.
3. **`__init__` constructor hai?** Technically initializer hai. Object `__new__` banata hai, `__init__` usme values bharta hai.

## Yaad rakh
> Class = naksha, Object = ghar, `self` = "main khud", `__init__` = ghar mein furniture lagana.
