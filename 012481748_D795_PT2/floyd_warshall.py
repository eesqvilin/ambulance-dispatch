


def run_floyd_warshall(graph):
    nodes = set(graph.keys())
    for start_node in graph:
        for end_node in graph[start_node]:
            nodes.add(end_node)

    #Init matrices
    distance = {i: {j: float('inf') for j in nodes} for i in nodes}
    next_node = {i: {j: None for j in nodes} for i in nodes}
    for u in graph:
        distance[u][u] = 0
        for v, weight in graph[u].items():
            distance[u][v] = weight
            next_node[u][v] = v

    for k in nodes:
        for i in nodes:
            for j in nodes:
                if distance[i][j] > distance[i][k] + distance[k][j]:
                    distance[i][j] = distance[i][k] + distance[k][j]
                    next_node[i][j] = next_node[i][k]

    return distance, next_node


def get_path(next_node, start_node, end_node):
    if next_node[start_node][end_node] is None:
        return []

    path = [start_node]
    while start_node != end_node:
        start_node = next_node[start_node][end_node]
        path.append(start_node)
    return path