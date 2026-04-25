import heapq
from collections import defaultdict

# Function to implement Dijkstra's algorithm for finding the shortest path
def find_shortest_path(graph, start_node, end_node):
    queue = [(0, start_node, [start_node])]
    visited = set()

    # Keep track of min distances w Dictionary (default to infinity)
    min_distances = defaultdict(lambda: float('inf'))
    min_distances[start_node] = 0

    while queue:
        current_time, current_node, path = heapq.heappop(queue)

        if current_node == end_node:
            return current_time, path

        if current_node in visited:
            continue
        visited.add(current_node)

        if current_node in graph:
            for neighbor, weight in graph[current_node].items():
                distance = current_time + weight
                # Update min distance
                if distance < min_distances[neighbor]:
                    min_distances[neighbor] = distance
                    heapq.heappush(queue, (distance, neighbor, path + [neighbor]))

    return float('inf'), None