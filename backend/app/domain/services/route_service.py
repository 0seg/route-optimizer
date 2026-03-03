from ...infrastructure.matrix.distance_matrix import distance_matrix
from ..logic.tsp import nearest_neighbor_tsp
from ..logic.two_opt import twoOpt, total_distance


def optimize_route(locations):
   
    if not locations or len(locations) < 3:
        raise ValueError("La lista de ubicaciones no puede estar vacía y debe contener al menos tres ubicaciones.")

    dist_matrix = distance_matrix(locations)

    initial_route = nearest_neighbor_tsp(dist_matrix, start_index=0)

    optimized_route = twoOpt(initial_route, dist_matrix)

    final_distance = total_distance(optimized_route, dist_matrix)

    ordered_locations = [locations[i] for i in optimized_route]

    return ordered_locations, final_distance