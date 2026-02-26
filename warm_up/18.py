from collections import defaultdict

n, m = map(int, input().split())

ribs = [list(map(int, input().split())) for _ in range(m)]

graph = defaultdict(set)

for item in ribs:
    graph[item[0]].add(item[1])
    graph[item[1]].add(item[0])

def dfs(graph, start_node):
    visited = set()

    stack = [start_node]

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            unvisited_neighbors = set(graph[node]) - visited
            stack.extend(unvisited_neighbors)

    print(len(visited))
    print(*sorted(list(visited)))

dfs(graph, 1)




