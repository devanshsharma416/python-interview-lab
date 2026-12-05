"""PRACTICE FILE: har `raise NotImplementedError` ki jagah apna code likh.

Test:      python3 run.py practice 08
Solution:  coding/solutions/08_trees_graphs.py   (pehle khud try kar!)
"""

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
        for side in ('left', 'right'):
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
    raise NotImplementedError

def inorder(root):
    """Q: Inorder traversal (left, root, right) ITERATIVELY (stack se).
    Example: [1, None, 2, 3] -> [1, 3, 2]
    """
    raise NotImplementedError

def level_order(root):
    """Q: Level by level values (BFS).
    Example: [3, 9, 20, None, None, 15, 7] -> [[3], [9, 20], [15, 7]]
    """
    raise NotImplementedError

def is_valid_bst(root):
    """Q: Valid binary search tree hai? (har node apni allowed range mein)
    Example: [2, 1, 3] -> True, [5, 1, 4, None, None, 3, 6] -> False
    """
    raise NotImplementedError

def invert_tree(root):
    """Q: Tree ko mirror karo (left-right swap), root lautao.
    """
    raise NotImplementedError

def lowest_common_ancestor_bst(root, p, q):
    """Q: BST mein p aur q (values) ka lowest common ancestor ki value.
    Example: [6,2,8,0,4,7,9], p=2, q=8 -> 6
    """
    raise NotImplementedError

def num_islands(grid):
    """Q: "1" = land, "0" = paani. Kitne islands (4-direction connected)? Grid modify kar sakte ho.
    Example: [["1","1","0"],["0","1","0"],["0","0","1"]] -> 2
    """
    raise NotImplementedError

def shortest_path(edges, start, end):
    """Q: Undirected unweighted graph mein start se end tak shortest path ki length (edges), na ho to -1.
    Example: shortest_path([(1,2),(2,3),(1,4),(4,3)], 1, 3) -> 2
    """
    raise NotImplementedError

def can_finish(num_courses, prerequisites):
    """Q: Courses (a, b) = a se pehle b. Sab courses complete ho sakte hain? (cycle detection, topological sort)
    Example: can_finish(2, [(1, 0)]) -> True, can_finish(2, [(1, 0), (0, 1)]) -> False
    """
    raise NotImplementedError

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
    assert not is_valid_bst(build_tree([5, 4, 6, None, None, 3, 7]))

def test_invert_tree():
    assert level_order(invert_tree(build_tree([4, 2, 7, 1, 3, 6, 9]))) == [[4], [7, 2], [9, 6, 3, 1]]

def test_lowest_common_ancestor_bst():
    root = build_tree([6, 2, 8, 0, 4, 7, 9])
    assert lowest_common_ancestor_bst(root, 2, 8) == 6
    assert lowest_common_ancestor_bst(root, 2, 4) == 2

def test_num_islands():
    grid = [['1', '1', '0'], ['0', '1', '0'], ['0', '0', '1']]
    assert num_islands(grid) == 2
    assert num_islands([['0']]) == 0

def test_shortest_path():
    assert shortest_path([(1, 2), (2, 3), (1, 4), (4, 3)], 1, 3) == 2
    assert shortest_path([(1, 2), (3, 4)], 1, 4) == -1
    assert shortest_path([], 1, 1) == 0

def test_can_finish():
    assert can_finish(2, [(1, 0)])
    assert not can_finish(2, [(1, 0), (0, 1)])
