from typing import Union


class Location:
    def __init__(self, id: Union[int, str], lat: float, lon: float):
        self.id = id
        self.lat = lat
        self.lon = lon