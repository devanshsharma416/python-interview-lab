# 07. GIL (Global Interpreter Lock)

## Ek line mein
CPython mein ek **global lock** hai jiski wajah se **ek waqt pe sirf ek thread Python bytecode chala sakta hai**, chahe CPU mein kitne bhi cores hon.

## GIL kyun hai?
- Reference counting har object pe count badhata-ghatata hai. Do threads ek saath update karein to count galat → crash ya leak.
- Har object pe alag lock = bahut slow. Isliye **ek bada lock** (GIL): simple, single-thread code tez, C extensions likhna aasaan.

## Asar kya hai?
| Kaam ka type | Threads se fayda? | Kyun |
|---|---|---|
| **I/O-bound** (network, disk, DB, API, sleep) | **Haan** | I/O ke wait mein thread GIL chhod deta hai, doosra chal leta hai |
| **CPU-bound** (maths, loops, image processing) | **Nahi** | Sab threads GIL ke liye line mein; ek waqt ek hi chalega |

## CPU-bound ke liye kya karein
- **multiprocessing** / `ProcessPoolExecutor`: har process ka apna interpreter, apna GIL → asli parallelism
- **NumPy, pandas** jaise C libraries: heavy kaam ke dauraan GIL release karti hain
- Cython / C extensions / Rust (PyO3)

## Naya: free-threaded Python (3.13+)
- PEP 703: `python3.13t` jaisa alag build jisme GIL hata sakte ho.
- Abhi optional/experimental tha (3.14 mein officially supported build), single-thread thoda slow, kuch libraries ready nahi. Interview mein bonus point.

## Galatfahmi
- GIL ka matlab **thread-safety nahi** hai. `count += 1` (read-modify-write) do threads mein race condition de sakta hai → `Lock` chahiye.
- GIL sirf CPython mein hai; Jython/IronPython mein nahi.

## Interview sawaal
1. **GIL kya hai aur kyun?** Global lock, ek thread bytecode; refcounting ko safe aur implementation simple rakhne ke liye.
2. **Threading Python mein bekaar hai?** Nahi, I/O-bound ke liye bahut kaam ki.
3. **GIL hai to Lock kyun chahiye?** GIL bytecode instructions ke beech switch kar sakta hai; multi-step operations atomic nahi.

## Yaad rakh
> GIL = ek mic, kai speakers. Jab tak koi chup (I/O wait) na ho, doosra bol nahi sakta.
