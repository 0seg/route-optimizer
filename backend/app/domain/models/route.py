from .location import Location

class Route:
    def __init__(self, ordered_locations: list[Location], total_distance: int, algorithm: str):
        self.ordered_locations = ordered_locations
        self.total_distance = total_distance
        self.stops = len(ordered_locations)
        self.algorithm = algorithm

    def to_dict(self):
        return {
            "route": [vars(loc) for loc in self.ordered_locations],
            "total_distance": self.total_distance,
            "stops": self.stops,
            "algorithm": self.algorithm
        }