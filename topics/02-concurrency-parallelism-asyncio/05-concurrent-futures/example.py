"""concurrent.futures: python3 example.py"""

import random
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, as_completed, wait


def call_api(user_id):
    delay = random.uniform(0.05, 0.3)
    time.sleep(delay)
    if user_id == 3:
        raise ConnectionError(f"user {user_id} ka API down")
    return {"id": user_id, "ms": round(delay * 1000)}


with ThreadPoolExecutor(max_workers=5) as ex:
    # 1. map: order same, par exception pe iteration ruk jaata hai
    print("map (ids 1,2):", [r["id"] for r in ex.map(call_api, [1, 2])])

    # 2. submit + as_completed: jo pehle aaye
    futures = {ex.submit(call_api, uid): uid for uid in range(1, 6)}
    for fut in as_completed(futures):
        uid = futures[fut]
        try:
            print(f"  user {uid} done: {fut.result()['ms']}ms")
        except ConnectionError as e:
            print(f"  user {uid} FAILED: {e}")

    # 3. wait(FIRST_COMPLETED): sabse tez jawab chahiye (jaise multiple mirrors)
    futures = [ex.submit(call_api, uid) for uid in (10, 11, 12)]
    done, pending = wait(futures, return_when=FIRST_COMPLETED)
    print("Sabse pehle aaya:", next(iter(done)).result()["id"], "| abhi pending:", len(pending))

    # 4. timeout
    slow = ex.submit(time.sleep, 1)
    try:
        slow.result(timeout=0.1)
    except TimeoutError:
        print("result(timeout=0.1): TimeoutError")
