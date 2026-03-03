def nearest_neighbor_tsp(distance_matrix, start_index=0):
    n = len(distance_matrix)
    
    if n == 0:
        return []
    
    visited = set()
    route = []
    
    current_node = start_index
    route.append(current_node)
    visited.add(current_node)
    
    while len(visited) < n:
        nearest_node = None
        min_distance = float("inf")
        
        for neighbor in range(n):
            if neighbor not in visited and neighbor != current_node:
                distance = distance_matrix[current_node][neighbor]
                
                if distance < min_distance:
                    min_distance = distance
                    nearest_node = neighbor
        
        route.append(nearest_node)
        visited.add(nearest_node)
        current_node = nearest_node
    
    return route