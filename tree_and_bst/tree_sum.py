
class Node:

    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None


def sum_nodes(node):
    
    if node is None:
        return 0

    left_sum = sum_nodes(node.left)
    right_sum = sum_nodes(node.right)
    return node.val+left_sum+right_sum
 


if __name__ == '__main__':
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)

    print(sum_nodes(root))

    #print(count_nodes(Node(10)))

    #print(count_nodes(None))