
class Node:

    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None


def dfs(node):
    
    result = []

    if node is None:
        return result

    stack = [node]
    
    while stack:
        
        n = stack.pop()
        result.append(n.val)
        if n.right is not None:
            stack.append(n.right)
        if n.left is not None:
            stack.append(n.left)

    return result


if __name__ == '__main__':
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)

    print(dfs(root))

    #print(count_nodes(Node(10)))

    #print(count_nodes(None))