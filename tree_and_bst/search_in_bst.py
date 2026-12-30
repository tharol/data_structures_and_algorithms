
class Node:

    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None


def search_in_bst(node,target):
   
    if node is None:
        return False
    
    if node.val == target:
        return True
    else:
        if node.left is not None and target<node.val:
            return search_in_bst(node.left,target)
        elif node.right is not None and target>node.val:
            return search_in_bst(node.right,target)

    return False
 


if __name__ == '__main__':
    root = Node(4)
    root.left = Node(2)
    root.right = Node(5)
    root.left.left = Node(1)
    root.left.right = Node(3)

    print(search_in_bst(root,11))

    print(search_in_bst(Node(10),10))

    print(search_in_bst(None,0))