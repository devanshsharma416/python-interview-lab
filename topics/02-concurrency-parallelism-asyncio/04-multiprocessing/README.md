# 04. Multiprocessing

## Ek line mein
Har kaam ke liye **alag Python process**: alag memory, alag interpreter, **alag GIL** → CPU cores ka asli parallel use.

## Basics
```python
from multiprocessing import Process, Pool

if __name__ == "__main__":        # ZAROORI
    with Pool(4) as pool:
        results = pool.map(square, range(10))
```

## `if __name__ == "__main__":` kyun zaroori?
macOS/Windows pe naya process **"spawn"** hota hai: wo tumhari file dobara import karta hai. Guard na ho to har child phir se processes banayega → infinite chain / error.

## Start methods
| Method | Kaise | Default kahan |
|---|---|---|
| `spawn` | Naya fresh interpreter, file import | macOS, Windows (aur Linux pe 3.14+) |
| `fork` | Parent process ki copy | Purane Linux defaults |
| `forkserver` | Ek server process se fork | Linux option |

## Data kaise jaata hai
- Processes memory share **nahi** karte. Arguments aur results **pickle** hoke jaate hain → bade data pe overhead.
- Isliye function aur arguments **picklable** hone chahiye (lambda, local functions nahi chalte with spawn).
- Communication: `multiprocessing.Queue`, `Pipe`, `Manager` (shared dict/list, slow), `Value`/`Array`, `shared_memory` (bade arrays bina copy).

## Kab use karein, kab nahi
- Use: CPU-heavy, independent tasks (image processing, parsing badi files, simulations)
- Mat: chhote tasks (process start + pickle ka kharcha zyada), I/O-bound (threads/async better)

## Interview sawaal
1. **Multiprocessing GIL ko kaise bypass karta hai?** Har process ka apna interpreter aur GIL.
2. **`__main__` guard kyun?** Spawn mein child module re-import karta hai; guard ke bina recursive process creation.
3. **Processes data kaise share karte hain?** Pickling via Queue/Pipe, Manager, shared_memory.

## Yaad rakh
> Multiprocessing = alag-alag kitchens. Har cook azaad, par saamaan bhejna (pickle) padta hai.
