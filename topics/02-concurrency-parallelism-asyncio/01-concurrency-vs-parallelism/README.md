# 01. Concurrency vs Parallelism

## Ek line mein
- **Concurrency:** kai kaam ek hi samay-seema mein **progress** kar rahe hain, bari-bari switch karke. (Ek cook, kai dishes.)
- **Parallelism:** kai kaam **sach mein ek hi pal mein** chal rahe hain, alag cores pe. (Kai cooks.)

## Simple explanation
Ek cook hai. Chai ka paani ubal raha hai (wait), tab tak wo sabzi kaat leta hai. Dono kaam "ek saath" ho rahe hain par cook ek hi hai → **concurrency**.
Teen cooks teen dishes bana rahe hain → **parallelism**.

## I/O-bound vs CPU-bound (sabse important decision)
| | I/O-bound | CPU-bound |
|---|---|---|
| Time kahan jaata hai | Wait mein (network, disk, DB, API) | Calculation mein |
| Example | 100 URLs download, DB queries | Image resize, ML training, bade loops |
| Python mein best | **asyncio** ya **threading** | **multiprocessing** |
| Kyun | Wait ke dauraan doosra kaam | GIL bypass, multiple cores |

## Decision table
| Situation | Tool |
|---|---|
| Kuch dozen network calls, sync library (`requests`) | `ThreadPoolExecutor` |
| Hazaaron connections, async libraries available | `asyncio` |
| Heavy calculation, cores use karne hain | `ProcessPoolExecutor` / `multiprocessing` |
| Numbers ka heavy kaam | NumPy (andar C, GIL release) |
| Mix: async app mein ek blocking/CPU function | `asyncio.to_thread` / `run_in_executor` |

## Interview sawaal
1. **Concurrency vs parallelism?** Switching se progress vs simultaneous execution.
2. **Python mein true parallelism kaise?** Multiprocessing (ya GIL release karne wali C libraries, ya free-threaded build).
3. **Web scraper ke liye kya chunoge?** I/O-bound: asyncio (httpx/aiohttp) ya threads.

## Yaad rakh
> Wait zyada → async/threads. Dimaag ka kaam zyada → processes.
