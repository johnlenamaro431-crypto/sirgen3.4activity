# Assessment 3.6: DFS Methods in Tree
# Binary tree built from the name JONHLEN AMARO
# Methods: Preorder, Inorder, Postorder


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# Tree structure (letters of JONHLEN AMARO placed level by level):
#
#                    J
#              /           \
#            O               N
#          /   \           /   \
#        H       L       E       N
#       / \     / \     /
#      A   M   A   R   O

root = Node("J")
root.left = Node("O")
root.right = Node("N")

root.left.left = Node("H")
root.left.right = Node("L")
root.right.left = Node("E")
root.right.right = Node("N")

root.left.left.left = Node("A")
root.left.left.right = Node("M")
root.left.right.left = Node("A")
root.left.right.right = Node("R")
root.right.left.left = Node("O")


def preorder(node, result=None):
    """Preorder DFS: Root -> Left -> Right."""
    if result is None:
        result = []
    if node is not None:
        result.append(node.value)       # visit root
        preorder(node.left, result)     # go left
        preorder(node.right, result)    # go right
    return result


def inorder(node, result=None):
    """Inorder DFS: Left -> Root -> Right."""
    if result is None:
        result = []
    if node is not None:
        inorder(node.left, result)      # go left
        result.append(node.value)       # visit root
        inorder(node.right, result)     # go right
    return result


def postorder(node, result=None):
    """Postorder DFS: Left -> Right -> Root."""
    if result is None:
        result = []
    if node is not None:
        postorder(node.left, result)    # go left
        postorder(node.right, result)   # go right
        result.append(node.value)       # visit root
    return result


if __name__ == "__main__":
    print("JONHLEN AMARO BINARY TREE - DFS METHODS")
    print("Preorder  (Root, Left, Right):", " -> ".join(preorder(root)))
    print("Inorder   (Left, Root, Right):", " -> ".join(inorder(root)))
    print("Postorder (Left, Right, Root):", " -> ".join(postorder(root)))
