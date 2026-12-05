# 09. Properties (@property, getter/setter)

## Ek line mein
`@property` se method ko **attribute ki tarah access** kar sakte ho, aur andar validation ya calculation chala sakte ho.

## Simple explanation
Tum chahte ho `person.age = -5` na ho sake. Java mein `setAge()` likhte. Python mein:
```python
@property
def age(self): return self._age

@age.setter
def age(self, value):
    if value < 0: raise ValueError
    self._age = value
```
Bahar wala ab bhi `person.age = 30` likhta hai (simple syntax), par andar check chalta hai.

## Kab use karein
- **Validation:** galat value pe error
- **Computed/derived value:** `circle.area` (store nahi, har baar calculate)
- **Read-only attribute:** sirf getter, setter nahi → assign karne pe `AttributeError`
- **Backward compatibility:** pehle plain attribute tha, ab logic chahiye → property bana do, bahar ka code nahi tootega

## Parts
- `@property` → getter
- `@x.setter` → setter
- `@x.deleter` → `del obj.x` pe
- Andar value `self._x` mein rakho (underscore ke saath), warna setter khud ko infinite call karega.

## `functools.cached_property`
Pehli baar calculate, phir cache. Mehengi calculation ke liye.

## Interview sawaal
1. **`@property` kyun, getter/setter methods kyun nahi?** Pythonic; public API simple attribute jaisa rehta hai; baad mein logic jodne se callers nahi tootte.
2. **Read-only attribute kaise?** Sirf `@property`, setter mat do.
3. **Setter mein `self.age = value` likha to kya hoga?** Setter khud ko call karega → `RecursionError`. `self._age` use karo.

## Yaad rakh
> Property = darwaze pe guard. Bahar se normal darwaza dikhta hai, andar check hota hai.
