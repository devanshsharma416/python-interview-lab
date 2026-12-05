"""06: Recursion, dynamic programming, backtracking."""

from functools import lru_cache


def fib(n):
    """Q: n-th Fibonacci (fib(0)=0, fib(1)=1), O(n) time, O(1) space.
    Example: fib(10) -> 55
    """
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def climb_stairs(n):
    """Q: 1 ya 2 step leke n seedhiyan chadhne ke kitne tareeke?
    Example: climb_stairs(5) -> 8
    """
    # ways(n) = ways(n-1) + ways(n-2): Fibonacci hi hai
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b if n > 0 else 1


def coin_change(coins, amount):
    """Q: amount banane ke liye minimum coins (infinite supply). Na ban sake to -1.
    Example: coin_change([1, 2, 5], 11) -> 3   (5+5+1)
    """
    # Bottom-up DP: dp[x] = x banane ke min coins
    dp = [0] + [float("inf")] * amount
    for x in range(1, amount + 1):
        for c in coins:
            if c <= x:
                dp[x] = min(dp[x], dp[x - c] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1


def max_subarray(nums):
    """Q: Lagataar subarray ka maximum sum (Kadane's algorithm).
    Example: max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) -> 6
    """
    best = current = nums[0]
    for n in nums[1:]:
        current = max(n, current + n)     # naya shuru karo ya purane mein jodo
        best = max(best, current)
    return best


def house_robber(nums):
    """Q: Lagataar do ghar nahi loot sakte. Max kitna?
    Example: house_robber([2, 7, 9, 3, 1]) -> 12
    """
    prev, curr = 0, 0
    for n in nums:
        prev, curr = curr, max(curr, prev + n)
    return curr


def longest_common_subsequence(a, b):
    """Q: Do strings ke longest common subsequence ki length (top-down memo).
    Example: longest_common_subsequence("abcde", "ace") -> 3
    """
    @lru_cache(maxsize=None)
    def solve(i, j):
        if i == len(a) or j == len(b):
            return 0
        if a[i] == b[j]:
            return 1 + solve(i + 1, j + 1)
        return max(solve(i + 1, j), solve(i, j + 1))

    return solve(0, 0)


def subsets(nums):
    """Q: Saare subsets (power set). Output order: neeche test jaisa (backtracking).
    Example: subsets([1, 2]) -> [[], [1], [1, 2], [2]]
    """
    result = []

    def backtrack(start, path):
        result.append(path[:])            # copy! warna baad mein badal jaayega
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()                    # undo (backtrack)

    backtrack(0, [])
    return result


def permutations(nums):
    """Q: Saare permutations.
    Example: permutations([1, 2, 3]) -> 6 lists
    """
    result = []

    def backtrack(path, remaining):
        if not remaining:
            result.append(path)
            return
        for i in range(len(remaining)):
            backtrack(path + [remaining[i]], remaining[:i] + remaining[i + 1:])

    backtrack([], nums)
    return result


def flatten(nested):
    """Q: Kitni bhi depth ki nested list flat karo (recursion).
    Example: flatten([1, [2, [3, [4]], 5]]) -> [1, 2, 3, 4, 5]
    """
    out = []
    for item in nested:
        if isinstance(item, list):
            out.extend(flatten(item))
        else:
            out.append(item)
    return out


def power(x, n):
    """Q: x^n, O(log n) (fast exponentiation). n negative bhi ho sakta hai.
    Example: power(2, 10) -> 1024
    """
    if n < 0:
        return 1 / power(x, -n)
    if n == 0:
        return 1
    half = power(x, n // 2)
    return half * half * (x if n % 2 else 1)


# ------------------------------ tests ------------------------------
def test_fib():
    assert [fib(i) for i in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
    assert fib(90) == 2880067194370816120

def test_climb_stairs():
    assert climb_stairs(1) == 1 and climb_stairs(2) == 2 and climb_stairs(5) == 8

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
    assert longest_common_subsequence("abcde", "ace") == 3
    assert longest_common_subsequence("abc", "def") == 0

def test_subsets():
    assert subsets([1, 2]) == [[], [1], [1, 2], [2]]
    assert len(subsets([1, 2, 3])) == 8

def test_permutations():
    assert sorted(permutations([1, 2, 3])) == [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]

def test_flatten():
    assert flatten([1, [2, [3, [4]], 5]]) == [1, 2, 3, 4, 5]
    assert flatten([]) == []

def test_power():
    assert power(2, 10) == 1024 and power(3, 0) == 1 and power(2, -2) == 0.25
