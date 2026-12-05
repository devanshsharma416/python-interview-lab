# 03. Locks & Synchronization Primitives

## Race condition
Do threads ek saath `balance += 100` karein. Ye ek step nahi, teen steps hain: **read → add → write**. Beech mein switch hua to ek update kho jaata hai.

## Tools

| Tool | Kaam | Example |
|---|---|---|
| **`Lock`** | Ek waqt ek hi thread andar | Shared counter/balance update |
| **`RLock`** | Same thread dobara le sake (reentrant) | Recursive function jo lock leta hai |
| **`Semaphore(n)`** | Ek waqt max n threads | Max 3 DB connections |
| **`Event`** | Ek thread signal de, baaki wait karein | "Config load ho gaya, ab shuru karo" |
| **`Condition`** | Wait karo jab tak koi condition sach na ho | Producer-consumer (manual) |
| **`Barrier(n)`** | n threads ek point pe milein, phir aage | Phases mein kaam |
| **`queue.Queue`** | Thread-safe FIFO; andar locks already | Producer-consumer (best choice) |

Hamesha `with lock:` use karo: exception aaye tab bhi lock chhoot jaata hai.

## Deadlock
Thread 1 ke paas Lock A hai, B chahiye. Thread 2 ke paas B hai, A chahiye. Dono hamesha ke liye ruke.

**Bachne ke tareeke:**
1. Locks hamesha **same order** mein lo
2. `lock.acquire(timeout=...)`
3. Kam locks, chhote critical sections
4. Shared state hi kam rakho; Queue se message bhejo

## Interview sawaal
1. **Race condition kya hai, kaise rokoge?** Unsynchronized shared access; Lock / Queue / immutable data.
2. **Lock vs RLock?** RLock ko same thread dobara acquire kar sakta hai.
3. **Deadlock kya hai?** Circular wait; fixed lock order, timeouts.
4. **Semaphore kab?** Resource ke limited slots (connections, rate limit).

## Yaad rakh
> Lock = bathroom ki kundi. Semaphore = 3 bathrooms. Queue = token system.
