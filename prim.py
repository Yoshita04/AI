import heapq

# Take graph input
graph = {}
n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

for i in range(e):
    u = input("Enter source vertex: ")
    v = input("Enter destination vertex: ")
    w = int(input("Enter weight: "))

    if u not in graph:
        graph[u] = []
    if v not in graph:
        graph[v] = []

    graph[u].append((v, w))
    graph[v].append((u, w))   # Undirected graph

def prim(start):
    visited = set()
    min_heap = [(0, start)]
    total_cost = 0

    print("Edges in Minimum Spanning Tree:")

    while min_heap:
        weight, node = heapq.heappop(min_heap)

        if node not in visited:
            visited.add(node)
            total_cost += weight

            if weight != 0:
                print(node, "-", weight)

            for neighbor, cost in graph[node]:
                if neighbor not in visited:
                    heapq.heappush(min_heap, (cost, neighbor))

    print("Total Cost:", total_cost)

# Starting vertex
start = input("Enter starting vertex: ")
prim(start)