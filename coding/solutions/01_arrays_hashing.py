"""01: Arrays & Hashing. Pattern: "dekha hua yaad rakho" -> dict/set/Counter."""

from collections import Counter, defaultdict
import heapq


def two_sum(nums, target):
    """Q: nums mein do numbers ke INDEX lautao jinka sum target ho (exactly ek jawab hai).
    Example: two_sum([2, 7, 11, 15], 9) -> [0, 1]
    """
    # O(n) time, O(n) space: har number pe pucho "mera jodidaar pehle dekha?"
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
    return []


def contains_duplicate(nums):
    """Q: Koi value do baar aati hai to True.
    Example: contains_duplicate([1, 2, 3, 1]) -> True
    """
    # O(n): set ka size chhota hua matlab duplicate tha
    return len(set(nums)) != len(nums)


def is_anagram(s, t):
    """Q: Kya t, s ke letters ko rearrange karke bana hai?
    Example: is_anagram("listen", "silent") -> True
    """
    # O(n) Counter. (sorted(s) == sorted(t) bhi chalega, O(n log n))
    return Counter(s) == Counter(t)


def group_anagrams(words):
    """Q: Anagrams ko groups mein rakho. Group ke andar input order, groups pehli occurrence ke order mein.
    Example: group_anagrams(["eat","tea","tan","ate","nat","bat"])
             -> [["eat","tea","ate"], ["tan","nat"], ["bat"]]
    """
    # O(n * k log k): sorted word = group ki key
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)
    return list(groups.values())


def top_k_frequent(nums, k):
    """Q: Sabse zyada baar aane wale k elements (frequency desc; tie pe chhota number pehle).
    Example: top_k_frequent([1,1,1,2,2,3], 2) -> [1, 2]
    """
    # O(n log k) heap. Counter(nums).most_common(k) bhi seedha jawab hai.
    counts = Counter(nums)
    return [n for n, _ in heapq.nsmallest(k, counts.items(), key=lambda kv: (-kv[1], kv[0]))]


def product_except_self(nums):
    """Q: Har index pe baaki sab ka product, BINA division ke, O(n).
    Example: product_except_self([1, 2, 3, 4]) -> [24, 12, 8, 6]
    """
    # Left prefix product * right suffix product
    n = len(nums)
    result = [1] * n
    left = 1
    for i in range(n):
        result[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right
        right *= nums[i]
    return result


def longest_consecutive(nums):
    """Q: Lagataar numbers ki sabse lambi sequence ki length (unsorted input, O(n) chahiye).
    Example: longest_consecutive([100, 4, 200, 1, 3, 2]) -> 4   (1,2,3,4)
    """
    # Sirf sequence ki SHURUAAT se gino (jiska n-1 set mein nahi)
    s = set(nums)
    best = 0
    for n in s:
        if n - 1 not in s:
            length = 1
            while n + length in s:
                length += 1
            best = max(best, length)
    return best


def missing_number(nums):
    """Q: 0..n mein se ek number gayab hai, dhundho.
    Example: missing_number([3, 0, 1]) -> 2
    """
    # Expected sum - actual sum. (XOR trick bhi chalti hai)
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)


def find_duplicates(nums):
    """Q: Jo values ek se zyada baar aati hain, unki sorted list.
    Example: find_duplicates([4, 3, 2, 7, 8, 2, 3, 1]) -> [2, 3]
    """
    return sorted(n for n, c in Counter(nums).items() if c > 1)


# ------------------------------ tests ------------------------------
def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]

def test_contains_duplicate():
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3]) is False
    assert contains_duplicate([]) is False

def test_is_anagram():
    assert is_anagram("listen", "silent")
    assert not is_anagram("rat", "car")
    assert not is_anagram("aab", "ab")

def test_group_anagrams():
    assert group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]) == [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
    assert group_anagrams([""]) == [[""]]

def test_top_k_frequent():
    assert top_k_frequent([1, 1, 1, 2, 2, 3], 2) == [1, 2]
    assert top_k_frequent([4, 4, 5, 5, 6], 2) == [4, 5]
    assert top_k_frequent([7], 1) == [7]

def test_product_except_self():
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]

def test_longest_consecutive():
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert longest_consecutive([]) == 0

def test_missing_number():
    assert missing_number([3, 0, 1]) == 2
    assert missing_number([0, 1]) == 2
    assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8

def test_find_duplicates():
    assert find_duplicates([4, 3, 2, 7, 8, 2, 3, 1]) == [2, 3]
    assert find_duplicates([1, 2]) == []
