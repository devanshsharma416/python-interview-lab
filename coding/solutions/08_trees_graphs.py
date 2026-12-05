"""08: Trees & graphs. DFS (recursion/stack) aur BFS (deque)."""

from collections import defaultdict, deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values):
    """Helper: level-order list se tree. None = khaali. [1, 2, 3, None, 4]"""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = TreeNode(values[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root


def max_depth(root):
    """Q: Tree ki maximum depth (root se sabse door leaf tak nodes).
    Example: [3, 9, 20, None, None, 15, 7] -> 3
    """
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def inorder(root):
    """Q: Inorder traversal (left, root, right) ITERATIVELY (stack se).
    Example: [1, None, 2, 3] -> [1, 3, 2]
    """
    out, stack, node = [], [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        out.append(node.val)
        node = node.right
    return out


def level_order(root):
    """Q: Level by level values (BFS).
    Example: [3, 9, 20, None, None, 15, 7] -> [[3], [9, 20], [15, 7]]
    """
    if not root:
        return []
    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):          # sirf is level ke nodes
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result


def is_valid_bst(root):
    """Q: Valid binary search tree hai? (har node apni allowed range mein)
    Example: [2, 1, 3] -> True, [5, 1, 4, None, None, 3, 6] -> False
    """
    def check(node, low, high):
        if not node:
            return True
        if not (low < node.val < high):
            return False
        return check(node.left, low, node.val) and check(node.right, node.val, high)

    return check(root, float("-inf"), float("inf"))


def invert_tree(root):
    """Q: Tree ko mirror karo (left-right swap), root lautao.
    """
    if root:
        root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


def lowest_common_ancestor_bst(root, p, q):
    """Q: BST mein p aur q (values) ka lowest common ancestor ki value.
    Example: [6,2,8,0,4,7,9], p=2, q=8 -> 6
    """
    node = root
    while node:
        if p < node.val and q < node.val:
            node = node.left
        elif p > node.val and q > node.val:
            node = node.right
        else:
            return node.val


def num_islands(grid):
    """Q: "1" = land, "0" = paani. Kitne islands (4-direction connected)? Grid modify kar sakte ho.
    Example: [["1","1","0"],["0","1","0"],["0","0","1"]] -> 2
    """
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])

    def sink(r, c):                          # DFS: poora island "0" kar do
        if 0 <= r < rows and 0 <= c < cols and grid[r][c] == "1":
            grid[r][c] = "0"
            sink(r + 1, c); sink(r - 1, c); sink(r, c + 1); sink(r, c - 1)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                sink(r, c)
    return count


def shortest_path(edges, start, end):
    """Q: Undirected unweighted graph mein start se end tak shortest path ki length (edges), na ho to -1.
    Example: shortest_path([(1,2),(2,3),(1,4),(4,3)], 1, 3) -> 2
    """
    graph = defaultdict(list)
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    queue, seen = deque([(start, 0)]), {start}
    while queue:
        node, dist = queue.popleft()
        if node == end:
            return dist
        for nxt in graph[node]:
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, dist + 1))
    return -1


def can_finish(num_courses, prerequisites):
    """Q: Courses (a, b) = a se pehle b. Sab courses complete ho sakte hain? (cycle detection, topological sort)
    Example: can_finish(2, [(1, 0)]) -> True, can_finish(2, [(1, 0), (0, 1)]) -> False
    """
    indegree = [0] * num_courses
    graph = defaultdict(list)
    for course, pre in prerequisites:
        graph[pre].append(course)
        indegree[course] += 1
    queue = deque(i for i in range(num_courses) if indegree[i] == 0)
    done = 0
    while queue:
        node = queue.popleft()
        done += 1
        for nxt in graph[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return done == num_courses


# ------------------------------ tests ------------------------------
def test_max_depth():
    assert max_depth(build_tree([3, 9, 20, None, None, 15, 7])) == 3
    assert max_depth(None) == 0

def test_inorder():
    assert inorder(build_tree([1, None, 2, 3])) == [1, 3, 2]
    assert inorder(build_tree([4, 2, 6, 1, 3, 5, 7])) == [1, 2, 3, 4, 5, 6, 7]

def test_level_order():
    assert level_order(build_tree([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]
    assert level_order(None) == []

def test_is_valid_bst():
    assert is_valid_bst(build_tree([2, 1, 3]))
    assert not is_valid_bst(build_tree([5, 1, 4, None, None, 3, 6]))
    assert not is_valid_bst(build_tree([5, 4, 6, None, None, 3, 7]))   # 3 right subtree mein, 5 se chhota

def test_invert_tree():
    assert level_order(invert_tree(build_tree([4, 2, 7, 1, 3, 6, 9]))) == [[4], [7, 2], [9, 6, 3, 1]]

def test_lowest_common_ancestor_bst():
    root = build_tree([6, 2, 8, 0, 4, 7, 9])
    assert lowest_common_ancestor_bst(root, 2, 8) == 6
    assert lowest_common_ancestor_bst(root, 2, 4) == 2

def test_num_islands():
    grid = [["1", "1", "0"], ["0", "1", "0"], ["0", "0", "1"]]
    assert num_islands(grid) == 2
    assert num_islands([["0"]]) == 0

def test_shortest_path():
    assert shortest_path([(1, 2), (2, 3), (1, 4), (4, 3)], 1, 3) == 2
    assert shortest_path([(1, 2), (3, 4)], 1, 4) == -1
    assert shortest_path([], 1, 1) == 0

def test_can_finish():
    assert can_finish(2, [(1, 0)])
    assert not can_finish(2, [(1, 0), (0, 1)])
