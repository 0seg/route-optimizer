def total_distance(route, distance_matrix):
    return sum(distance_matrix[route[i]][route[i+1]] for i in range(len(route)-1))


def twoOpt(route, distance_matrix):
    improved = True
    current_distance = total_distance(route, distance_matrix)

    while improved:
        improved = False
        for i in range(1, len(route)-2):
            for j in range(i+1, len(route)-1):
                new_route = route[:i] + route[i:j+1][::-1] + route[j+1:]
                new_distance = total_distance(new_route, distance_matrix)

                if new_distance < current_distance:
                    route = new_route
                    current_distance = new_distance
                    improved = True
                    break
            if improved:
                break

    return route