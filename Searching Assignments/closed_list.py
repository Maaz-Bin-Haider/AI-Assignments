# Using Breath First Search

from collections import deque

def bfs_with_closed(graph, start, goal):
    queue = deque([start])
    closed = set()

    while queue:
        node = queue.popleft()
        if node == goal:
            return True  

        if node not in closed:
            closed.add(node)
            for neighbor in graph.get(node, []):
                if neighbor not in closed:
                    queue.append(neighbor)
    return False

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}


print("BFS with Closed:", bfs_with_closed(graph, 'A', 'F'))
