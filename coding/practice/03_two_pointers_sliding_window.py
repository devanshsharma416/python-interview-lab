"""PRACTICE FILE: har `raise NotImplementedError` ki jagah apna code likh.

Test:      python3 run.py practice 03
Solution:  coding/solutions/03_two_pointers_sliding_window.py   (pehle khud try kar!)
"""

from collections import defaultdict

def two_sum_sorted(nums, target):
    """Q: SORTED nums mein do numbers ke index (0-based) jinka sum target ho. O(1) extra space.
    Example: two_sum_sorted([2, 7, 11, 15], 9) -> [0, 1]
    """
    raise NotImplementedError

def remove_duplicates_sorted(nums):
    """Q: Sorted list se IN-PLACE duplicates hatao; unique count k lautao (nums[:k] unique hon).
    Example: nums=[1,1,2] -> return 2, nums[:2] == [1, 2]
    """
    raise NotImplementedError

def move_zeros(nums):
    """Q: Saare 0 ko end mein le jao IN-PLACE, baaki ka order same. Kuch return mat karo.
    Example: [0, 1, 0, 3, 12] -> [1, 3, 12, 0, 0]
    """
    raise NotImplementedError

def is_subsequence(s, t):
    """Q: Kya s, t ka subsequence hai (order same, beech mein gap allowed)?
    Example: is_subsequence("ace", "abcde") -> True
    """
    raise NotImplementedError

def max_profit(prices):
    """Q: Ek baar kharido, baad mein ek baar becho. Max profit (loss ho to 0).
    Example: max_profit([7, 1, 5, 3, 6, 4]) -> 5
    """
    raise NotImplementedError

def max_sum_subarray_k(nums, k):
    """Q: Size k ke subarray ka maximum sum (fixed sliding window).
    Example: max_sum_subarray_k([2, 1, 5, 1, 3, 2], 3) -> 9
    """
    raise NotImplementedError

def longest_unique_substring(s):
    """Q: Bina repeat characters wale sabse lambe substring ki length (variable sliding window).
    Example: longest_unique_substring("abcabcbb") -> 3
    """
    raise NotImplementedError

def longest_k_distinct(s, k):
    """Q: At most k distinct characters wale sabse lambe substring ki length.
    Example: longest_k_distinct("eceba", 2) -> 3   ("ece")
    """
    raise NotImplementedError

def max_area(heights):
    """Q: Container with most water: do lines chuno jo sabse zyada paani rakhein.
    Example: max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) -> 49
    """
    raise NotImplementedError

def three_sum(nums):
    """Q: Saare unique triplets jinka sum 0 ho (har triplet sorted, list bhi sorted).
    Example: three_sum([-1, 0, 1, 2, -1, -4]) -> [[-1, -1, 2], [-1, 0, 1]]
    """
    raise NotImplementedError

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
    assert is_subsequence('ace', 'abcde')
    assert not is_subsequence('aec', 'abcde')
    assert is_subsequence('', 'abc')

def test_max_profit():
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0

def test_max_sum_subarray_k():
    assert max_sum_subarray_k([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_sum_subarray_k([-1, -2, -3], 2) == -3

def test_longest_unique_substring():
    assert longest_unique_substring('abcabcbb') == 3
    assert longest_unique_substring('bbbbb') == 1
    assert longest_unique_substring('pwwkew') == 3
    assert longest_unique_substring('abba') == 2
    assert longest_unique_substring('') == 0

def test_longest_k_distinct():
    assert longest_k_distinct('eceba', 2) == 3
    assert longest_k_distinct('aa', 1) == 2

def test_max_area():
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1

def test_three_sum():
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 0, 0, 0]) == [[0, 0, 0]]
    assert three_sum([1, 2]) == []
