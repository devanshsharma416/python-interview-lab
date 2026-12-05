# 05. Garbage Collector (Cycles & Generations)

## Ek line mein
Reference counting **cycles** nahi pakad paata. Python ka **cyclic garbage collector** samay-samay pe aise "ek-doosre ko pakde hue par bahar se unreachable" objects dhundh ke free karta hai.

## Cycle kya hai
```python
a = Node(); b = Node()
a.other = b; b.other = a
del a, b
```
Ab koi naam nahi, par a → b → a ek doosre ko pakde hue hain, count kabhi 0 nahi hoga. Ye **memory leak** ban jaata, agar GC na hota.

## GC kaise kaam karta hai (simple)
1. Sirf **container objects** track hote hain (list, dict, class instances); int/str nahi (wo cycle nahi bana sakte).
2. GC dekhta hai ki kis object ke references **sirf group ke andar se** aa rahe hain, bahar se nahi.
3. Aisa group unreachable hai → free.

## Generations (generational hypothesis)
"Zyada tar objects jawaani mein hi mar jaate hain."

| Generation | Kaun | Kitni baar check |
|---|---|---|
| Gen 0 | Naye objects | Sabse zyada baar |
| Gen 1 | Gen 0 se bache | Kam |
| Gen 2 | Purane, long-lived | Sabse kam |

Gen 0 mein allocations threshold (default 700-ish) cross ho to collection chalta hai. Bache hue objects agli generation mein promote. (3.13+ mein internals badle hain, concept same.)

## `gc` module
- `gc.collect()` → manually chalao, kitne objects mile wo lautata hai
- `gc.disable()` → band (kuch high-performance apps temporary band karti hain)
- `gc.get_threshold()`, `gc.get_count()`
- `gc.get_objects()` → saare tracked objects (debugging)

## Interview sawaal
1. **GC kyun chahiye agar refcounting hai?** Reference cycles ke liye.
2. **Generational GC kya hai?** Objects ko umar ke hisaab se 3 groups mein; naye zyada baar check, kyunki zyada tar naye objects jaldi mar jaate hain.
3. **GC disable karna safe hai?** Refcounting chalta rahega; sirf cycles leak honge. Short-lived scripts ya controlled cases mein log karte hain.

## Yaad rakh
> Refcount = roz ka safai wala. GC = mahine ka deep cleaning jo chhupe hue jaale (cycles) hatata hai.
