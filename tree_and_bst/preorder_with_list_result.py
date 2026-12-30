
class Node:

    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None


def preorder(node,result=None):
    
    if result is None:
        result = []

    if node is None:
        return result
    
    result.append(node.val)
    preorder(node.left,result)
    preorder(node.right,result)
    return result
 


if __name__ == '__main__':
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    
    res = preorder(root)
    print(res)

    print(preorder(Node(10)))

    print(preorder(None))