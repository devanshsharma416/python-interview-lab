# 02. Encapsulation

## Ek line mein
Data aur us data pe kaam karne wale methods ko **ek unit (class) mein band karna**, aur andar ke data ko bahar ki galat chhed-chhaad se bachana.

## Simple explanation
ATM machine socho. Tum `withdraw(500)` button dabate ho; andar ka cash box seedha haath daal ke nahi nikaal sakte.
Machine pehle check karti hai ki balance hai ya nahi. Ye hi encapsulation hai: **access sirf controlled tareeke se.**

## Python mein kaise
Python mein Java jaisa `private` keyword **nahi hai**. Conventions hain:

| Likhawat | Matlab | Bahar se access? |
|---|---|---|
| `self.name` | Public | Haan |
| `self._name` | "Protected", internal use ke liye (sirf convention) | Haan, par mat karo |
| `self.__name` | **Name mangling**: Python naam badal ke `_ClassName__name` kar deta hai | `obj.__name` se nahi, `obj._ClassName__name` se haan |

- Name mangling ka asli maksad **subclass ke saath naam takraav rokna** hai, security nahi.
- Controlled access ke liye **`@property`** (getter/setter) use karo (09-properties dekh).
- Python philosophy: *"We are all consenting adults"*. Rok nahi, sirf ishara.

## Fayde
- Validation ek jagah (balance negative na ho)
- Andar ka implementation badal sakte ho bina bahar ka code tode
- Code samajhna aasaan: public methods = API

## Interview sawaal
1. **Python mein private variable hota hai?** Asli nahi. `__x` name mangling se `_Class__x` ban jaata hai, phir bhi access ho sakta hai.
2. **`_x` aur `__x` mein fark?** `_x` sirf convention; `__x` pe Python naam badalta hai.
3. **Encapsulation vs abstraction?** Encapsulation = data ko chhupana/bachana (kaise store hai). Abstraction = complexity chhupana (kya kar sakte ho, kaise hota hai wo nahi).

## Yaad rakh
> Encapsulation = ATM. Button do, tijori ki chaabi nahi.
