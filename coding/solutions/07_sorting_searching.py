"""07: Sorting & searching. Binary search ke variants + sorting algorithms khud likhna."""

import heapq


def binary_search(nums, target):
    """Q: Sorted list mein target ka index, nahi to -1. O(log n).
    Example: binary_search([-1, 0, 3, 5, 9, 12], 9) -> 4
    """
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def first_occurrence(nums, target):
    """Q: Sorted list (duplicates ke saath) mein target ki PEHLI position, nahi to -1.
    Example: first_occurrence([1, 2, 2, 2, 3], 2) -> 1
    """
    lo, hi = 0, len(nums)
    while lo < hi:                       # lower bound pattern
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo if lo < len(nums) and nums[lo] == target else -1


def search_rotated(nums, target):
    """Q: Rotated sorted array (unique values) mein target ka index. O(log n).
    Example: search_rotated([4, 5, 6, 7, 0, 1, 2], 0) -> 4
    """
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:                    # left half sorted hai
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:                                        # right half sorted hai
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


def sqrt_int(x):
    """Q: floor(sqrt(x)) bina math.sqrt ke ("answer pe binary search").
    Example: sqrt_int(8) -> 2
    """
    lo, hi = 0, x
    while lo <= hi:
        mid = (lo + hi) // 2
        if mid * mid <= x:
            lo = mid + 1
        else:
            hi = mid - 1
    return hi


def merge_sorted_arrays(a, b):
    """Q: Do sorted lists merge karke nayi sorted list (sorted() mat use karo).
    Example: merge_sorted_arrays([1, 3, 5], [2, 4]) -> [1, 2, 3, 4, 5]
    """
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    return out + a[i:] + b[j:]


def merge_sort(nums):
    """Q: Merge sort khud likho (naya list lautao). O(n log n), stable.
    Example: merge_sort([5, 2, 4, 1]) -> [1, 2, 4, 5]
    """
    if len(nums) <= 1:
        return nums[:]
    mid = len(nums) // 2
    return merge_sorted_arrays(merge_sort(nums[:mid]), merge_sort(nums[mid:]))


def quick_sort(nums):
    """Q: Quick sort (simple, naya list). Average O(n log n), worst O(n^2).
    Example: quick_sort([3, 6, 1, 8, 2]) -> [1, 2, 3, 6, 8]
    """
    if len(nums) <= 1:
        return nums[:]
    pivot = nums[len(nums) // 2]
    return (quick_sort([x for x in nums if x < pivot])
            + [x for x in nums if x == pivot]
            + quick_sort([x for x in nums if x > pivot]))


def merge_intervals(intervals):
    """Q: Overlapping intervals merge karo.
    Example: merge_intervals([[1,3],[2,6],[8,10],[15,18]]) -> [[1,6],[8,10],[15,18]]
    """
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result


def kth_largest(nums, k):
    """Q: k-th largest element. O(n log k) min-heap of size k.
    Example: kth_largest([3, 2, 1, 5, 6, 4], 2) -> 5
    """
    heap = []
    for n in nums:
        heapq.heappush(heap, n)
        if len(heap) > k:
            heapq.heappop(heap)          # sabse chhota bahar; top-k bache
    return heap[0]


def sort_by_frequency(s):
    """Q: Characters ko frequency desc se sort karo; same frequency pe alphabetical.
    Example: sort_by_frequency("tree") -> "eert"
    """
    from collections import Counter
    counts = Counter(s)
    return "".join(c * n for c, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))


# ------------------------------ tests ------------------------------
def test_binary_search():
    assert binary_search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert binary_search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert binary_search([], 1) == -1

def test_first_occurrence():
    assert first_occurrence([1, 2, 2, 2, 3], 2) == 1
    assert first_occurrence([1, 2, 3], 4) == -1

def test_search_rotated():
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert search_rotated([1], 1) == 0

def test_sqrt_int():
    assert [sqrt_int(x) for x in (0, 1, 4, 8, 99, 100)] == [0, 1, 2, 2, 9, 10]

def test_merge_sorted_arrays():
    assert merge_sorted_arrays([1, 3, 5], [2, 4]) == [1, 2, 3, 4, 5]
    assert merge_sorted_arrays([], [1]) == [1]

def test_merge_sort():
    data = [5, 2, 4, 1, 3, 2]
    assert merge_sort(data) == [1, 2, 2, 3, 4, 5] and data == [5, 2, 4, 1, 3, 2]

def test_quick_sort():
    assert quick_sort([3, 6, 1, 8, 2, 3]) == [1, 2, 3, 3, 6, 8]
    assert quick_sort([]) == []

def test_merge_intervals():
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge_intervals([[5, 6], [1, 2]]) == [[1, 2], [5, 6]]

def test_kth_largest():
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4

def test_sort_by_frequency():
    assert sort_by_frequency("tree") == "eert"
    assert sort_by_frequency("cccaaa") == "aaaccc"
