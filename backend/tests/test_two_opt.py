"""Basic tests for two_opt."""
from app.domain.logic.two_opt import two_opt

def test_two_opt_identity():
    route = [(0,0),(1,1)]
    assert two_opt(route) == route
