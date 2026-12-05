"""09: "Python mein implement karo" wale sawaal: LRU cache, decorators, generators,
context manager, dict utilities. Ye Python-specific rounds mein sabse zyada aate hain."""

import functools
import re
import time
from collections import Counter, OrderedDict


class LRUCache:
    """Fixed capacity cache; full hone pe least-recently-used item hatao. get/put O(1)."""

    def __init__(self, capacity):
        """Q: capacity ke saath cache banao."""
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        """Q: Value lautao (nahi to -1) aur key ko 'recent' mark karo."""
        if key not in self.data:
            return -1
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        """Q: Daalo/update karo; capacity cross ho to sabse purana hatao."""
        if key in self.data:
            self.data.move_to_end(key)
        self.data[key] = value
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)


def retry(times, exceptions=(Exception,), delay=0.0):
    """Q: Decorator factory: fail hone pe `times` baar tak try kare; phir aakhri exception raise.
    Usage: @retry(3, exceptions=(ConnectionError,))
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if attempt == times:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator


def memoize(func):
    """Q: Decorator jo results cache kare (positional args ke liye), lru_cache use kiye bina.
    """
    cache = {}

    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]

    wrapper.cache = cache
    return wrapper


class Timer:
    """Context manager: `with Timer() as t:` ke baad t.elapsed (seconds) mile."""

    def __enter__(self):
        """Q: Start time note karo, self lautao."""
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        """Q: elapsed set karo; exception ko dabao MAT."""
        self.elapsed = time.perf_counter() - self.start
        return False


def batched(iterable, size):
    """Q: Generator: iterable ko `size` ke chunks (lists) mein do; aakhri chhota ho sakta hai.
    Example: list(batched(range(5), 2)) -> [[0, 1], [2, 3], [4]]
    """
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


def fib_gen():
    """Q: Infinite Fibonacci generator: 0, 1, 1, 2, 3, ...
    """
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


class MyRange:
    """range jaisa iterable (start, stop, step>0), jo baar-baar iterate ho sake."""

    def __init__(self, start, stop, step=1):
        """Q: Values store karo."""
        self.start, self.stop, self.step = start, stop, step

    def __iter__(self):
        """Q: Har baar naya iterator do (generator use kar sakte ho)."""
        current = self.start
        while current < self.stop:
            yield current
            current += self.step

    def __len__(self):
        """Q: Kitne elements honge."""
        return max(0, (self.stop - self.start + self.step - 1) // self.step)


def flatten_dict(d, parent="", sep="."):
    """Q: Nested dict ko flat karo, keys dot se jodo.
    Example: flatten_dict({"a": 1, "b": {"c": 2, "d": {"e": 3}}}) -> {"a": 1, "b.c": 2, "b.d.e": 3}
    """
    out = {}
    for k, v in d.items():
        key = f"{parent}{sep}{k}" if parent else k
        if isinstance(v, dict) and v:
            out.update(flatten_dict(v, key, sep))
        else:
            out[key] = v
    return out


def deep_get(d, path, default=None):
    """Q: "a.b.c" path se nested value nikalo; beech mein kuch missing ho to default.
    Example: deep_get({"a": {"b": {"c": 5}}}, "a.b.c") -> 5
    """
    current = d
    for part in path.split("."):
        if not isinstance(current, dict) or part not in current:
            return default
        current = current[part]
    return current


def merge_counts(*dicts):
    """Q: Kai dicts merge karo, same key ki values JODO.
    Example: merge_counts({"a": 1, "b": 2}, {"a": 3}) -> {"a": 4, "b": 2}
    """
    total = Counter()
    for d in dicts:
        total.update(d)
    return dict(total)


def top_words(text, n):
    """Q: Text ke top n words (lowercase, sirf letters/apostrophe), count desc, tie pe alphabetical.
    Example: top_words("the cat and the hat", 1) -> [("the", 2)]
    """
    words = re.findall(r"[a-z']+", text.lower())
    return sorted(Counter(words).items(), key=lambda kv: (-kv[1], kv[0]))[:n]


def chunk_string(s, size):
    """Q: String ko fixed size tukdon mein todo.
    Example: chunk_string("abcdefg", 3) -> ["abc", "def", "g"]
    """
    return [s[i:i + size] for i in range(0, len(s), size)]


class Singleton:
    """Sirf ek hi instance bane, chahe kitni baar Singleton() call karo."""

    _instance = None

    def __new__(cls):
        """Q: Pehli baar object banao, baad mein wahi lautao."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


# ------------------------------ tests ------------------------------
def test_lru_cache():
    c = LRUCache(2)
    c.put(1, "a"); c.put(2, "b")
    assert c.get(1) == "a"          # 1 ab recent
    c.put(3, "c")                    # 2 hatna chahiye
    assert c.get(2) == -1 and c.get(3) == "c"
    c.put(1, "z")
    assert c.get(1) == "z"

def test_retry():
    calls = {"n": 0}

    @retry(3, exceptions=(ConnectionError,))
    def flaky():
        calls["n"] += 1
        if calls["n"] < 3:
            raise ConnectionError
        return "ok"

    assert flaky() == "ok" and calls["n"] == 3 and flaky.__name__ == "flaky"

    @retry(2, exceptions=(ValueError,))
    def always_fails():
        raise ValueError("bad")

    try:
        always_fails()
        raise AssertionError("raise hona chahiye tha")
    except ValueError:
        pass

def test_memoize():
    calls = []

    @memoize
    def square(x):
        calls.append(x)
        return x * x

    assert square(4) == 16 and square(4) == 16 and calls == [4]

def test_timer():
    with Timer() as t:
        sum(range(1000))
    assert t.elapsed >= 0
    try:
        with Timer():
            raise KeyError
        raise AssertionError("exception dabna nahi chahiye")
    except KeyError:
        pass

def test_batched():
    assert list(batched(range(5), 2)) == [[0, 1], [2, 3], [4]]
    assert list(batched([], 3)) == []

def test_fib_gen():
    gen = fib_gen()
    assert [next(gen) for _ in range(7)] == [0, 1, 1, 2, 3, 5, 8]

def test_my_range():
    r = MyRange(0, 10, 3)
    assert list(r) == [0, 3, 6, 9] and list(r) == [0, 3, 6, 9] and len(r) == 4
    assert list(MyRange(5, 5)) == [] and len(MyRange(5, 5)) == 0

def test_flatten_dict():
    assert flatten_dict({"a": 1, "b": {"c": 2, "d": {"e": 3}}}) == {"a": 1, "b.c": 2, "b.d.e": 3}

def test_deep_get():
    data = {"a": {"b": {"c": 5}}, "x": 1}
    assert deep_get(data, "a.b.c") == 5
    assert deep_get(data, "a.z.c", "none") == "none"
    assert deep_get(data, "x.y") is None

def test_merge_counts():
    assert merge_counts({"a": 1, "b": 2}, {"a": 3}, {}) == {"a": 4, "b": 2}

def test_top_words():
    assert top_words("the cat and the hat", 1) == [("the", 2)]
    assert top_words("B a b A c", 2) == [("a", 2), ("b", 2)]

def test_chunk_string():
    assert chunk_string("abcdefg", 3) == ["abc", "def", "g"]
    assert chunk_string("", 3) == []

def test_singleton():
    assert Singleton() is Singleton()
