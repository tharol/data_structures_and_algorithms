from collections import deque

def dfs(g,start):
    
    if not g:
        return None

    
    visited = set()
    stack = [start]
    result = []

    while stack:
        start = stack.pop()
        if start in visited:
            continue
        visited.add(start)
        result.append(start)

        for node in g[start]:
            stack.append(node)

    return result



def bfs(g,start):
    if not g:
        return None

    queue = deque([start])
    visited = {start}
    result = []

    while queue:
        start = queue.popleft()
        result.append(start)

        for node in g[start]:
            if node not in visited:
                visited.add(node)
                queue.append(node)
            else:
                continue
        

    return result
if __name__ == '__main__':
    graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2, 4],
    4: [3, 5],
    5: [4],
    }

    print(dfs(graph,0)) 
    print(bfs(graph,0))