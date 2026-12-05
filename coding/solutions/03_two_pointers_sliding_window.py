"""03: Two pointers & sliding window. Nested loop O(n^2) ko O(n) banane ke patterns."""

from collections import defaultdict


def two_sum_sorted(nums, target):
    """Q: SORTED nums mein do numbers ke index (0-based) jinka sum target ho. O(1) extra space.
    Example: two_sum_sorted([2, 7, 11, 15], 9) -> [0, 1]
    """
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        total = nums[lo] + nums[hi]
        if total == target:
            return [lo, hi]
        if total < target:
            lo += 1          # sum chhota: left badhao
        else:
            hi -= 1          # sum bada: right ghatao
    return []


def remove_duplicates_sorted(nums):
    """Q: Sorted list se IN-PLACE duplicates hatao; unique count k lautao (nums[:k] unique hon).
    Example: nums=[1,1,2] -> return 2, nums[:2] == [1, 2]
    """
    if not nums:
        return 0
    write = 1                # slow pointer: agla unique kahan likhna hai
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write


def move_zeros(nums):
    """Q: Saare 0 ko end mein le jao IN-PLACE, baaki ka order same. Kuch return mat karo.
    Example: [0, 1, 0, 3, 12] -> [1, 3, 12, 0, 0]
    """
    pos = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[pos], nums[i] = nums[i], nums[pos]
            pos += 1


def is_subsequence(s, t):
    """Q: Kya s, t ka subsequence hai (order same, beech mein gap allowed)?
    Example: is_subsequence("ace", "abcde") -> True
    """
    i = 0
    for c in t:
        if i < len(s) and s[i] == c:
            i += 1
    return i == len(s)


def max_profit(prices):
    """Q: Ek baar kharido, baad mein ek baar becho. Max profit (loss ho to 0).
    Example: max_profit([7, 1, 5, 3, 6, 4]) -> 5
    """
    lowest = float("inf")
    best = 0
    for p in prices:
        lowest = min(lowest, p)
        best = max(best, p - lowest)
    return best


def max_sum_subarray_k(nums, k):
    """Q: Size k ke subarray ka maximum sum (fixed sliding window).
    Example: max_sum_subarray_k([2, 1, 5, 1, 3, 2], 3) -> 9
    """
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]      # naya andar, purana bahar
        best = max(best, window)
    return best


def longest_unique_substring(s):
    """Q: Bina repeat characters wale sabse lambe substring ki length (variable sliding window).
    Example: longest_unique_substring("abcabcbb") -> 3
    """
    last_seen = {}
    left = best = 0
    for right, c in enumerate(s):
        if c in last_seen and last_seen[c] >= left:
            left = last_seen[c] + 1          # window ko repeat ke aage le jao
        last_seen[c] = right
        best = max(best, right - left + 1)
    return best


def longest_k_distinct(s, k):
    """Q: At most k distinct characters wale sabse lambe substring ki length.
    Example: longest_k_distinct("eceba", 2) -> 3   ("ece")
    """
    counts = defaultdict(int)
    left = best = 0
    for right, c in enumerate(s):
        counts[c] += 1
        while len(counts) > k:               # shrink jab tak valid na ho
            counts[s[left]] -= 1
            if counts[s[left]] == 0:
                del counts[s[left]]
            left += 1
        best = max(best, right - left + 1)
    return best


def max_area(heights):
    """Q: Container with most water: do lines chuno jo sabse zyada paani rakhein.
    Example: max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) -> 49
    """
    lo, hi = 0, len(heights) - 1
    best = 0
    while lo < hi:
        best = max(best, (hi - lo) * min(heights[lo], heights[hi]))
        if heights[lo] < heights[hi]:        # chhoti line ko aage badhao
            lo += 1
        else:
            hi -= 1
    return best


def three_sum(nums):
    """Q: Saare unique triplets jinka sum 0 ho (har triplet sorted, list bhi sorted).
    Example: three_sum([-1, 0, 1, 2, -1, -4]) -> [[-1, -1, 2], [-1, 0, 1]]
    """
    nums = sorted(nums)
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue                          # same first number skip
        lo, hi = i + 1, len(nums) - 1
        while lo < hi:
            total = nums[i] + nums[lo] + nums[hi]
            if total < 0:
                lo += 1
            elif total > 0:
                hi -= 1
            else:
                result.append([nums[i], nums[lo], nums[hi]])
                lo += 1
                while lo < hi and nums[lo] == nums[lo - 1]:
                    lo += 1
    return result


# ------------------------------ tests ------------------------------
def test_two_sum_sorted():
    assert two_sum_sorted([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum_sorted([1, 3, 4, 5, 7, 11], 9) == [2, 3]

def test_remove_duplicates_sorted():
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = remove_duplicates_sorted(nums)
    assert k == 5 and nums[:k] == [0, 1, 2, 3, 4]
    assert remove_duplicates_sorted([]) == 0

def test_move_zeros():
    nums = [0, 1, 0, 3, 12]
    assert move_zeros(nums) is None and nums == [1, 3, 12, 0, 0]

def test_is_subsequence():
    assert is_subsequence("ace", "abcde")
    assert not is_subsequence("aec", "abcde")
    assert is_subsequence("", "abc")

def test_max_profit():
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0

def test_max_sum_subarray_k():
    assert max_sum_subarray_k([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_sum_subarray_k([-1, -2, -3], 2) == -3

def test_longest_unique_substring():
    assert longest_unique_substring("abcabcbb") == 3
    assert longest_unique_substring("bbbbb") == 1
    assert longest_unique_substring("pwwkew") == 3
    assert longest_unique_substring("abba") == 2
    assert longest_unique_substring("") == 0

def test_longest_k_distinct():
    assert longest_k_distinct("eceba", 2) == 3
    assert longest_k_distinct("aa", 1) == 2

def test_max_area():
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1

def test_three_sum():
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 0, 0, 0]) == [[0, 0, 0]]
    assert three_sum([1, 2]) == []
