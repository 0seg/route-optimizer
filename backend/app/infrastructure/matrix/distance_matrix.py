from ...domain.logic.distance import haversine_distance

def distance_matrix(locations):

    matrix = [[0] * len(locations) for _ in range(len(locations))]
    
    for i in range(len(locations)):
        for j in range(i + 1, len(locations)):
            dist = haversine_distance(
                locations[i].lat, locations[i].lon,
                locations[j].lat, locations[j].lon
            )
            
            matrix[i][j] = dist
            matrix[j][i] = dist
    
    return matrix

