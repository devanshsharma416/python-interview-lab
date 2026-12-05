"""05: Linked list. Pointers ka khel: dummy node, slow/fast pointers, reverse."""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def from_list(values):
    """Helper: [1,2,3] -> 1->2->3"""
    dummy = ListNode()
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(head):
    """Helper: 1->2->3 -> [1,2,3]"""
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def reverse_list(head):
    """Q: Linked list ulti karo, naya head lautao. (Iterative, O(1) space)
    Example: 1->2->3 -> 3->2->1
    """
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next
    return prev


def has_cycle(head):
    """Q: List mein cycle hai? (Floyd's tortoise & hare: slow 1 step, fast 2 step)
    """
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False


def merge_two_sorted(a, b):
    """Q: Do sorted lists ko ek sorted list mein merge karo.
    Example: 1->2->4 + 1->3->4 -> 1->1->2->3->4->4
    """
    dummy = tail = ListNode()        # dummy node: edge cases khatam
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next


def middle_node(head):
    """Q: Beech ka node (even length pe doosra middle).
    Example: 1->2->3->4->5 -> node 3;  1->2->3->4 -> node 3
    """
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    return slow


def remove_nth_from_end(head, n):
    """Q: End se n-th node hatao, head lautao. (One pass: fast ko n aage bhejo)
    Example: 1->2->3->4->5, n=2 -> 1->2->3->5
    """
    dummy = ListNode(0, head)
    fast = slow = dummy
    for _ in range(n + 1):
        fast = fast.next
    while fast:
        fast, slow = fast.next, slow.next
    slow.next = slow.next.next
    return dummy.next


def is_palindrome_list(head):
    """Q: Linked list palindrome hai?
    Example: 1->2->2->1 -> True
    """
    # Simple O(n) space version; O(1) space: middle dhundho, second half reverse, compare
    vals = to_list(head)
    return vals == vals[::-1]


# ------------------------------ tests ------------------------------
def test_reverse_list():
    assert to_list(reverse_list(from_list([1, 2, 3, 4]))) == [4, 3, 2, 1]
    assert reverse_list(None) is None

def test_has_cycle():
    head = from_list([1, 2, 3, 4])
    assert not has_cycle(head)
    head.next.next.next.next = head.next      # 4 -> 2 cycle
    assert has_cycle(head)
    assert not has_cycle(None)

def test_merge_two_sorted():
    assert to_list(merge_two_sorted(from_list([1, 2, 4]), from_list([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert to_list(merge_two_sorted(None, from_list([0]))) == [0]

def test_middle_node():
    assert middle_node(from_list([1, 2, 3, 4, 5])).val == 3
    assert middle_node(from_list([1, 2, 3, 4])).val == 3

def test_remove_nth_from_end():
    assert to_list(remove_nth_from_end(from_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert to_list(remove_nth_from_end(from_list([1]), 1)) == []

def test_is_palindrome_list():
    assert is_palindrome_list(from_list([1, 2, 2, 1]))
    assert not is_palindrome_list(from_list([1, 2]))
