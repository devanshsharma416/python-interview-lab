"""PRACTICE FILE: har `raise NotImplementedError` ki jagah apna code likh.

Test:      python3 run.py practice 04
Solution:  coding/solutions/04_stack_queue.py   (pehle khud try kar!)
"""

from collections import deque

def valid_parentheses(s):
    """Q: (), [], {} sahi order mein khule-band hain?
    Example: valid_parentheses("([]{})") -> True, valid_parentheses("(]") -> False
    """
    raise NotImplementedError

class MinStack:
    """Stack jisme push, pop, top, get_min sab O(1)."""

    def __init__(self):
        """Q: Khaali MinStack banao."""
        raise NotImplementedError

    def push(self, val):
        """Q: val daalo."""
        raise NotImplementedError

    def pop(self):
        """Q: Upar wala nikalo aur lautao."""
        raise NotImplementedError

    def top(self):
        """Q: Upar wala dekho (nikalo mat)."""
        raise NotImplementedError

    def get_min(self):
        """Q: Abhi ka minimum, O(1)."""
        raise NotImplementedError

class QueueWithStacks:
    """Do stacks se FIFO queue. Amortized O(1)."""

    def __init__(self):
        """Q: Khaali queue."""
        raise NotImplementedError

    def push(self, x):
        """Q: Peeche daalo."""
        raise NotImplementedError

    def pop(self):
        """Q: Aage wala nikalo aur lautao."""
        raise NotImplementedError

    def peek(self):
        """Q: Aage wala dekho."""
        raise NotImplementedError

    def empty(self):
        """Q: Khaali hai?"""
        raise NotImplementedError

def daily_temperatures(temps):
    """Q: Har din ke liye kitne din baad garam din aayega (nahi to 0). Monotonic stack.
    Example: daily_temperatures([73,74,75,71,69,72,76,73]) -> [1,1,4,2,1,1,0,0]
    """
    raise NotImplementedError

def eval_rpn(tokens):
    """Q: Reverse Polish notation evaluate karo (+ - * /, division 0 ki taraf truncate).
    Example: eval_rpn(["2", "1", "+", "3", "*"]) -> 9
    """
    raise NotImplementedError

def recent_counter(pings, window=3000):
    """Q: Har ping time t ke liye, [t-window, t] mein kitne pings aaye (pings increasing hain).
    Example: recent_counter([1, 100, 3001, 3002]) -> [1, 2, 3, 3]
    """
    raise NotImplementedError

def test_valid_parentheses():
    assert valid_parentheses('([]{})')
    assert not valid_parentheses('(]')
    assert not valid_parentheses('((')
    assert not valid_parentheses(')')
    assert valid_parentheses('')

def test_min_stack():
    s = MinStack()
    s.push(-2)
    s.push(0)
    s.push(-3)
    assert s.get_min() == -3
    assert s.pop() == -3
    assert s.top() == 0 and s.get_min() == -2

def test_queue_with_stacks():
    q = QueueWithStacks()
    q.push(1)
    q.push(2)
    assert q.peek() == 1 and q.pop() == 1
    q.push(3)
    assert q.pop() == 2 and q.pop() == 3 and q.empty()

def test_daily_temperatures():
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 20, 10]) == [0, 0, 0]

def test_eval_rpn():
    assert eval_rpn(['2', '1', '+', '3', '*']) == 9
    assert eval_rpn(['4', '13', '5', '/', '+']) == 6
    assert eval_rpn(['6', '-4', '/']) == -1

def test_recent_counter():
    assert recent_counter([1, 100, 3001, 3002]) == [1, 2, 3, 3]
