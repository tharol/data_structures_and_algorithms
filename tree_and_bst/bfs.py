from collections import deque
class Node:

    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None


def bfs(node):
    
    result = []

    if node is None:
        return result

    queue = deque([node])
    
    while queue:
        
        n = queue.popleft()
        result.append(n.val)
        if n.left is not None:
            queue.append(n.left)
        if n.right is not None:
            queue.append(n.right)

    return result


if __name__ == '__main__':
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)

    print(bfs(root))

    #print(count_nodes(Node(10)))

    #print(count_nodes(None))