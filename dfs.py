# 2. DFS Search (Depth First Search)
# Sample input:
#   Number of edges: 5
#   Edges: A B, A C, B D, C D, D E   (one edge per line)
#   Start node: A


def build_graph(edges):
    graph = {}
    for edge in edges:
        a = edge[0]
        b = edge[1]
        if a not in graph:
            graph[a] = []
        if b not in graph:
            graph[b] = []
        graph[a].append(b)
        graph[b].append(a)
    return graph


def dfs(graph, node, visited):
    visited.append(node)
    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)


count = int(input("Number of edges: "))
edges = [input("Enter edge (e.g. A B): ").split() for _ in range(count)]
graph = build_graph(edges)
start = input("Start node: ")

if start in graph:
    visited = []
    dfs(graph, start, visited)
    print("DFS order:", visited)
else:
    print("Start node is not in the graph")
