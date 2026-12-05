"""PRACTICE FILE: har `raise NotImplementedError` ki jagah apna code likh.

Test:      python3 run.py practice 01
Solution:  coding/solutions/01_arrays_hashing.py   (pehle khud try kar!)
"""

from collections import Counter, defaultdict
import heapq

def two_sum(nums, target):
    """Q: nums mein do numbers ke INDEX lautao jinka sum target ho (exactly ek jawab hai).
    Example: two_sum([2, 7, 11, 15], 9) -> [0, 1]
    """
    raise NotImplementedError

def contains_duplicate(nums):
    """Q: Koi value do baar aati hai to True.
    Example: contains_duplicate([1, 2, 3, 1]) -> True
    """
    raise NotImplementedError

def is_anagram(s, t):
    """Q: Kya t, s ke letters ko rearrange karke bana hai?
    Example: is_anagram("listen", "silent") -> True
    """
    raise NotImplementedError

def group_anagrams(words):
    """Q: Anagrams ko groups mein rakho. Group ke andar input order, groups pehli occurrence ke order mein.
    Example: group_anagrams(["eat","tea","tan","ate","nat","bat"])
             -> [["eat","tea","ate"], ["tan","nat"], ["bat"]]
    """
    raise NotImplementedError

def top_k_frequent(nums, k):
    """Q: Sabse zyada baar aane wale k elements (frequency desc; tie pe chhota number pehle).
    Example: top_k_frequent([1,1,1,2,2,3], 2) -> [1, 2]
    """
    raise NotImplementedError

def product_except_self(nums):
    """Q: Har index pe baaki sab ka product, BINA division ke, O(n).
    Example: product_except_self([1, 2, 3, 4]) -> [24, 12, 8, 6]
    """
    raise NotImplementedError

def longest_consecutive(nums):
    """Q: Lagataar numbers ki sabse lambi sequence ki length (unsorted input, O(n) chahiye).
    Example: longest_consecutive([100, 4, 200, 1, 3, 2]) -> 4   (1,2,3,4)
    """
    raise NotImplementedError

def missing_number(nums):
    """Q: 0..n mein se ek number gayab hai, dhundho.
    Example: missing_number([3, 0, 1]) -> 2
    """
    raise NotImplementedError

def find_duplicates(nums):
    """Q: Jo values ek se zyada baar aati hain, unki sorted list.
    Example: find_duplicates([4, 3, 2, 7, 8, 2, 3, 1]) -> [2, 3]
    """
    raise NotImplementedError

def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]

def test_contains_duplicate():
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3]) is False
    assert contains_duplicate([]) is False

def test_is_anagram():
    assert is_anagram('listen', 'silent')
    assert not is_anagram('rat', 'car')
    assert not is_anagram('aab', 'ab')

def test_group_anagrams():
    assert group_anagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']) == [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
    assert group_anagrams(['']) == [['']]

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
