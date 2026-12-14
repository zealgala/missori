# 3. DFID Search (Depth First Iterative Deepening)
# Sample input:
#   Number of edges: 5
#   Edges: A B, A C, B D, C D, D E   (one edge per line)
#   Start node: A
#   Goal node: E
#   Maximum depth: 5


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


def depth_limited(graph, node, goal, limit, path):
    path.append(node)
    if node == goal:
        return True
    if limit > 0:
        for neighbour in graph[node]:
            if neighbour not in path:
                if depth_limited(graph, neighbour, goal, limit - 1, path):
                    return True
    path.pop()
    return False


def dfid(graph, start, goal, max_depth):
    for depth in range(max_depth + 1):
        print("Searching with depth limit", depth)
        path = []
        if depth_limited(graph, start, goal, depth, path):
            return path
    return None


count = int(input("Number of edges: "))
edges = [input("Enter edge (e.g. A B): ").split() for _ in range(count)]
graph = build_graph(edges)
start = input("Start node: ")
goal = input("Goal node: ")
max_depth = int(input("Maximum depth: "))

if start in graph and goal in graph:
    path = dfid(graph, start, goal, max_depth)
    if path is None:
        print("Goal not found within the maximum depth")
    else:
        print("Goal found. Path:", path)
else:
    print("Start or goal node is not in the graph")
