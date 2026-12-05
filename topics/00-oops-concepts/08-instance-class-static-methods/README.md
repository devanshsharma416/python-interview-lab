# 08. Instance, Class & Static Methods

## Ek line mein
| Type | Pehla parameter | Kis cheez tak pahunch | Kab use |
|---|---|---|---|
| Instance method | `self` (object) | Object + class dono | Object ke data pe kaam |
| `@classmethod` | `cls` (class) | Sirf class | Alternative constructors, class-level data |
| `@staticmethod` | Kuch nahi | Kuch nahi | Utility function jo logically class se juda ho |

## Simple explanation
- **Instance method:** "Mera (is object ka) balance batao." → `self.balance`
- **Class method:** "Is class ke kitne objects bane?" ya "String se object banao." → `cls.count`, `cls(...)`
- **Static method:** "Ye email valid hai?" Na object chahiye na class, bas class ke paas rakha hai kyunki related hai.

## @classmethod ka sabse bada use: alternative constructors
```python
Date.from_string("2026-12-06")
Date.today()
dict.fromkeys(["a", "b"])   # built-in example
```
Fayda: subclass pe call karo to **subclass ka object** banta hai, kyunki `cls` wahi subclass hota hai. Static method mein ye nahi hota.

## Interview sawaal
1. **classmethod vs staticmethod?** classmethod ko `cls` milta hai (class data, factories, inheritance-friendly); staticmethod ko kuch nahi.
2. **Static method object se call kar sakte hain?** Haan, `obj.method()` aur `Class.method()` dono.
3. **Factory method classmethod kyun, staticmethod kyun nahi?** `cls(...)` subclass ke saath sahi type banata hai; staticmethod mein class ka naam hardcode karna padega.

## Yaad rakh
> self = "main", cls = "meri family", static = "padosi jo bas yahan rehta hai".
