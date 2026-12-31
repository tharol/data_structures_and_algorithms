from collections import deque

def shortest_path(g,start,target):

    visited = {start}
    queue = deque([(start,0)])
    result = []

    while queue:
        start,dist = queue.popleft()
        result.append(start)
        if start == target:
            return dist

        
        for n in g[start]:
            if n not in visited:
                queue.append((n,dist+1))
                visited.add(n)
            else:
                continue
    return None

if __name__ == '__main__':
    graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2, 4],
    4: [3, 5],
    5: [4],
    6: [],
}

    print(shortest_path(graph,0,3))
    print(shortest_path(graph, 0, 5))
    print(shortest_path(graph, 0, 0))