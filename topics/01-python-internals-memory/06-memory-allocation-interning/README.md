# 06. Memory Allocation, Caching & Interning

## Ek line mein
CPython memory ko efficiently manage karne ke liye **pymalloc** allocator, **small int cache**, **string interning** aur **over-allocation** jaise tricks use karta hai.

## 1. Private heap aur pymalloc
- Saare Python objects ek **private heap** mein rehte hain (Python manage karta hai, tum direct nahi).
- Chhote objects (≤ 512 bytes) ke liye **pymalloc**: memory ko **arenas (256KB+) → pools (4KB) → blocks** mein baant ke rakhta hai. Har baar OS se maangna slow hota, isliye reuse.
- Bade objects ke liye seedha system `malloc`.
- Isliye kabhi-kabhi Python process memory OS ko turant wapas nahi deta.

## 2. Small integer cache
- **-5 se 256** tak ke ints startup pe ban jaate hain aur hamesha reuse hote hain.
- Isliye `a = 256; b = 256; a is b` → True. Bade numbers pe ye guarantee nahi.

## 3. String interning
- Kuch strings (identifiers jaise dikhne wali, chhoti, compile-time constants) ek hi copy mein rakhi jaati hain.
- `sys.intern(s)` se manually intern kar sakte ho: bahut saari repeated strings (jaise dict keys) mein memory + fast comparison.

> **Rule:** values compare karne ke liye **hamesha `==`**. `is` sirf `None`/`True`/`False`/sentinels ke liye.

## 4. List over-allocation
- `append` pe list har baar resize nahi hoti; **extra jagah pehle se** le leti hai (~12.5% + thoda).
- Isliye append **amortized O(1)**.

## 5. Size naapna
- `sys.getsizeof(obj)` → **shallow** size (andar ke objects count nahi).
- Deep size ke liye recursively jodna padta hai, ya `tracemalloc` / `pympler`.
- Empty object ka bhi overhead hota hai: int ~28 bytes, empty list ~56 bytes.

## Memory bachane ke tareeke
- Lists ki jagah **generators**
- Bahut saare objects → `__slots__`
- Numbers ki badi arrays → `array` module / NumPy
- Repeated strings → `sys.intern`

## Interview sawaal
1. **`a = 1000; b = 1000; a is b` kya dega?** Guarantee nahi (interactive mein aksar False). Small int cache sirf -5..256.
2. **list append O(1) kaise?** Over-allocation; kabhi-kabhi resize O(n), average O(1).
3. **`getsizeof` nested list ka poora size deta hai?** Nahi, shallow.

## Yaad rakh
> Python memory ka "wholesale" kharidta hai (pymalloc) aur chhoti cheezein reuse karta hai (cache/interning).
