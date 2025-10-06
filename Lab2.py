# A* Algorithm
import heapq

def astar(graph, h, start, goal):
    # open list: (f, g, node, path)
    open_list = [(h[start], 0, start, [start])]
    visited = set()

    while open_list:
        f, g, node, path = heapq.heappop(open_list)

        if node == goal:
            return path, g  # shortest path and cost

        if node in visited:
            continue
        visited.add(node)

        for neighbor, cost in graph[node]:
            if neighbor not in visited:
                g_new = g + cost
                f_new = g_new + h[neighbor]
                heapq.heappush(open_list, (f_new, g_new, neighbor, path + [neighbor]))

    return None, float("inf")


# Simple graph (adjacency list)
graph = {
    'S': [('A', 1), ('B', 4)],
    'A': [('C', 5), ('B', 2)],
    'B': [('G', 3)],
    'C': [('G', 1)],
    'G': []
}

# Heuristic values (guesses to goal G)
h = {
    'S': 7,
    'A': 6,
    'B': 2,
    'C': 1,
    'G': 0
}

# Run A*
path, cost = astar(graph, h, 'S', 'G')
print("Shortest Path:", path)
print("Total Cost:", cost)
