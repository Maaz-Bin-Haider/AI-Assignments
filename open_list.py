import heapq

def uniform_cost_search(graph, start, goal):
    open_list = [(0, start)]  
    visited = {}

    while open_list:
        cost, node = heapq.heappop(open_list)

        if node == goal:
            return cost  

        if node not in visited or cost < visited[node]:
            visited[node] = cost
            for neighbor, weight in graph.get(node, []):
                heapq.heappush(open_list, (cost + weight, neighbor))
    return float("inf")  

graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 1), ('E', 7)],
    'C': [('F', 3)],
    'D': [],
    'E': [('F', 1)],
    'F': []
}

print("Uniform Cost Search:", uniform_cost_search(graph, 'A', 'F'))