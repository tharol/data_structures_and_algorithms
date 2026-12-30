
class Node:

    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None


def height_of_tree(node):
    
    if node is None:
        return 0

    left_sum = 1+height_of_tree(node.left)
    right_sum = 1+height_of_tree(node.right)
    return left_sum if left_sum>right_sum else right_sum
 


if __name__ == '__main__':
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)

    print(height_of_tree(root))

    #print(count_nodes(Node(10)))

    #print(count_nodes(None))