
class Node:

    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None


def insert_in_bst(node,value):
   
    if node is None:
        return Node(value)
    
    if value > node.val:
        if node.right is not None:
            insert_in_bst(node.right,value)
        else:
            node.right = Node(value)
    else:
        if node.left is not None:
            insert_in_bst(node.left,value)
        else:
            node.left = Node(value)

    return node
 


if __name__ == '__main__':
    root = Node(4)
    root.left = Node(2)
    root.right = Node(5)
    root.left.left = Node(1)
    

    print(insert_in_bst(root,3).val)