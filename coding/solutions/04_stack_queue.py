"""04: Stack & queue. list = stack (append/pop), deque = queue (append/popleft)."""

from collections import deque


def valid_parentheses(s):
    """Q: (), [], {} sahi order mein khule-band hain?
    Example: valid_parentheses("([]{})") -> True, valid_parentheses("(]") -> False
    """
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for c in s:
        if c in pairs:
            if not stack or stack.pop() != pairs[c]:
                return False
        else:
            stack.append(c)
    return not stack


class MinStack:
    """Stack jisme push, pop, top, get_min sab O(1)."""

    def __init__(self):
        """Q: Khaali MinStack banao."""
        self.stack = []          # (value, us waqt tak ka minimum)

    def push(self, val):
        """Q: val daalo."""
        current_min = min(val, self.stack[-1][1]) if self.stack else val
        self.stack.append((val, current_min))

    def pop(self):
        """Q: Upar wala nikalo aur lautao."""
        return self.stack.pop()[0]

    def top(self):
        """Q: Upar wala dekho (nikalo mat)."""
        return self.stack[-1][0]

    def get_min(self):
        """Q: Abhi ka minimum, O(1)."""
        return self.stack[-1][1]


class QueueWithStacks:
    """Do stacks se FIFO queue. Amortized O(1)."""

    def __init__(self):
        """Q: Khaali queue."""
        self.inbox, self.outbox = [], []

    def push(self, x):
        """Q: Peeche daalo."""
        self.inbox.append(x)

    def pop(self):
        """Q: Aage wala nikalo aur lautao."""
        self.peek()
        return self.outbox.pop()

    def peek(self):
        """Q: Aage wala dekho."""
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())
        return self.outbox[-1]

    def empty(self):
        """Q: Khaali hai?"""
        return not self.inbox and not self.outbox


def daily_temperatures(temps):
    """Q: Har din ke liye kitne din baad garam din aayega (nahi to 0). Monotonic stack.
    Example: daily_temperatures([73,74,75,71,69,72,76,73]) -> [1,1,4,2,1,1,0,0]
    """
    result = [0] * len(temps)
    stack = []                       # un dino ke index jinka jawab abhi nahi mila
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            result[j] = i - j
        stack.append(i)
    return result


def eval_rpn(tokens):
    """Q: Reverse Polish notation evaluate karo (+ - * /, division 0 ki taraf truncate).
    Example: eval_rpn(["2", "1", "+", "3", "*"]) -> 9
    """
    stack = []
    for tok in tokens:
        if tok in "+-*/" and len(tok) == 1:
            b, a = stack.pop(), stack.pop()
            if tok == "+":
                stack.append(a + b)
            elif tok == "-":
                stack.append(a - b)
            elif tok == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))      # // floor karta hai, yahan truncate chahiye
        else:
            stack.append(int(tok))
    return stack[0]


def recent_counter(pings, window=3000):
    """Q: Har ping time t ke liye, [t-window, t] mein kitne pings aaye (pings increasing hain).
    Example: recent_counter([1, 100, 3001, 3002]) -> [1, 2, 3, 3]
    """
    q = deque()
    out = []
    for t in pings:
        q.append(t)
        while q[0] < t - window:
            q.popleft()
        out.append(len(q))
    return out


# ------------------------------ tests ------------------------------
def test_valid_parentheses():
    assert valid_parentheses("([]{})")
    assert not valid_parentheses("(]")
    assert not valid_parentheses("((")
    assert not valid_parentheses(")")
    assert valid_parentheses("")

def test_min_stack():
    s = MinStack()
    s.push(-2); s.push(0); s.push(-3)
    assert s.get_min() == -3
    assert s.pop() == -3
    assert s.top() == 0 and s.get_min() == -2

def test_queue_with_stacks():
    q = QueueWithStacks()
    q.push(1); q.push(2)
    assert q.peek() == 1 and q.pop() == 1
    q.push(3)
    assert q.pop() == 2 and q.pop() == 3 and q.empty()

def test_daily_temperatures():
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 20, 10]) == [0, 0, 0]

def test_eval_rpn():
    assert eval_rpn(["2", "1", "+", "3", "*"]) == 9
    assert eval_rpn(["4", "13", "5", "/", "+"]) == 6
    assert eval_rpn(["6", "-4", "/"]) == -1

def test_recent_counter():
    assert recent_counter([1, 100, 3001, 3002]) == [1, 2, 3, 3]
