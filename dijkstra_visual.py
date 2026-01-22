import heapq

def run_dijkstra(graph, start_node, end_node):
    """
    Runs Dijkstra's algorithm and yields the state at each step.
    """
    distances = {node: float('inf') for node in graph.nodes}
    predecessors = {node: None for node in graph.nodes}
    distances[start_node] = 0
    pq = [(0, start_node)]  # Priority queue: (cost, node)
    
    visited = set()
    
    yield {
        'message': f"Starting at node {start_node}",
        'visited': visited.copy(),
        'current_node': start_node,
        'distances': distances.copy()
    }

    while pq:
        current_distance, current_node = heapq.heappop(pq)
        
        if current_node in visited:
            continue
            
        visited.add(current_node)
        
        yield {
            'message': f"Visiting node {current_node}. Cost: {current_distance}",
            'visited': visited.copy(),
            'current_node': current_node,
            'distances': distances.copy()
        }
        
        if current_node == end_node:
            yield {
                'message': f"Found shortest path to {end_node}!",
                'path': get_path(predecessors, end_node),
                'visited': visited.copy(),
            }
            break

        for neighbor in graph.neighbors(current_node):
            if neighbor not in visited:
                cost = graph.edges[current_node, neighbor]['cost']
                new_distance = current_distance + cost
                
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    predecessors[neighbor] = current_node
                    heapq.heappush(pq, (new_distance, neighbor))
                    
                    yield {
                        'message': f"Checking neighbor {neighbor}. New cost: {new_distance}",
                        'current_node': neighbor,
                        'visited': visited.copy(),
                        'distances': distances.copy(),
                        'highlight_edge': (current_node, neighbor)
                    }

# Helper function to reconstruct the path
def get_path(predecessors, end_node):
    path = []
    current = end_node
    while current is not None:
        path.append(current)
        current = predecessors.get(current) # Use .get() for safety
    return path[::-1] # Reverse to get path from start to end