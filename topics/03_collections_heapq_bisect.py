"""03: collections, heapq, bisect: coding interviews ke hathiyaar.

Chala:  python3 topics/03_collections_heapq_bisect.py
"""

import bisect
import heapq
from collections import Counter, OrderedDict, defaultdict, deque, namedtuple

# ---------------------------------------------------------------
# Counter: ginti. Anagram, frequency, top-k problems
# ---------------------------------------------------------------
c = Counter("mississippi")
assert c["s"] == 4 and c["z"] == 0                  # missing key pe 0, KeyError nahi
assert c.most_common(2) == [("i", 4), ("s", 4)]     # same count pe first-seen order
assert Counter("listen") == Counter("silent")       # anagram check O(n)
c2 = Counter(a=3, b=1) - Counter(a=1, b=2)          # negative/zero hat jaate hain
assert c2 == Counter(a=2)
assert sum(Counter("aab").values()) == 3

# ---------------------------------------------------------------
# defaultdict: missing key pe default bana deta hai
# ---------------------------------------------------------------
groups = defaultdict(list)
for word in ["eat", "tea", "tan", "ate"]:
    groups["".join(sorted(word))].append(word)      # group anagrams
assert groups["aet"] == ["eat", "tea", "ate"]

graph = defaultdict(set)
graph["a"].add("b")
assert graph["x"] == set()                          # access se hi key ban jaati hai (dhyaan!)
assert "x" in graph

counts = defaultdict(int)
for ch in "aab":
    counts[ch] += 1
assert dict(counts) == {"a": 2, "b": 1}

# ---------------------------------------------------------------
# deque: dono taraf O(1). Queue, BFS, sliding window
# ---------------------------------------------------------------
q = deque([1, 2, 3])
q.append(4)
q.appendleft(0)
assert q.popleft() == 0 and q.pop() == 4
q.rotate(1)                                          # right rotate
assert list(q) == [3, 1, 2]
last3 = deque(maxlen=3)                              # purane apne aap gir jaate hain
for i in range(5):
    last3.append(i)
assert list(last3) == [2, 3, 4]
# list.pop(0) O(n) hai; queue ke liye HAMESHA deque

# ---------------------------------------------------------------
# OrderedDict: move_to_end + popitem(last=False) -> LRU cache
# ---------------------------------------------------------------
od = OrderedDict(a=1, b=2, c=3)
od.move_to_end("a")                                  # a ab sabse "recent"
assert list(od) == ["b", "c", "a"]
assert od.popitem(last=False) == ("b", 2)            # sabse purana nikalo

# ---------------------------------------------------------------
# namedtuple: halka, immutable record
# ---------------------------------------------------------------
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
assert p.x == 3 and p[1] == 4 and p == (3, 4)
assert p._replace(x=10) == Point(10, 4)
assert p._asdict() == {"x": 3, "y": 4}

# ---------------------------------------------------------------
# heapq: MIN-heap, list ke upar. push/pop O(log n), heapify O(n)
# ---------------------------------------------------------------
h = [5, 1, 8, 3]
heapq.heapify(h)                                     # in-place, O(n)
assert h[0] == 1                                     # h[0] hamesha minimum
heapq.heappush(h, 0)
assert heapq.heappop(h) == 0 and heapq.heappop(h) == 1

# Max-heap: negative daalo
mx = []
for v in [5, 1, 8]:
    heapq.heappush(mx, -v)
assert -heapq.heappop(mx) == 8

# Priority queue: (priority, counter, item); counter tie-break ke liye taaki items compare na hon
tasks = []
for i, (prio, name) in enumerate([(2, "write"), (1, "fix bug"), (2, "review")]):
    heapq.heappush(tasks, (prio, i, name))
assert [heapq.heappop(tasks)[2] for _ in range(3)] == ["fix bug", "write", "review"]

# Top-k: nlargest/nsmallest O(n log k)
scores = [40, 90, 10, 70, 60]
assert heapq.nlargest(2, scores) == [90, 70]
assert heapq.nsmallest(2, scores) == [10, 40]
assert heapq.nlargest(1, {"a": 3, "b": 7}.items(), key=lambda kv: kv[1]) == [("b", 7)]

# k sorted lists merge
assert list(heapq.merge([1, 4], [2, 3])) == [1, 2, 3, 4]

# ---------------------------------------------------------------
# bisect: sorted list mein binary search O(log n)
# ---------------------------------------------------------------
arr = [10, 20, 20, 30]
assert bisect.bisect_left(arr, 20) == 1          # pehli jagah jahan 20 daal sakte
assert bisect.bisect_right(arr, 20) == 3         # aakhri 20 ke baad
bisect.insort(arr, 25)                           # sorted order mein insert (insert O(n))
assert arr == [10, 20, 20, 25, 30]

def contains(sorted_list, x):
    i = bisect.bisect_left(sorted_list, x)
    return i < len(sorted_list) and sorted_list[i] == x
assert contains(arr, 25) and not contains(arr, 15)

# Grade lookup
def grade(score, cutoffs=(60, 70, 80, 90), letters="FDCBA"):
    return letters[bisect.bisect(cutoffs, score)]
assert [grade(s) for s in (55, 60, 85, 95)] == ["F", "D", "B", "A"]

print("03_collections_heapq_bisect: all checks passed")
