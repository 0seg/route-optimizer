"""Basic tests for route service."""
from app.domain.services.route_service import RouteService

def test_route_service():
    svc = RouteService()
    res = svc.optimize([], 1)
    assert isinstance(res, list)
