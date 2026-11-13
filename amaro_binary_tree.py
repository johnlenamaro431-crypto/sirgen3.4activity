# AMARO Binary Tree - BFS and DFS
from collections import deque

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

# Tree structure:
#          A
#        /   \
#       M     R
#      / \
#     A   O

root = Node("A")
root.left = Node("M")
root.right = Node("R")
root.left.left = Node("A")
root.left.right = Node("O")

def bfs(start):
    """Breadth-First Search: visit nodes level by level."""
    if start is None:
        return []
    result = []
    queue = deque([start])
    while queue:
        current = queue.popleft()
        result.append(current.value)
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)
    return result

def dfs_preorder(node, result=None):
    """Depth-First Search (preorder): Root, Left, Right."""
    if result is None:
        result = []
    if node is not None:
        result.append(node.value)
        dfs_preorder(node.left, result)
        dfs_preorder(node.right, result)
    return result

if __name__ == "__main__":
    print("AMARO BINARY TREE")
    print("BFS:", " -> ".join(bfs(root)))
    print("DFS (Preorder):", " -> ".join(dfs_preorder(root)))
