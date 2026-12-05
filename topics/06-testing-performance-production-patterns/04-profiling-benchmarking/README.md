# 04. Profiling & Benchmarking

## Golden rule
> "Premature optimization is the root of all evil." Pehle **measure**, phir **bottleneck** dhundho, phir optimize. Andaaze se nahi.

## Tools
| Tool | Kya batata hai | Kab |
|---|---|---|
| `time.perf_counter()` | Code block ka time | Quick check |
| `timeit` | Chhote snippets ka accurate benchmark (kai baar chala ke) | "A vs B kaunsa tez" |
| `cProfile` + `pstats` | **Kaunsa function** kitna time kha raha (calls, cumulative) | Slow program ka bottleneck |
| `line_profiler` (3rd party) | Line-by-line time | Function ke andar |
| `py-spy` (3rd party) | Chalte production process ka sampling profile, bina code badle | Live debugging |
| `tracemalloc` | Memory kahan allocate hui | Memory leak |
| `memory_profiler` / `scalene` | Line-wise memory/CPU | Deep dive |

## cProfile padhna
```bash
python -m cProfile -s cumulative app.py
```
- `ncalls`: kitni baar call hua
- `tottime`: sirf is function ka apna time
- `cumtime`: is function + iske andar bulaye functions ka time
**Bada `cumtime` wala, upar se neeche dekho.**

## Benchmark galtiyan
- Ek hi baar chala ke conclusion (noise) → `timeit` repeat karo, min/median lo
- Warm-up/caching ignore karna
- Unrealistic chhota data
- Debug mode/print ke saath measure karna

## Web backend mein
- APM tools (Datadog, New Relic, OpenTelemetry tracing): kaunsi API slow, kahan (DB? external call?)
- Aksar bottleneck = **DB queries (N+1)**, network, serialization; Python loop nahi.

## Interview sawaal
1. **Slow Python program kaise debug karoge?** Reproduce → cProfile/py-spy → hotspot → algorithm/data structure fix → dobara measure.
2. **tottime vs cumtime?** Apna vs andar ke calls milake.
3. **Production mein profiling?** py-spy (sampling, low overhead), APM/tracing.

## Yaad rakh
> Measure → Find → Fix → Measure again.
