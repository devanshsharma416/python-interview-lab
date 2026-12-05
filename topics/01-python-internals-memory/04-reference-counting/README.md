# 04. Reference Counting

## Ek line mein
Har object gintaa rehta hai ki **kitne naam/jagah use point kar rahe hain**. Count **0** hote hi object turant delete.

## Simple explanation
Ek kitaab jise 3 log padh rahe hain. Jab teeno ne waapas kar di (count 0), library use shelf se hata deti hai.

## Count kab badhta hai
- Naya naam assign: `b = a`
- Container mein daala: `lst.append(a)`
- Function argument mein bheja
- Attribute mein rakha: `obj.x = a`

## Count kab ghatta hai
- `del b` (naam hatata hai, object nahi!)
- Naam ko naya object assign: `b = None`
- Function khatam (local variables gaye)
- Container se hataya ya container khud gaya

## Fayde aur nuksaan
| Fayde | Nuksaan |
|---|---|
| Memory **turant** free, predictable | Har assignment pe count update ka overhead |
| Simple | **Reference cycles** nahi pakad paata (A → B → A) |
| | Thread-safe rakhne ke liye **GIL** chahiye tha |

Cycles ke liye alag **garbage collector** hai (05 dekh).

## Dekhne ka tareeka
`sys.getrefcount(obj)`: ye khud ek temporary reference jodta hai, isliye number 1 zyada aata hai.

## `del` ka sach
`del x` object ko delete **nahi** karta. Sirf naam `x` hatata hai aur count ek ghatata hai. Object tab hi jaata hai jab count 0 ho.

## Interview sawaal
1. **Python memory kaise free karta hai?** Reference counting (main) + cyclic GC (cycles ke liye).
2. **`del` object delete karta hai?** Nahi, naam hatata hai; count 0 hua to object free.
3. **Reference counting ki kamzori?** Cycles; aur multithreading mein count update ko safe rakhna (GIL ki wajah).

## Yaad rakh
> Count 0 = object gaya. `del` = sirf naam gaya.
