# 5. A* Search
# Sample input:
#   Number of edges: 6
#   Edges (u v cost): S A 1, S B 4, A B 2, A C 5, B C 1, C G 3
#   Start node: S
#   Goal node: G
#   Heuristic values (estimated cost to goal): S 7, A 6, B 2, C 3, G 0


def build_graph(edges):
    graph = {}
    for edge in edges:
        a = edge[0]
        b = edge[1]
        cost = int(edge[2])
        if a not in graph:
            graph[a] = []
        if b not in graph:
            graph[b] = []
        graph[a].append([b, cost])
        graph[b].append([a, cost])
    return graph


def astar(graph, h, start, goal):
    # each item in open_list is [f, g, node, path]
    open_list = [[h[start], 0, start, [start]]]
    closed = []
    while len(open_list) > 0:
        best = min(range(len(open_list)), key=lambda i: open_list[i][0])
        item = open_list.pop(best)
        g = item[1]
        node = item[2]
        path = item[3]
        if node == goal:
            return [g, path]
        if node not in closed:
            closed.append(node)
            for pair in graph[node]:
                neighbour = pair[0]
                cost = pair[1]
                if neighbour not in closed:
                    new_g = g + cost
                    new_f = new_g + h[neighbour]
                    open_list.append([new_f, new_g, neighbour, path + [neighbour]])
    return None


count = int(input("Number of edges: "))
edges = [input("Enter edge (u v cost): ").split() for _ in range(count)]
graph = build_graph(edges)
start = input("Start node: ")
goal = input("Goal node: ")
nodes = list(graph.keys())
h = {node: int(input("Heuristic value of " + node + ": ")) for node in nodes}

if start in graph and goal in graph:
    result = astar(graph, h, start, goal)
    if result is None:
        print("No path found")
    else:
        print("Path:", result[1])
        print("Total cost:", result[0])
else:
    print("Start or goal node is not in the graph")
