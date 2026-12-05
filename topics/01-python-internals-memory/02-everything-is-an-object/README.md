# 02. Everything is an Object (Names vs Objects)

## Ek line mein
Python mein **har cheez object hai** (int, string, function, class, module), aur **variable sirf ek naam (label) hai jo object pe chipka hai**.

## Simple explanation
C mein `int a = 5` ka matlab: "a" naam ka ek box, usme 5.
Python mein `a = 5` ka matlab: memory mein ek **object 5** hai, aur "a" naam ka **label** us pe chipka diya.
`b = a` → doosra label, same object. Copy nahi hua.

## Har object ke 3 cheezein
| | Kaise dekhein | Badal sakta hai? |
|---|---|---|
| **Identity** | `id(obj)` (CPython mein memory address) | Kabhi nahi |
| **Type** | `type(obj)` | Nahi |
| **Value** | object khud | Sirf mutable objects ki |

## `is` vs `==`
- `a == b` → values same hain? (`__eq__`)
- `a is b` → same object hai? (`id(a) == id(b)`)
- `None`, `True`, `False` ke liye `is`, baaki sab ke liye `==`.

## Functions aur classes bhi objects
- Function ko variable mein rakho, list mein daalo, argument mein bhejo (first-class functions).
- Class bhi object hai, `type` class ka. (`type(int) is type`)

## Argument passing: "pass by object reference"
Function ko object ka reference milta hai.
- Mutable object andar **modify** kiya → bahar dikhega
- Naam ko **naya object assign** kiya → bahar asar nahi

## Interview sawaal
1. **Python pass by value hai ya reference?** Dono nahi; "pass by object reference" / call by sharing.
2. **`id()` kya deta hai?** Object ki identity (CPython mein memory address).
3. **`a = b = []` ke baad `a.append(1)` kiya, `b` kya hoga?** `[1]`, dono same list.

## Yaad rakh
> Variable = sticker, object = cheez. Sticker hatao/badlo, cheez wahi rehti hai.
