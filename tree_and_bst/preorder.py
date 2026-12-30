
class Node:

    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None


def preorder(node):

    if node is None:
        return 
    
    print(node.val)
    preorder(node.left)
    preorder(node.right)
 


if __name__ == '__main__':
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)

    preorder(root)

    preorder(Node(10)) 

    preorder(None)