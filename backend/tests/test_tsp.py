"""Basic tests for tsp module."""
from app.domain.logic.tsp import nearest_neighbor

def test_nearest_neighbor():
    pts = [(0,0),(1,1),(2,2)]
    path = nearest_neighbor(pts)
    assert len(path) == 3
