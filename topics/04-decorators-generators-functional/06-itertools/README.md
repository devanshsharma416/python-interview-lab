# 06. itertools

## Ek line mein
`itertools` = iterators ke liye **ready-made, fast (C mein likhe), lazy tools**. Loops chhote aur memory efficient.

## Infinite
| Tool | Kya | Example |
|---|---|---|
| `count(start, step)` | 10, 11, 12, ... | IDs |
| `cycle(it)` | a, b, a, b, ... | Round-robin |
| `repeat(x, n)` | x, x, x | Default values |

## Combine / slice
| Tool | Kya |
|---|---|
| `chain(a, b)` / `chain.from_iterable` | Iterables jodo / flatten one level |
| `islice(it, start, stop, step)` | Iterator ka slice (generator pe bhi) |
| `zip_longest(a, b, fillvalue=)` | Chhote ko fill karke |
| `pairwise(it)` (3.10) | (1,2), (2,3), ... |
| `batched(it, n)` (3.12) | n-size tuples |
| `tee(it, n)` | Ek iterator ki n copies |

## Filter
| Tool | Kya |
|---|---|
| `takewhile(pred, it)` | Jab tak condition sach |
| `dropwhile(pred, it)` | Condition sach rahe tab tak chhodo |
| `filterfalse(pred, it)` | Jo False hon |
| `compress(data, selectors)` | Mask se chuno |

## Group / accumulate
| Tool | Kya |
|---|---|
| `groupby(it, key)` | **Lagataar** same key ke groups. **Pehle sort karo!** |
| `accumulate(it, func)` | Running total / running max |
| `starmap(f, pairs)` | `f(*pair)` |

## Combinatorics (interview favourites)
| Tool | Order matters? | Repeat? | `[1,2,3]`, r=2 |
|---|---|---|---|
| `product(a, b)` / `product(a, repeat=2)` | Haan | Haan | 9 |
| `permutations(it, r)` | Haan | Nahi | 6 |
| `combinations(it, r)` | Nahi | Nahi | 3 |
| `combinations_with_replacement` | Nahi | Haan | 6 |

## Interview sawaal
1. **groupby se pehle sort kyun?** Sirf consecutive same keys group hoti hain.
2. **permutations vs combinations?** Order matter karta hai vs nahi.
3. **Generator ka slice kaise?** `islice`.

## Yaad rakh
> Loop likhne se pehle socho: "itertools mein ye pehle se hai?"
