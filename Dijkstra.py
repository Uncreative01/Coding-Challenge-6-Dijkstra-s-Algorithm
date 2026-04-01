import heapq

def Dijkstra(graph, start, end):
    # Priority queue (min-heap)
    pq = [(0, start)]
    
    # Distances dictionary
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    
    # Track previous nodes for path reconstruction
    previous = {node: None for node in graph}
    
    while pq:
        current_distance, current_node = heapq.heappop(pq)
        
        # If we reached the destination
        if current_node == end:
            break
        
        # Skip if we found a better path already
        if current_distance > distances[current_node]:
            continue
        
        # Check neighbors
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            
            # Relaxation step
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))
    
    # Reconstruct shortest path
    path = []
    current = end
    while current:
        path.append(current)
        current = previous[current]
    
    path.reverse()
    
    return distances[end], path

graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
    'D': {'B': 5, 'C': 8, 'E': 2, 'Z': 6},
    'E': {'C': 10, 'D': 2, 'Z': 3},
    'Z': {}
}

distance, path = Dijkstra(graph, 'A', 'Z')

print("Shortest Distance:", distance)
print("Path:", path)