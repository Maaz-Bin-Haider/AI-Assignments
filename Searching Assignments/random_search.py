# Using Depth First Search

import random

def random_dfs(graph, start, goal):
    stack = [start]
    visited = set()

    while stack:
        node = stack.pop()
        if node == goal:
            return True 

        if node not in visited:
            visited.add(node)
            neighbors = list(graph.get(node, []))
            random.shuffle(neighbors)  
            stack.extend(neighbors)
    return False


graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

print("Random DFS:", random_dfs(graph, 'A', 'F'))
