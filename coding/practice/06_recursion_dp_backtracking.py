"""PRACTICE FILE: har `raise NotImplementedError` ki jagah apna code likh.

Test:      python3 run.py practice 06
Solution:  coding/solutions/06_recursion_dp_backtracking.py   (pehle khud try kar!)
"""

from functools import lru_cache

def fib(n):
    """Q: n-th Fibonacci (fib(0)=0, fib(1)=1), O(n) time, O(1) space.
    Example: fib(10) -> 55
    """
    raise NotImplementedError

def climb_stairs(n):
    """Q: 1 ya 2 step leke n seedhiyan chadhne ke kitne tareeke?
    Example: climb_stairs(5) -> 8
    """
    raise NotImplementedError

def coin_change(coins, amount):
    """Q: amount banane ke liye minimum coins (infinite supply). Na ban sake to -1.
    Example: coin_change([1, 2, 5], 11) -> 3   (5+5+1)
    """
    raise NotImplementedError

def max_subarray(nums):
    """Q: Lagataar subarray ka maximum sum (Kadane's algorithm).
    Example: max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) -> 6
    """
    raise NotImplementedError

def house_robber(nums):
    """Q: Lagataar do ghar nahi loot sakte. Max kitna?
    Example: house_robber([2, 7, 9, 3, 1]) -> 12
    """
    raise NotImplementedError

def longest_common_subsequence(a, b):
    """Q: Do strings ke longest common subsequence ki length (top-down memo).
    Example: longest_common_subsequence("abcde", "ace") -> 3
    """
    raise NotImplementedError

def subsets(nums):
    """Q: Saare subsets (power set). Output order: neeche test jaisa (backtracking).
    Example: subsets([1, 2]) -> [[], [1], [1, 2], [2]]
    """
    raise NotImplementedError

def permutations(nums):
    """Q: Saare permutations.
    Example: permutations([1, 2, 3]) -> 6 lists
    """
    raise NotImplementedError

def flatten(nested):
    """Q: Kitni bhi depth ki nested list flat karo (recursion).
    Example: flatten([1, [2, [3, [4]], 5]]) -> [1, 2, 3, 4, 5]
    """
    raise NotImplementedError

def power(x, n):
    """Q: x^n, O(log n) (fast exponentiation). n negative bhi ho sakta hai.
    Example: power(2, 10) -> 1024
    """
    raise NotImplementedError

def test_fib():
    assert [fib(i) for i in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
    assert fib(90) == 2880067194370816120

def test_climb_stairs():
    assert climb_stairs(1) == 1 and climb_stairs(2) == 2 and (climb_stairs(5) == 8)

def test_coin_change():
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0

def test_max_subarray():
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray([-3, -1, -2]) == -1

def test_house_robber():
    assert house_robber([2, 7, 9, 3, 1]) == 12
    assert house_robber([]) == 0

def test_longest_common_subsequence():
    assert longest_common_subsequence('abcde', 'ace') == 3
    assert longest_common_subsequence('abc', 'def') == 0

def test_subsets():
    assert subsets([1, 2]) == [[], [1], [1, 2], [2]]
    assert len(subsets([1, 2, 3])) == 8

def test_permutations():
    assert sorted(permutations([1, 2, 3])) == [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]

def test_flatten():
    assert flatten([1, [2, [3, [4]], 5]]) == [1, 2, 3, 4, 5]
    assert flatten([]) == []

def test_power():
    assert power(2, 10) == 1024 and power(3, 0) == 1 and (power(2, -2) == 0.25)
