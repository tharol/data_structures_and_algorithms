
class Node:

    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None


def has_path_sum(node,target):
    
    if node is None:
        return False

    stack = [(node,target)]

    while stack:
        
        n , remaining = stack.pop()
       
        if n.left is None and n.right is None:
            if n.val == remaining:
                return True

        if n.right is not None:
            stack.append((n.right,remaining - n.val))
        if n.left is not None:
            stack.append((n.left,remaining - n.val))
       

    return False


if __name__ == '__main__':
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)

    print(has_path_sum(root,8))

    #print(count_nodes(Node(10)))

    #print(count_nodes(None))