
def dfs(g,start,visited):


    stack = [start]

    while stack:

        start = stack.pop()

        if start in visited:
            continue

        visited.add(start)

        for neighbour in g[start]:
            stack.append(neighbour)
    return visited


def count_connected_components(n,edges):

    #create adjacency list
    
    graph = {i:[] for i in range(n)}

    for edge in edges:
        graph[edge[0]].append(edge[1])
        graph[edge[1]].append(edge[0])

    print(graph)
    #count the componenst
    count = 0
    visited = set()

    for start in range(0,n):
        
        if start not in visited:
            count = count+1
        
            #either bfs or dfs
            visited = dfs(graph,start,visited)
        
        


    return count

if __name__ == '__main__':

    n = 5
    edges = [[0,1], [1,2], [3,4]]

    print(count_connected_components(5,edges))