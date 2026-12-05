# 06. Abstraction

## Ek line mein
User ko sirf **"kya kar sakte ho"** dikhao, **"andar kaise hota hai"** chhupa lo.

## Simple explanation
Car chalate ho to steering, brake, accelerator use karte ho. Engine mein fuel kaise jalta hai, wo jaanne ki zarurat nahi.
Code mein: `payment.pay(500)`. Ye UPI hai, card hai ya wallet, caller ko farak nahi padta.

## Python mein kaise: Abstract Base Class (ABC)
```python
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount): ...
```
- `ABC` se inherit + `@abstractmethod` = **"contract"**: har child ko ye method likhna hi padega.
- Abstract class ka **object nahi ban sakta** → `TypeError`.
- Child ne saare abstract methods implement nahi kiye → uska object bhi nahi banega.
- Abstract class mein **normal (concrete) methods** bhi ho sakte hain jo sab children share karein.
- Abstract **property** bhi ho sakti hai (`@property` + `@abstractmethod`).

## Abstraction vs Encapsulation

| Abstraction | Encapsulation |
|---|---|
| Complexity chhupana | Data chhupana/bachana |
| Design level: "kya" | Implementation level: "kaise store" |
| ABC, interfaces | `_x`, `__x`, property |

## Interface Python mein?
Alag `interface` keyword nahi. Saare methods abstract wali ABC = interface. Ya `typing.Protocol` (structural typing, Typing folder dekh).

## Interview sawaal
1. **Abstract class ka object bana sakte hain?** Nahi, `TypeError`.
2. **Abstract class mein constructor ho sakta hai?** Haan, child `super().__init__()` se use karta hai.
3. **Abstraction ka real fayda?** Caller code implementation se bandha nahi; naya payment method add karna = nayi class, purana code same.

## Yaad rakh
> Abstraction = remote ke buttons. Andar ka circuit tumhara sar-dard nahi.
