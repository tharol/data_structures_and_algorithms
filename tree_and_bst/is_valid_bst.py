class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def is_valid_bst(node, low=float('-inf'), high=float('inf')):
    if node is None:
        return True

    if not (low < node.val < high):          # out of the allowed range
        return False

    if not is_valid_bst(node.left, low, node.val):    # left values must be smaller
        return False

    if not is_valid_bst(node.right, node.val, high):  # right values must be larger
        return False

    return True


if __name__ == '__main__':
    # valid tree
    root = Node(4)
    root.left = Node(2)
    root.right = Node(5)
    root.left.left = Node(1)
    print(is_valid_bst(root))    # True

    # invalid: 3 is on the left of 2
    bad = Node(4)
    bad.left = Node(2)
    bad.left.left = Node(3)
    print(is_valid_bst(bad))     # False

    # invalid: 6 is in the left subtree of 5
    bad2 = Node(5)
    bad2.left = Node(3)
    bad2.right = Node(8)
    bad2.left.right = Node(6)
    print(is_valid_bst(bad2))    # False

    print(is_valid_bst(None))    # True