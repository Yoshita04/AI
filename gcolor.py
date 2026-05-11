# Graph Coloring using Branch and Bound and Backtracking

def is_safe(node, color, graph, colors, c):
    # Check all adjacent vertices
    for neighbor in range(len(graph)):
        if graph[node][neighbor] == 1 and colors[neighbor] == c:
            return False
    return True

def solve(node, graph, m, colors):
    # All vertices colored
    if node == len(graph):
        return True

    # Try all colors
    for c in range(1, m + 1):
        if is_safe(node, color=node, graph=graph, colors=colors, c=c):
            colors[node] = c

            # Recur for next vertex
            if solve(node + 1, graph, m, colors):
                return True

            # Backtrack
            colors[node] = 0

    return False

# Input from user
n = int(input("Enter number of vertices: "))

print("Enter adjacency matrix:")
graph = []
for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

m = int(input("Enter number of colors: "))

# colors[i] stores color assigned to vertex i
colors = [0] * n

# Solve graph coloring problem
if solve(0, graph, m, colors):
    print("Color Assignment:")
    for i in range(n):
        print("Vertex", i, "-> Color", colors[i])
else:
    print("No solution exists")