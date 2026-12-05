# 03. `__slots__`

## Ek line mein
`__slots__` batata hai ki object mein **sirf ye attributes** honge. Python per-object `__dict__` nahi banata → **kam memory, thoda tez access**.

## Simple explanation
Normal object ke andar ek dictionary hoti hai (`__dict__`) jisme attributes rehte hain. Dictionary flexible par bhaari hai.
`__slots__ = ("x", "y")` → fixed jagah, jaise tuple. Laakhon objects (points, records, nodes) ho to bahut memory bachti hai.

## Fayde
- Memory kaafi kam (aksar 40-50%+ per object)
- Attribute access thoda tez
- Galti se naya attribute (typo) add nahi hoga → `AttributeError`

## Nuksaan / dhyaan
- Naye attributes dynamically add nahi kar sakte
- Default values class attribute se slot ke saath nahi de sakte (same naam conflict) → `__init__` mein do
- **Inheritance:** child class ne `__slots__` nahi likha to child ke objects mein `__dict__` wapas aa jaata hai
- Weakref chahiye to `"__weakref__"` slot mein daalo
- Multiple inheritance mein do parents dono non-empty slots → conflict
- `@dataclass(slots=True)` (3.10+) easy tareeka

## Kab use karein
Bahut saare chhote objects (millions): data records, graph nodes, game entities. Normal classes mein zarurat nahi.

## Interview sawaal
1. **`__slots__` kya karta hai?** `__dict__` hata ke fixed attributes; memory + speed.
2. **Nuksaan?** Dynamic attributes nahi, inheritance mein dhyaan, weakref ke liye alag slot.
3. **Kab use karoge?** Laakhon instances wali halki classes.

## Yaad rakh
> `__slots__` = fixed seats wali bus. Jagah kam lagti hai, par extra passenger nahi chadh sakta.
